#!/usr/bin/env python3
"""Allocator trace: what GC/2.7's register colouring did with one function, and why.

    python tools/alloctrace.py -u Game/Unit -s symbol [--src FILE] [--all] [--ir] [--node N]

Runs the unit's own compiler command (mwcceppc GC/2.7 or GC/1.3.2; see ADDRS) under the Windows debug API, reads the
interference graph, spill costs, simplification stack and colours out of the compiler, and replays
simplifygraph on them (the replay must reproduce the compiler's stack: 'replay_ok').  Prints the
callee-saved nodes in colouring order (--all: every node); --ir prints the instructions as the
allocator sees them before coalescing, with virtual registers ("v59:r17" = node 59 coloured r17,
"v111>3" = node 111 coalesced into register 3); --node N lists a node's neighbours (physical,
coalesced, live).  --src compiles another copy of the source (a pprobe/shapesearch variant).

The algorithm (Coloring.c): K = 29 general registers (32 float).  Passes over the nodes in
ascending index push every node whose degree is below K, until a pass pushes nothing; then the
node with the lowest cost/degree is pushed (cost = uses + defs under -O4,s; ties: highest index)
and the passes resume.  Nodes are coloured in reverse push order with the lowest-numbered free
register among the volatile ones and the callee-saved ones already in use, else the next new
callee-saved register (r31 down).  A node's degree counts the physical registers it interferes
with (12 for a value that lives across a call) and every virtual register it ever interfered with,
INCLUDING copies that were coalesced away (call-result temporaries, an inline function's return
value): those are never pushed, so they count to the end.  Indices: parameters in order, declared
locals in reverse declaration order, above them the value temporaries of statements with cleanup
or new expressions (reverse order of appearance), above those the locals of expanded inline
calls, then the back end's temporaries.  See docs/research-notes.md, "The register allocator".

Addresses are those of GC/2.7's mwcceppc.exe:
    0x508530 colorinstructions(Object *proc)      0x57BFB0 buildinterferencegraph
    0x5087B0 assigncolors(IGNode *stack), ret at 0x5088C9
    interferencegraph = *(IGNode ***)0x5EA768, coloring_class = *(char *)0x5EF2CF,
    n_real_registers[c] = 0x5EA710, used_virtual_registers[c] = 0x5EAA2C, reg_state[c][r] = 0x5E6B80
IGNode: +0 next, +8 single rematerialisable def, +0xc cost, +0x10 index, +0x12 degree, +0x14 colour,
        +0x16 flags (1 spilled, 2 pushed, 4 coalesced), +0x18 arraySize, +0x1a s16 array[].
"""
import ctypes
import ctypes.wintypes as wt
import struct
import sys
import os
import re

k32 = ctypes.WinDLL("kernel32", use_last_error=True)

DEBUG_ONLY_THIS_PROCESS = 2
EXCEPTION_DEBUG_EVENT, CREATE_THREAD, CREATE_PROCESS, EXIT_THREAD, EXIT_PROCESS, LOAD_DLL = 1, 2, 3, 4, 5, 6
DBG_CONTINUE = 0x00010002
DBG_EXCEPTION_NOT_HANDLED = 0x80010001
WX86_BREAKPOINT = 0x4000001F
BREAKPOINT = 0x80000003


class STARTUPINFO(ctypes.Structure):
    _fields_ = [("cb", wt.DWORD), ("r", wt.LPWSTR), ("d", wt.LPWSTR), ("t", wt.LPWSTR), ("x", wt.DWORD * 7),
                ("flags", wt.DWORD), ("show", wt.WORD), ("cb2", wt.WORD), ("res2", ctypes.c_void_p),
                ("hin", wt.HANDLE), ("hout", wt.HANDLE), ("herr", wt.HANDLE)]


class PROCESS_INFORMATION(ctypes.Structure):
    _fields_ = [("hProcess", wt.HANDLE), ("hThread", wt.HANDLE), ("pid", wt.DWORD), ("tid", wt.DWORD)]


class DEBUG_EVENT(ctypes.Structure):
    _fields_ = [("code", wt.DWORD), ("pid", wt.DWORD), ("tid", wt.DWORD), ("pad", wt.DWORD), ("u", ctypes.c_byte * 160)]


k32.CreateProcessW.argtypes = [wt.LPCWSTR, wt.LPWSTR, ctypes.c_void_p, ctypes.c_void_p, wt.BOOL, wt.DWORD,
                               ctypes.c_void_p, wt.LPCWSTR, ctypes.c_void_p, ctypes.c_void_p]
k32.WaitForDebugEvent.argtypes = [ctypes.c_void_p, wt.DWORD]
k32.ContinueDebugEvent.argtypes = [wt.DWORD, wt.DWORD, wt.DWORD]
k32.ReadProcessMemory.argtypes = [wt.HANDLE, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p]
k32.WriteProcessMemory.argtypes = [wt.HANDLE, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p]
k32.Wow64GetThreadContext.argtypes = [wt.HANDLE, ctypes.c_void_p]
k32.Wow64SetThreadContext.argtypes = [wt.HANDLE, ctypes.c_void_p]
k32.OpenThread.argtypes = [wt.DWORD, wt.BOOL, wt.DWORD]
k32.OpenThread.restype = wt.HANDLE
k32.FlushInstructionCache.argtypes = [wt.HANDLE, ctypes.c_void_p, ctypes.c_size_t]
k32.CloseHandle.argtypes = [wt.HANDLE]

BP_COLOR, BP_ASSIGN, BP_ASSIGN_RET, BP_BUILD = 0x508530, 0x5087B0, 0x5088C9, 0x57BFB0

# The same routines and globals in each mwcceppc.exe the trace knows.  GC/1.3.2's were found in
# wave 50 (agent R2) by matching 2.7's colorinstructions, assigncolors and buildinterferencegraph
# byte for byte (absolute addresses and call targets masked; 90% of the bytes equal, one hit each)
# and reading the globals at the same offsets; reg_state and the opcode table from the 26 and 5
# other places 2.7 references them.  The node and instruction layouts are 2.7's.
ADDRS = {
    "2.7": dict(color=0x508530, assign=0x5087B0, ret=0x5088C9, build=0x57BFB0, cls=0x5EF2CF,
                nreal=0x5EA710, nused=0x5EAA2C, state=0x5E6B80, ig=0x5EA768, ops=0x5C0FA8,
                blocks=0x5EA748),
    "1.3.2": dict(color=0x5077B0, assign=0x507A30, ret=0x507B49, build=0x579CF0, cls=0x5E931F,
                  nreal=0x5E8778, nused=0x5E8A7C, state=0x5E4BF0, ig=0x5E87D0, ops=0x5BEE78,
                  blocks=0x5E87B0),
}
VERSION = "2.7"


def use_version(ver):
    """Select the compiler whose addresses the trace uses ("2.7" or "1.3.2")."""
    global VERSION, BP_COLOR, BP_ASSIGN, BP_ASSIGN_RET, BP_BUILD
    VERSION = ver
    a = ADDRS[ver]
    BP_COLOR, BP_ASSIGN, BP_ASSIGN_RET, BP_BUILD = a["color"], a["assign"], a["ret"], a["build"]


def compiler_version(path):
    """'2.7', '1.3.2', ... from a compiler path ending in GC/<version>/mwcceppc.exe."""
    parts = os.path.normpath(path).lower().split(os.sep)[-3:-1]
    return parts[1] if len(parts) == 2 and parts[0] == "gc" else None


def quote(a):
    if not a or re.search(r'[\s"]', a):
        return '"' + a.replace('"', '\\"') + '"'
    return a


class Tracer:
    def __init__(self, want):
        self.want = want          # callable(name) -> bool, or None for all
        self.out = {}
        self.cur = None
        self.pending = None
        self.seq = 0
        self.want_ir = False
        self.pre_ir = None
        self.opnames = {}
        self.seen = []            # every function the compiler coloured, in order

    def rd(self, addr, n):
        buf = ctypes.create_string_buffer(n)
        got = ctypes.c_size_t()
        if not k32.ReadProcessMemory(self.hp, addr, buf, n, ctypes.byref(got)):
            return b"\0" * n
        return buf.raw

    def u32(self, a):
        return struct.unpack("<I", self.rd(a, 4))[0]

    def wr(self, addr, data):
        got = ctypes.c_size_t()
        k32.WriteProcessMemory(self.hp, addr, data, len(data), ctypes.byref(got))
        k32.FlushInstructionCache(self.hp, addr, len(data))

    def procname(self, proc):
        """The Object's name: Object+0xA -> HashNameNode, whose string starts at +0xA."""
        p = self.u32(proc + 0xA)
        s = self.rd(p + 0xA, 0x200)
        return s.split(bytes(1), 1)[0].decode("latin1") or "?%d" % self.seq

    def dump_graph(self, head):
        a = ADDRS[VERSION]
        cls = self.rd(a["cls"], 1)[0]
        nreal = self.u32(a["nreal"] + cls * 4)
        nused = self.u32(a["nused"] + cls * 4)
        state = self.rd(a["state"] + cls * 32, nreal)
        K = sum(1 for b in state if b == 0)
        ig = self.u32(a["ig"])
        ptrs = struct.unpack("<%dI" % nused, self.rd(ig, 4 * nused))
        nodes = {}
        for i, p in enumerate(ptrs):
            if not p:
                continue
            h = self.rd(p, 0x1A)
            nxt, x4, x8, cost, idx, deg, col, flags, asz = struct.unpack("<IIIihhhHh", h)
            adj = list(struct.unpack("<%dh" % asz, self.rd(p + 0x1A, 2 * asz))) if asz > 0 else []
            nodes[i] = {"p": p, "x8": x8, "cost": cost, "flags": flags, "adj": adj, "col": col}
        stack = []
        p = head
        byptr = {n["p"]: i for i, n in nodes.items()}
        while p:
            stack.append(byptr.get(p, -1))
            p = self.u32(p)
        g = {"cls": cls, "nreal": nreal, "nused": nused, "K": K, "nodes": nodes, "stack": stack}
        if self.want_ir:
            g["ir"] = self.dump_ir()
        return g

    def opname(self, op):
        if op not in self.opnames:
            p = self.u32(ADDRS[VERSION]["ops"] + 18 * op)
            self.opnames[op] = self.rd(p, 16).split(bytes(1), 1)[0].decode("latin1") if 0x400000 < p < 0x600000 else "op%d" % op
        return self.opnames[op]

    def dump_ir(self):
        """[(block, opname, [(kind, class, flags, value)])] of the function as the allocator sees it."""
        out = []
        blk = self.u32(ADDRS[VERSION]["blocks"])
        bi = 0
        while blk:
            pc = self.u32(blk + 0x14)
            while pc:
                h = self.rd(pc, 0x24)
                op, argc = struct.unpack_from("<hh", h, 0x20)
                raw = self.rd(pc + 0x24, 12 * argc) if argc > 0 else b""
                args = []
                for a in range(argc):
                    kind, c, fl, v = struct.unpack_from("<BBHi", raw, 12 * a)
                    if kind == 0:
                        v = struct.unpack_from("<h", raw, 12 * a + 4)[0]
                    args.append((kind, c, fl, v))
                out.append((bi, self.opname(op), args))
                pc = self.u32(pc)
            blk = self.u32(blk)
            bi += 1
        return out

    def run(self, cmd, cwd):
        si = STARTUPINFO()
        si.cb = ctypes.sizeof(si)
        pi = PROCESS_INFORMATION()
        cl = ctypes.create_unicode_buffer(" ".join(quote(a) for a in cmd))
        if not k32.CreateProcessW(None, cl, None, None, False, DEBUG_ONLY_THIS_PROCESS, None, cwd,
                                  ctypes.byref(si), ctypes.byref(pi)):
            raise OSError(ctypes.get_last_error())
        self.hp = pi.hProcess
        threads = {pi.tid: pi.hThread}
        ev = DEBUG_EVENT()
        orig = {}
        armed = False
        ctx = ctypes.create_string_buffer(716)
        code = None
        while True:
            if not k32.WaitForDebugEvent(ctypes.byref(ev), 120000):
                break
            cont = DBG_CONTINUE
            if ev.code == CREATE_PROCESS:
                hfile = struct.unpack_from("<Q", bytes(ev.u), 0)[0]
                if hfile:
                    k32.CloseHandle(hfile)
                for bp in (BP_COLOR, BP_ASSIGN, BP_ASSIGN_RET, BP_BUILD):
                    orig[bp] = self.rd(bp, 1)
                    self.wr(bp, b"\xCC")
                armed = True
            elif ev.code == CREATE_THREAD:
                threads[ev.tid] = struct.unpack_from("<Q", bytes(ev.u), 0)[0]
            elif ev.code == LOAD_DLL:
                hfile = struct.unpack_from("<Q", bytes(ev.u), 0)[0]
                if hfile:
                    k32.CloseHandle(hfile)
            elif ev.code == EXCEPTION_DEBUG_EVENT:
                u = bytes(ev.u)
                exc = struct.unpack_from("<I", u, 0)[0]
                addr = struct.unpack_from("<Q", u, 16)[0]
                if exc in (WX86_BREAKPOINT, BREAKPOINT) and addr in orig:
                    ht = threads.get(ev.tid)
                    struct.pack_into("<I", ctx, 0, 0x10007)
                    k32.Wow64GetThreadContext(ht, ctx)
                    esp = struct.unpack_from("<I", ctx, 196)[0]
                    ebx = struct.unpack_from("<I", ctx, 164)[0]
                    if addr == BP_COLOR:
                        proc = self.u32(esp + 4)
                        self.seq += 1
                        name = self.procname(proc)
                        self.seen.append(name)
                        self.cur = name if (self.want is None or self.want(name)) else None
                    elif addr == BP_BUILD:
                        if self.cur is not None and self.want_ir:
                            self.pre_ir = self.dump_ir()
                    elif addr == BP_ASSIGN:
                        if self.cur is not None:
                            self.pending = self.dump_graph(self.u32(esp + 4))
                            if self.want_ir:
                                self.pending["pre_ir"] = self.pre_ir
                    elif addr == BP_ASSIGN_RET:
                        if self.cur is not None and self.pending is not None:
                            g = self.pending
                            for i, n in g["nodes"].items():
                                n["col"] = struct.unpack("<h", self.rd(n["p"] + 0x14, 2))[0]
                                n["flags2"] = struct.unpack("<H", self.rd(n["p"] + 0x16, 2))[0]
                            self.out.setdefault(self.cur, {}).setdefault(g["cls"], []).append(g)
                            self.pending = None
                    # emulate the replaced instruction
                    if addr == BP_ASSIGN_RET:      # ret
                        eip = self.u32(esp)
                        esp += 4
                    else:                           # push ebx
                        esp -= 4
                        self.wr(esp, struct.pack("<I", ebx))
                        eip = addr + 1
                    struct.pack_into("<I", ctx, 184, eip)
                    struct.pack_into("<I", ctx, 196, esp)
                    struct.pack_into("<I", ctx, 0, 0x10007)
                    k32.Wow64SetThreadContext(ht, ctx)
                elif exc in (WX86_BREAKPOINT, BREAKPOINT):
                    pass    # the loader's initial breakpoints
                else:
                    cont = DBG_EXCEPTION_NOT_HANDLED
            elif ev.code == EXIT_PROCESS:
                code = struct.unpack_from("<I", bytes(ev.u), 0)[0]
                k32.ContinueDebugEvent(ev.pid, ev.tid, cont)
                break
            k32.ContinueDebugEvent(ev.pid, ev.tid, cont)
        k32.CloseHandle(pi.hProcess)
        k32.CloseHandle(pi.hThread)
        return code


def trace(cmd, cwd, want=None, ir=False):
    t = Tracer(want)
    t.want_ir = ir
    code = t.run(cmd, cwd)
    trace.seen = t.seen
    return code, t.out


def replay(g, verbose=False):
    """Replay simplifygraph on a dumped graph. Returns [(idx, how, degree_at_push, cost)] in push order."""
    nodes = g["nodes"]
    K = g["K"]
    nreal = g["nreal"]
    deg = {i: len(n["adj"]) for i, n in nodes.items()}
    pushed = set(i for i, n in nodes.items() if n["flags"] & 4)   # coalesced nodes are skipped
    order = []
    BIG = 3.4028234663852886e+38

    def passes():
        while True:
            changed = False
            remaining = []
            for i in sorted(nodes):
                if i < nreal or i in pushed:
                    continue
                if deg[i] < K:
                    order.append((i, "deg", deg[i], nodes[i]["cost"]))
                    pushed.add(i)
                    for j in nodes[i]["adj"]:
                        if j in deg:
                            deg[j] -= 1
                    changed = True
                else:
                    remaining.insert(0, i)
            if not changed:
                return remaining

    remaining = passes()
    while remaining:
        best = None
        bm = None
        for i in remaining:
            m = nodes[i]["cost"] / deg[i] if deg[i] else BIG
            if best is None or m < bm:
                best, bm = i, m
        order.append((best, "cost", deg[best], nodes[best]["cost"]))
        pushed.add(best)
        for j in nodes[best]["adj"]:
            if j in deg:
                deg[j] -= 1
        remaining = passes()
    return order


def main():
    import argparse
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, os.path.join(root, "tools"))
    import pprobe
    ap = argparse.ArgumentParser()
    ap.add_argument("-u", "--unit", required=True)
    ap.add_argument("-s", "--symbol", required=True)
    ap.add_argument("--src", default="")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--ir", action="store_true")
    ap.add_argument("--node", type=int, default=-1)
    ap.add_argument("--cls", type=int, default=-1, help="register class: 4 general, 3 float")
    a = ap.parse_args()
    cmd = pprobe.unit_cmd(a.unit)
    k = 2 if "sjiswrap" in cmd[0].lower() else 1
    ver = compiler_version(cmd[k - 1])
    if ver not in ADDRS:
        sys.exit("%s is built with %s; the trace knows GC/2.7's and GC/1.3.2's mwcceppc.exe only (GC/1.2.5n: tools/alloctrace125.py)" % (a.unit, cmd[k - 1]))
    use_version(ver)
    src = a.src
    for ext in ("" if src else ".cpp", ".c", ".cp"):
        if not src or not os.path.exists(src):
            src = os.path.join(root, "src", a.unit + ext)
    obj = os.path.join(root, "build", "alloctrace_" + os.path.basename(a.unit) + ".o")
    code, out = trace(cmd[k - 1:k] + cmd[k:] + ["-i", "src/" + os.path.dirname(a.unit), "-w", "off", "-c", src, "-o", obj],
                      root, want=lambda n: n == a.symbol, ir=a.ir)
    if a.symbol not in out:
        near = [n for n in trace.seen if a.symbol.lower() in n.lower() or n.lower() in a.symbol.lower()]
        sys.exit("no trace of %s (compiler exit %s); names the compiler coloured: %s"
                 % (a.symbol, code, ", ".join((near or trace.seen)[:20])))
    pre = {4: "r", 3: "f"}
    for cls, gs in sorted(out[a.symbol].items()):
        if a.cls >= 0 and cls != a.cls:
            continue
        g = gs[-1]
        N = g["nodes"]
        rp = replay(g)
        info = {i: (how, d, c) for i, how, d, c in rp}
        pos = {i: n for n, (i, *_) in enumerate(rp)}
        print("class %d K=%d nodes=%d rounds=%d replay_ok=%s" % (cls, g["K"], len(N), len(gs), [i for i, *_ in rp][::-1] == g["stack"]))
        for n, i in enumerate(g["stack"]):
            how, d, c = info.get(i, ("?", 0, 0))
            if a.all or N[i]["col"] >= 13:
                print("  #%-3d v%-4d %s%-2d cost %-3d degree %-3d pushed by %-4s at degree %-3d" % (n, i, pre.get(cls, "c"), N[i]["col"], c, len(N[i]["adj"]), how, d))
        if a.node >= 0 and a.node in N:
            adj = N[a.node]["adj"]
            print("  v%d: physical %s" % (a.node, [j for j in adj if j < g["nreal"]]))
            print("  coalesced (never pushed): %s" % [(j, N[j]["col"]) for j in adj if j >= g["nreal"] and N[j]["flags"] & 4])
            print("  live, pushed after it: %s" % [(j, N[j]["col"]) for j in adj if j >= g["nreal"] and not N[j]["flags"] & 4 and pos.get(j, -1) > pos.get(a.node, -1)])
        if a.ir and cls == (a.cls if a.cls >= 0 else 4):
            for bi, op, args in g.get("pre_ir") or g["ir"]:
                parts = []
                for kind, c, fl, v in args:
                    if kind == 0:
                        if c == cls and v >= g["nreal"] and v in N:
                            t = ("v%d>%d" if N[v]["flags"] & 4 else "v%d:" + pre.get(c, "c") + "%d") % (v, N[v]["col"])
                        else:
                            t = "%s%d" % (pre.get(c, "c%d_" % c), v)
                        parts.append(t + ("=" if fl & 2 else ""))
                    elif kind in (1, 2):
                        parts.append("%d" % v)
                if op.startswith("B") and len(parts) > 12:
                    parts = [x for x in parts if not x.endswith("=")]
                print("  B%-3d %-8s %s" % (bi, op, ", ".join(parts)))


if __name__ == "__main__":
    main()
