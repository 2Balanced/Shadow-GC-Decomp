#!/usr/bin/env python3
"""spillsim: an exact model of GC/2.7's register-allocation ROUNDS, with what-ifs (wave 63, X4;
retail targets by value matching, dead/weight what-ifs and the beam search: wave 64, X5).

GC/2.7's colorinstructions (0x508530) runs ROUNDS per register class: build the interference
graph (0x57BFB0, with coalescing), simplify (0x5088D0), assign colours (0x5087B0); if anything
is spilled, insertspillcode (0x57CE90) rewrites the IR and gives the spilled nodes stack homes,
and the next round rebuilds everything from the rewritten IR.  colsim models ONE round on a
traced graph; spillsim models the whole loop from round 0's IR alone:

  build      liveness (0x57BA60) and interference; a virtual-virtual copy coalesces only when
             both are in [clo, chi] (the compiler temporaries; declared locals never coalesce),
             hi into lo, lo takes hi's edges; a coalesced node stays a neighbour of everything it
             touched in that round (a permanent degree contributor, never pushed).
  simplify   ascending passes push every node with degree < K; when a pass pushes nothing, the
             node with the least spill cost / current degree is pushed (ties: highest index;
             nodes numbered by spill code, >= first_new, are never chosen); costs (0x57DB30) are
             computed once, at the first stall: per instruction, loop weight w; a use costs 2w
             (w if rematerialisable), a definition w (-w if rematerialisable).
  assign     reverse push order: the lowest free volatile register, else a saved register
             already handed out, else the next saved one (r31 down), else the node is SPILLED.
  spill code every instruction naming a spilled node gets a new short-lived register: loaded
             from its home, or recomputed by a copy of its single rematerialisable definition
             (0x52A000: li/lis/addi from r1, r2, r13 ... - no home), and stored after each
             definition.  Homes: the slot pass 0x57D0C0 gives the round's spilled nodes their
             objects in ascending node order (0x4F9CE0: area cursor, alignment; a variable whose
             object already has a home keeps it); the final layout 0x4F70C0 re-lays every object
             still referenced from 0, so r1 displacement = 8 + outgoing-argument area + offset.
  rounds     repeat until nothing is spilled.  The model is checked against the compiler itself
             (trace(): mwcceppc.exe under the debug API, the alloctrace way) round by round:
             node set, edges, push order, colours, spill set, slots and the final r1 homes.

Validation (0 problems): every function and class of CRI/cft, CRI/cftcnv and CRI/adx_adpcm,
and 15 matched multi-round functions (research-notes, wave 63 X4); the retail target reader on
every byte-identical function of those units (88 function/class pairs: registers, spills, homes)
and on X4's 17 hand-read values of fn_804091B4; two what-ifs against the source change compiled
(wave 64 X5: a dead chain = x_ys_end, an inner-loop weight = v_cl).

Retail target (retail_alloc, wave 64): our object and retail's are matched by VALUE, not by
instruction position, so a different instruction count does not shift the reading.  Every
instruction gets a data-flow label (mnemonic family, immediates, relocation; registers and r1
displacements ignored; producers resolved through mr/fmr and r1 slot store -> load), refined
Weisfeiler-Lehman style to depth 8; instructions are paired by unique labels (deepest first),
then by equal-sized label groups in order.  Our final IR is matched to our object by (family,
registers, spill-slot displacement), then by sequence, then by data flow; each round-0 node votes
for retail's register at every occurrence (commutative operands swapped when retail's producers
say so).  A value retail only loads from / stores to an r1 slot is a spill ("S", with its home),
trusted only when the same operand in our object reads the same way as our own allocation; a
rematerialised node is "S" when its uses read different local copies.

Usage
    python tools/spillsim.py -u CRI/cftcnv -s fn_8040977C --validate      # model vs compiler
    python tools/spillsim.py -u CRI/adx_adpcm -s fn_803C4ADC [--show]      # rounds, homes, node table vs retail
    python tools/spillsim.py -u CRI/adx_adpcm -s fn_803C4ADC --what edge,phantom,cost,swap --focus wrong [--greedy 4]
    python tools/spillsim.py -u CRI/cftcnv -s fn_804091B4 --src CRI_cftcnv_W61C5f:or_zgq \\
        --spills v41,v42,v43,v87,v89,v90,v92 --low 15 --what k1,phantom --rounds 0,1
    python tools/spillsim.py -u CRI/adx_adpcm -s fn_803C4D3C --src CRI_adx_adpcm_W63C9:addr_pa         --what k1,edge,phantom,cost,copy,swap,dead,weight --beam 4 --greedy 3
    python tools/spillsim.py -u CRI/cftcnv -s fn_8040977C --src CRI_cftcnv_W62C5a:sh_mid_s --what dead --deadpos 37
    python tools/spillsim.py --selfcheck

--src FILE or TABLE:VARIANT (a REPL variant of probes/TABLE.py).  The retail target is read from
the retail object (registers per node as autowant does, the lowest saved register from the
prologue); --want/--spills/--homes/--low add to or correct it (retail_want can misread nodes
when our code has a different instruction count: check the prologue by hand).
What-if kinds (each one change to the round(s) in --rounds, --pre k1@ROUND[:rN],... first; scored
by spill set, homes, lowest saved register and colours, 10 per wrong group + 1 per wrong colour;
--greedy N chains the best single change N times, --beam W --greedy N keeps the W best states
per step, i.e. searches combinations of up to N changes):
  k1       one register fewer in that round (a value that holds a register in round 0 and is
           gone in round 1)
  edge     one edge added or removed (a range lengthened or shortened)
  phantom  a node at each distinct live set: degree-only (a copy coalesced into a live value) or
           an ordinary value with a low or a high spill cost
  cost     one node's spill cost halved or doubled
  copy     IR: a second, uncoalesced name for a value read by a suffix of its uses or one use
  swap     IR: two declared locals' numbers exchanged (declaration order)
  dead     IR: a value present in ROUND 0 ONLY.  X = (value) * 3 at the head of block a, read only
           by a dead D = X * 3 at the head of a block b reachable from a: the dead-code pass
           (0x57C110) deletes D after round 0's liveness, so X is live from a to b (round 0
           only, through every loop on the way) and is coloured or spilled there; from round 1
           X is dead and deleted (no home if it was coloured).  X/D numbered on top (back-end
           temporaries), first (declared last), last (declared first) or --deadpos N.  Also
           "dead use of V at the head of b": an existing value's range stretched to b in round 0.
  weight   one block's or one loop's weight x8 or /8 (an inner loop whose body starts with an
           asm statement weighs 8, not 64: spill cost = weight x (defs + 2 x uses))
Python API: Study (one traced function), derive, search, greedy, beam, candidates,
derive_cand, allocate(mods=...), mod_*, ir_copy / ir_value / ir_renumber, retail_alloc, ObjCode,
match_code, live_points, validate, final_frame.
"""
import collections
import ctypes
import re
import ctypes.wintypes as wt
import os
import struct
import sys
import threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import alloctrace as A  # noqa: E402
import pprobe  # noqa: E402

k32 = A.k32

# ---------------------------------------------------------------------------------------------
# Addresses in GC/2.7's mwcceppc.exe
BP_COLOR = 0x508530      # colorinstructions(proc)
BP_BUILD = 0x57BFB0      # buildinterferencegraph(proc): entry = the round's input IR
BP_LIVE = 0x57C110       # after liveness (0x57BA60), before dead-code removal: liveness sets
BP_ASSIGN = 0x5087B0     # assigncolors(stack)
BP_ASSIGN_RET = 0x5088C9  # its ret
BP_SLOTS = 0x57D0C0       # insertspillcode's slot pass (objects + frame slots for the spilled nodes)
BP_SLOTS_RET = 0x57CF8E   # just after it returns: mov eax, [0x5EA748]
G_LOCAL = 0x5E0CE4        # frame cursor of the small-local area (0x5E0CE0 its limit)
BP_FRAME = 0x4F9B4D       # the frame layout (after 0x4F70C0 re-lays every local still referenced): mov [0x5E0C26], eax
BP_ALIGN = 0x4F9D14       # in the local allocator 0x4F9CE0: movsx esi, ax (ax = the object's alignment, ebx = it)
G_AREALISTS = (0x5E0CCA, 0x5E0CCE, 0x5E0CD2)   # the three local areas' object lists (allocation order)
G_CLASS = 0x5EF2CF
G_NREAL = 0x5EA710
G_NUSED = 0x5EAA2C
G_STATE = 0x5E6B80
G_BSTATE, G_BCURSOR = 0x5E0AD0, 0x5E0AF0
G_VOL, G_VOLN = 0x5E4B80, 0x5EA504
G_SAVED, G_SAVEDN, G_CURSOR = 0x5E4E80, 0x5EA72C, 0x5EA6E4
G_CLO, G_CHI = 0x5EF210, 0x5EA640
G_FP, G_FIRSTNEW, G_SP = 0x5EECAA, 0x5E18A0, 0x5EF090
G_OPT17A, G_OPT17B, G_OPT098 = 0x5EF17A, 0x5EF17B, 0x5EF098
G_IG, G_BLOCKS, G_LIVE = 0x5EA768, 0x5EA748, 0x5EA798
G_OPS = 0x5C0FA8


class Tracer:
    """Runs one compile under the Windows debug API and records every colouring round of `sym`."""

    def __init__(self, sym, live=False, light=False):
        self.sym = sym            # a name, a set of names, or None for every function
        self.live = live
        self.light = light        # rounds and spill counts only (no IR, no graph)
        self.cur = None
        self.funcs = {}           # name -> {cls: [round dict]}
        self.opnames = {}
        self.objnames = {}
        self.frames = {}
        self.aligns = {}
        self.seen = []

    # memory
    def rd(self, addr, n):
        buf = ctypes.create_string_buffer(n)
        got = ctypes.c_size_t()
        if not k32.ReadProcessMemory(self.hp, addr, buf, n, ctypes.byref(got)):
            return b"\0" * n
        return buf.raw

    def u32(self, a):
        return struct.unpack("<I", self.rd(a, 4))[0]

    def i32(self, a):
        return struct.unpack("<i", self.rd(a, 4))[0]

    def s16(self, a):
        return struct.unpack("<h", self.rd(a, 2))[0]

    def wr(self, addr, data):
        got = ctypes.c_size_t()
        k32.WriteProcessMemory(self.hp, addr, data, len(data), ctypes.byref(got))
        k32.FlushInstructionCache(self.hp, addr, len(data))

    def opname(self, op):
        if op not in self.opnames:
            p = self.u32(G_OPS + 18 * op)
            self.opnames[op] = self.rd(p, 16).split(bytes(1), 1)[0].decode("latin1") if 0x400000 < p < 0x600000 else "op%d" % op
        return self.opnames[op]

    def procname(self, proc):
        p = self.u32(proc + 0xA)
        return self.rd(p + 0xA, 0x200).split(bytes(1), 1)[0].decode("latin1")

    # captured state
    def params(self):
        c = self.rd(G_CLASS, 1)[0]
        nv, ns = self.u32(G_VOLN + 4 * c), self.u32(G_SAVEDN + 4 * c)
        return {"cls": c, "nreal": self.u32(G_NREAL + 4 * c), "nused": self.u32(G_NUSED + 4 * c),
                "bstate": list(self.rd(G_BSTATE, 32)), "bcursor": self.s16(G_BCURSOR),
                "vol": list(struct.unpack("<%dI" % nv, self.rd(G_VOL + 128 * c, 4 * nv))),
                "saved": list(struct.unpack("<%dI" % ns, self.rd(G_SAVED + 128 * c, 4 * ns))),
                "clo": self.s16(G_CLO + 2 * c), "chi": self.i32(G_CHI + 4 * c), "fp": self.s16(G_FP),
                "first_new": self.s16(G_FIRSTNEW), "o17a": self.rd(G_OPT17A, 1)[0],
                "o17b": self.rd(G_OPT17B, 1)[0], "o098": self.rd(G_OPT098, 1)[0], "sp": self.s16(G_SP),
                "volcount": [self.u32(G_VOLN + 4 * k) for k in range(5)],
                "area0": self.i32(G_LOCAL), "alimit": self.i32(G_LOCAL - 4)}

    def links(self, p):
        out = []
        while p:
            out.append(self.u32(p + 4))
            p = self.u32(p)
        return out

    def dump_ir(self):
        out = []
        blk = self.u32(G_BLOCKS)
        while blk:
            w = struct.unpack("<12I", self.rd(blk, 0x30))
            b = {"addr": blk, "preds": self.links(w[3]), "succs": self.links(w[4]), "index": w[7],
                 "weight": w[9], "bflags": w[10] >> 16, "pc": []}
            pc = w[5]
            while pc:
                h = self.rd(pc, 0x24)
                op, argc = struct.unpack_from("<hh", h, 0x20)
                raw = self.rd(pc + 0x24, 12 * argc) if argc > 0 else b""
                args = []
                for a in range(argc):
                    kind, c, fl, v = struct.unpack_from("<BBHi", raw, 12 * a)
                    if kind == 0:
                        v = struct.unpack_from("<h", raw, 12 * a + 4)[0]
                    args.append([kind, c, fl, v, raw[12 * a:12 * a + 12]])
                b["pc"].append({"addr": pc, "op": op, "name": self.opname(op),
                                "flags": struct.unpack_from("<I", h, 0x14)[0], "args": args})
                pc = self.u32(pc)
            out.append(b)
            blk = w[0]
        return out

    def dump_live(self):
        arr = self.u32(G_LIVE)
        c = self.rd(G_CLASS, 1)[0]
        nw = (self.u32(G_NUSED + 4 * c) + 31) // 32
        res = {}
        blk = self.u32(G_BLOCKS)
        while blk:
            ent = struct.unpack("<4I", self.rd(arr + 16 * self.u32(blk + 0x1C), 16))
            vs = []
            for p in ent:
                v = 0
                for k, wd in enumerate(struct.unpack("<%dI" % nw, self.rd(p, 4 * nw))):
                    v |= wd << (32 * k)
                vs.append(v)
            res[blk] = vs
            blk = self.u32(blk)
        return res

    def dump_graph(self, head):
        c = self.rd(G_CLASS, 1)[0]
        nused = self.u32(G_NUSED + 4 * c)
        ig = self.u32(G_IG)
        ptrs = struct.unpack("<%dI" % nused, self.rd(ig, 4 * nused))
        nodes = {}
        byptr = {}
        for i, p in enumerate(ptrs):
            if not p:
                continue
            nxt, obj, x8, cost, idx, deg, col, flags, asz = struct.unpack("<IIIihhhHh", self.rd(p, 0x1A))
            adj = list(struct.unpack("<%dh" % asz, self.rd(p + 0x1A, 2 * asz))) if asz > 0 else []
            nodes[i] = {"p": p, "obj": obj, "x8": x8, "cost": cost, "flags": flags, "adj": adj, "col": col}
            if obj:
                if obj not in self.objnames:
                    try:
                        self.objnames[obj] = self.procname(obj)
                    except Exception:
                        self.objnames[obj] = "?"
                nodes[i]["name"] = self.objnames[obj]
                try:
                    nodes[i]["osize"] = self.i32(self.u32(obj + 0xE) + 2)
                    nodes[i]["ooff"] = self.i32(obj + 0x2E)
                    nodes[i]["okind"] = list(self.rd(obj, 3))
                    nodes[i]["oinfo"] = self.rd(self.u32(obj + 0x2A) + 0x24, 1)[0]
                except Exception:
                    pass
            byptr[p] = i
        stack = []
        p = head
        while p:
            stack.append(byptr.get(p, -1))
            p = self.u32(p)
        return {"nodes": nodes, "stack": stack, "state": list(self.rd(G_STATE + 32 * c, 32))}

    def area_list(self, final=False):
        """The local objects of the three frame areas, in allocation order (the final layout
        concatenates the lists): [{obj, name, size, off, used}] (used: the final layout's mark)."""
        out = []
        heads = G_AREALISTS[:1] if final else G_AREALISTS
        for area, h in enumerate(heads):
            e = self.u32(h)
            while e:
                obj = self.u32(e + 4)
                if obj not in self.objnames:
                    try:
                        self.objnames[obj] = self.procname(obj)
                    except Exception:
                        self.objnames[obj] = "?"
                info = self.u32(obj + 0x2A)
                out.append({"obj": obj, "name": self.objnames[obj], "size": self.i32(self.u32(obj + 0xE) + 2),
                            "off": self.i32(obj + 0x2E), "used": self.rd(info + 0x23, 1)[0] if info else None,
                            "area": area, "align": self.aligns.get(obj)})
                e = self.u32(e)
        return out

    # the debug loop
    def run(self, cmd, cwd):
        si = A.STARTUPINFO()
        si.cb = ctypes.sizeof(si)
        pi = A.PROCESS_INFORMATION()
        cl = ctypes.create_unicode_buffer(" ".join(A.quote(a) for a in cmd))
        if not k32.CreateProcessW(None, cl, None, None, False, A.DEBUG_ONLY_THIS_PROCESS, None, cwd,
                                  ctypes.byref(si), ctypes.byref(pi)):
            raise OSError(ctypes.get_last_error())
        self.hp = pi.hProcess
        threads = {pi.tid: pi.hThread}
        ev = A.DEBUG_EVENT()
        bps = [BP_COLOR, BP_BUILD, BP_ASSIGN, BP_ASSIGN_RET] + ([BP_LIVE] if self.live else [])
        if not self.light:
            bps += [BP_SLOTS, BP_SLOTS_RET, BP_FRAME, BP_ALIGN]
        orig = {}
        ctx = ctypes.create_string_buffer(716)
        code = None
        cur_round = None
        while True:
            if not k32.WaitForDebugEvent(ctypes.byref(ev), 120000):
                break
            cont = A.DBG_CONTINUE
            if ev.code == A.CREATE_PROCESS:
                hfile = struct.unpack_from("<Q", bytes(ev.u), 0)[0]
                if hfile:
                    k32.CloseHandle(hfile)
                for bp in bps:
                    orig[bp] = self.rd(bp, 1)
                    self.wr(bp, b"\xCC")
            elif ev.code == A.CREATE_THREAD:
                threads[ev.tid] = struct.unpack_from("<Q", bytes(ev.u), 0)[0]
            elif ev.code == A.LOAD_DLL:
                hfile = struct.unpack_from("<Q", bytes(ev.u), 0)[0]
                if hfile:
                    k32.CloseHandle(hfile)
            elif ev.code == A.EXCEPTION_DEBUG_EVENT:
                u = bytes(ev.u)
                exc = struct.unpack_from("<I", u, 0)[0]
                addr = struct.unpack_from("<Q", u, 16)[0]
                if exc in (A.WX86_BREAKPOINT, A.BREAKPOINT) and addr in orig:
                    ht = threads.get(ev.tid)
                    struct.pack_into("<I", ctx, 0, 0x10007)
                    k32.Wow64GetThreadContext(ht, ctx)
                    esp = struct.unpack_from("<I", ctx, 196)[0]
                    ebx = struct.unpack_from("<I", ctx, 164)[0]
                    if addr == BP_COLOR:
                        name = self.procname(self.u32(esp + 4))
                        k = sum(1 for x in self.seen if x == name)
                        self.seen.append(name)
                        key = name if k == 0 else "%s#%d" % (name, k)
                        want = self.sym is None or key == self.sym or (isinstance(self.sym, (set, list)) and key in self.sym)
                        self.cur = key if want else None
                        cur_round = None
                    elif self.cur and addr == BP_BUILD:
                        p = self.params()
                        cur_round = {"params": p} if self.light else {"params": p, "ir": self.dump_ir()}
                        self.funcs.setdefault(self.cur, {}).setdefault(p["cls"], []).append(cur_round)
                    elif self.cur and addr == BP_LIVE and cur_round is not None:
                        cur_round["live"] = self.dump_live()
                    elif self.cur and addr == BP_ASSIGN and cur_round is not None and not self.light:
                        cur_round["graph"] = self.dump_graph(self.u32(esp + 4))
                    elif self.cur and addr == BP_ASSIGN_RET and cur_round is not None and self.light:
                        cur_round["ok"] = struct.unpack_from("<I", ctx, 176)[0]
                    elif self.cur and addr == BP_ASSIGN_RET and cur_round is not None:
                        g = cur_round["graph"]
                        for i, n in g["nodes"].items():
                            n["col"] = self.s16(n["p"] + 0x14)
                            n["flags2"] = struct.unpack("<H", self.rd(n["p"] + 0x16, 2))[0]
                        g["ok"] = struct.unpack_from("<I", ctx, 176)[0]   # eax: 1 = no spill
                    elif self.cur and addr == BP_SLOTS and cur_round is not None:
                        cur_round["area"] = [self.i32(a) for a in (0x5E0CE4, 0x5E0CE0, 0x5E0CDC, 0x5E0CD8, 0x5E0CF8)]
                        cur_round["list"] = self.area_list()
                    elif self.cur and addr == BP_SLOTS_RET and cur_round is not None:
                        cls = cur_round["params"]["cls"]
                        n0, n1 = self.u32(G_NREAL + 4 * cls), self.u32(0x5E4154)
                        ig = self.u32(G_IG)
                        slots = {}
                        for i in range(n0, n1):
                            nd = self.u32(ig + 4 * i)
                            fl = struct.unpack("<H", self.rd(nd + 0x16, 2))[0]
                            if fl & 1 and not fl & 4:
                                obj = self.u32(nd + 4)
                                ty = self.u32(obj + 0xE)
                                slots[i] = {"obj": obj, "kind": self.rd(obj + 2, 1)[0], "off": self.i32(obj + 0x2E),
                                            "size": self.i32(ty + 2), "temp": self.rd(obj, 1)[0] == 5}
                        cur_round["slots"] = slots
                        cur_round["area_after"] = [self.i32(a) for a in (0x5E0CE4, 0x5E0CE0, 0x5E0CDC, 0x5E0CD8, 0x5E0CF8)]
                    elif self.cur and addr == BP_FRAME:
                        self.frames[self.cur] = {"cec": self.i32(0x5E0CEC), "cf0": self.i32(0x5E0CF0),
                                                 "c36": self.i32(0x5E0C36), "ce4": self.i32(0x5E0CE4),
                                                 "size": struct.unpack_from("<I", ctx, 176)[0],
                                                 "list": self.area_list(final=True)}
                    if addr == BP_ALIGN:
                        ax = struct.unpack_from("<h", ctx, 176)[0]
                        self.aligns[ebx] = ax
                        struct.pack_into("<i", ctx, 160, ax)
                        eip = addr + 3
                    elif addr == BP_FRAME:
                        self.wr(0x5E0C26, ctx.raw[176:180])
                        eip = addr + 5
                    elif addr == BP_SLOTS_RET:
                        struct.pack_into("<I", ctx, 176, self.u32(0x5EA748))
                        eip = addr + 5
                    elif addr == BP_ASSIGN_RET:
                        eip = self.u32(esp)
                        esp += 4
                    else:
                        esp -= 4
                        self.wr(esp, struct.pack("<I", ebx))
                        eip = addr + 1
                    struct.pack_into("<I", ctx, 184, eip)
                    struct.pack_into("<I", ctx, 196, esp)
                    struct.pack_into("<I", ctx, 0, 0x10007)
                    k32.Wow64SetThreadContext(ht, ctx)
                elif exc in (A.WX86_BREAKPOINT, A.BREAKPOINT):
                    pass
                else:
                    cont = A.DBG_EXCEPTION_NOT_HANDLED
            elif ev.code == A.EXIT_PROCESS:
                code = struct.unpack_from("<I", bytes(ev.u), 0)[0]
                k32.ContinueDebugEvent(ev.pid, ev.tid, cont)
                break
            k32.ContinueDebugEvent(ev.pid, ev.tid, cont)
        k32.CloseHandle(pi.hProcess)
        k32.CloseHandle(pi.hThread)
        return code


def trace(unit, sym, src=None, live=False, light=False, obj=None):
    """{cls: [round]} for sym compiled from src (default: the unit's source); with sym None or a
    set of names, {name: {cls: [round]}} for those functions.  obj: keep the object there."""
    cmd = pprobe.unit_cmd(unit)
    k = 2 if "sjiswrap" in cmd[0].lower() else 1
    if A.compiler_version(cmd[k - 1]) != "2.7":
        raise SystemExit("%s is not built with GC/2.7" % unit)
    if not src:
        for ext in (".c", ".cpp", ".cp"):
            src = os.path.join(ROOT, "src", unit + ext)
            if os.path.exists(src):
                break
    os.makedirs(os.path.join(ROOT, "build", "t"), exist_ok=True)
    obj = obj or os.path.join(ROOT, "build", "t", "spillsim_%s_%d.o" % (os.path.basename(unit), threading.get_ident()))
    t = Tracer(sym, live, light)
    code = t.run(cmd[k - 1:k] + cmd[k:] + ["-i", "src/" + os.path.dirname(unit), "-w", "off", "-c", src, "-o", obj], ROOT)
    trace.seen = t.seen
    trace.frames = t.frames
    for name, fr in t.frames.items():
        for rs in t.funcs.get(name, {}).values():
            rs[-1]["frame"] = fr
    if isinstance(sym, str):
        if sym not in t.funcs:
            raise SystemExit("no trace of %s (compiler exit %s); coloured: %s" % (sym, code, ", ".join(t.seen[:20])))
        return t.funcs[sym]
    return t.funcs


# ---------------------------------------------------------------------------------------------
# The model.  IR: a list of blocks {"succs": [block numbers], "weight", "bflags", "ins": [Ins]};
# an instruction {"id", "op", "name", "flags", "args": [[kind, cls, fl, val, extra]]}.
# Argument flags: 1 use, 2 def, 4 last use (set by the build), 0x40 rewritten by spill code.

F_MOVE, F_CALL = 0x10, 0x8
DEAD_KEEP = 0x18D            # pcode flags an instruction is never deleted with (0x57B9C0)
CACHE_OPS = {"DCBF", "DCBST", "DCBT", "DCBTST", "DCBZ", "DCBI", "ICBI", "DCCCI", "ICBT", "ICCCI",
             "ICREAD", "DCBA", "DST", "DSTT", "DSTST", "DSTSTT", "DCBZ_L"}
REMAT_ALWAYS = {"LI", "LIS", "VSPLTISB", "VSPLTISH", "VSPLTISW"}   # 0x89, 0x8A, 0x161..0x163
REMAT_BASED = {"ADDI", "ADDIS", "ORI", "ORIS"}                     # with rA = r13, r2 or sp
BIG = 3.4028234663852886e+38


def from_trace(ir):
    """The traced IR (Tracer.dump_ir) as the model's IR."""
    pos = {b["addr"]: i for i, b in enumerate(ir)}
    out = []
    for b in ir:
        ins = []
        for p in b["pc"]:
            ins.append({"id": p["addr"], "op": p["op"], "name": p["name"], "flags": p["flags"],
                        "args": [list(a) for a in p["args"]]})
        out.append({"succs": [pos[s] for s in b["succs"]], "weight": b["weight"], "bflags": b["bflags"],
                    "ins": ins, "addr": b["addr"]})
    return out


def regs(ins, cls, want):
    """Register numbers of ins's class-cls arguments with flag `want` (1 use, 2 def), in order."""
    return [a[3] for a in ins["args"] if a[0] == 0 and a[1] == cls and a[2] & want]


def liveness(blocks, cls, exit_live):
    """[(use, def, in, out)] per block as bit sets (0x57BA60): use = used before any definition in
    the block, def = defined before any use; in = use | (out & ~def), out = union of successors'
    in; exit_live = {block number: bits} for the function's exits (return value, ...)."""
    n = len(blocks)
    use = [0] * n
    dfn = [0] * n
    for bi, b in enumerate(blocks):
        u = d = 0
        for ins in b["ins"]:
            for r in regs(ins, cls, 1):
                if not (d >> r) & 1:
                    u |= 1 << r
            for r in regs(ins, cls, 2):
                if not (u >> r) & 1:
                    d |= 1 << r
        use[bi] = u | exit_live.get(bi, 0)
        dfn[bi] = d
    lin = [0] * n
    lout = [0] * n
    changed = True
    while changed:
        changed = False
        for bi in range(n - 1, -1, -1):
            o = 0
            for s in blocks[bi]["succs"]:
                o |= lin[s]
            lout[bi] = o
            v = use[bi] | (o & ~dfn[bi])
            if v != lin[bi]:
                lin[bi] = v
                changed = True
    return use, dfn, lin, lout


def is_remat(ins, sp):
    """0x52A000: an instruction whose result can be recomputed at each use."""
    nm = ins["name"]
    a = ins["args"]
    if nm in REMAT_ALWAYS:
        return True
    if nm in REMAT_BASED:
        return len(a) > 1 and a[1][3] in (13, 2, sp)
    if nm == "LWZ":
        return len(a) > 2 and a[1][3] == 1 and a[2][0] == 2 and struct.unpack_from("<I", a[2][4], 2)[0] == 0
    return False


class Graph:
    """One round's interference graph: adj[i] = set of neighbours (physical registers included);
    alias[i] = the node a coalesced node was merged into (its own index otherwise)."""

    def __init__(self, n):
        self.n = n
        self.adj = [set() for _ in range(n)]

    def edge(self, a, b):
        if a != b:
            self.adj[a].add(b)
            self.adj[b].add(a)


def build(blocks, cls, P, exit_live, notes=None):
    """buildinterferencegraph (0x57BFB0) for class cls on blocks (modified in place: dead
    instructions and coalesced copies are deleted, coalesced registers renamed).  Returns the graph,
    with .alias, .x8 (node -> its single rematerialisable defining instruction), .multidef."""
    n = P["nused"]
    nreal = P["nreal"]
    use, dfn, lin, lout = liveness(blocks, cls, exit_live)
    # dead-code removal (0x57C110): backwards from each block's out set; the sets are not recomputed
    for bi, b in enumerate(blocks):
        live = lout[bi]
        keep = []
        for ins in reversed(b["ins"]):
            dead = not (ins["flags"] & DEAD_KEEP) and not (b["bflags"] & 3) and P["o17a"] > 0
            if dead:
                for a in ins["args"]:
                    if a[0] == 0 and a[2] & 2 and (a[1] != cls or (live >> a[3]) & 1):
                        dead = False
                        break
            if dead:
                if notes is not None:
                    notes.append(("dead", ins))
                continue
            for a in ins["args"]:
                if a[0] == 0 and a[1] == cls and a[2] & 2:
                    live &= ~(1 << a[3])
            for a in ins["args"]:
                if a[0] == 0 and a[1] == cls and a[2] & 1:
                    if not (live >> a[3]) & 1:
                        a[2] |= 4
                    live |= 1 << a[3]
            keep.append(ins)
        b["ins"] = keep[::-1]
    # interference (0x57C900)
    g = Graph(n)
    for a in range(nreal):
        for b2 in range(a + 1, nreal):
            g.edge(a, b2)
    vol = P["vol"]
    for bi, b in enumerate(blocks):
        live = lout[bi]
        for ins in reversed(b["ins"]):
            args = ins["args"]
            msrc = None
            if ins["flags"] & F_MOVE and args and args[0][0] == 0 and args[0][1] == cls:
                msrc = args[1][3]
            for a in args:
                if a[0] == 0 and a[1] == cls and a[2] & 2:
                    r = a[3]
                    live &= ~(1 << r)
                    x = live
                    while x:
                        low = x & -x
                        j = low.bit_length() - 1
                        x ^= low
                        if j != msrc:
                            g.edge(r, j)
            for a in args:
                if a[0] == 0 and a[1] == cls and a[2] & 1:
                    if not (live >> a[3]) & 1:
                        a[2] |= 4
                    live |= 1 << a[3]
            if cls == 4:
                f = ins["flags"]
                if f & 9:
                    f = 0
                if f & 0x400006:
                    r = args[1][3]
                    if r >= nreal:
                        g.edge(r, 0)
                    if f & 0x2000000:
                        g.edge(args[0][3], args[1][3])
                elif ins["name"] in CACHE_OPS:
                    r = args[0][3]
                    if r >= nreal:
                        g.edge(r, 0)
                if ins["flags"] & F_CALL:
                    k = sum(P["volcount"])
                    while k < len(args) and not (args[k][0] == 0 and args[k][2] & 2):
                        k += 1
                    for a in args[k:]:
                        if a[0] == 0 and a[1] == 4:
                            for v in vol:
                                g.edge(a[3], v)
    # coalescing (0x57C4B0): one forward pass over the copies; the higher node goes into the lower,
    # which takes its edges; the merged node keeps its own
    alias = list(range(n))

    def root(r):
        while alias[r] != r:
            r = alias[r]
        return r
    for b in blocks:
        keep = []
        for ins in b["ins"]:
            f = ins["flags"]
            args = ins["args"]
            if f & F_MOVE and not f & 0x100 and args[0][0] == 0 and args[0][1] == cls:
                d, s = root(args[0][3]), root(args[1][3])
                if d == s:
                    if notes is not None:
                        notes.append(("selfcopy", ins))
                    continue
                if s in g.adj[d]:
                    keep.append(ins)
                    continue
                if d >= nreal and s >= nreal and not (P["clo"] <= d <= P["chi"] and P["clo"] <= s <= P["chi"]):
                    keep.append(ins)
                    continue
                lo, hi = min(d, s), max(d, s)
                if cls == 4 and hi == P["fp"]:
                    keep.append(ins)
                    continue
                alias[hi] = lo
                for e in list(g.adj[hi]):
                    g.edge(lo, e)
                if notes is not None:
                    notes.append(("coalesce", hi, lo))
                continue
            keep.append(ins)
        b["ins"] = keep
    for b in blocks:
        for ins in b["ins"]:
            for a in ins["args"]:
                if a[0] == 0 and a[1] == cls:
                    a[3] = root(a[3])
    g.alias = alias
    # single rematerialisable definitions (0x57C010): blocks forward, instructions backwards
    x8 = {}
    multi = set()
    for b in blocks:
        for ins in reversed(b["ins"]):
            for a in ins["args"]:
                if a[0] == 0 and a[1] == cls and a[2] & 2 and a[3] >= nreal and alias[a[3]] == a[3]:
                    r = a[3]
                    if r in multi:
                        continue
                    if r in x8:
                        del x8[r]
                        multi.add(r)
                    else:
                        x8[r] = ins
    g.x8 = {r: i for r, i in x8.items() if is_remat(i, P["sp"])}
    g.multidef = multi
    return g


def spill_costs(blocks, cls, g, P):
    """0x57DB30, run when simplify first stalls: per instruction, weight w = the block's loop
    weight (1 under -Os); a use costs 2w (w if the value is rematerialisable), a definition w
    (-w if rematerialisable or the instruction has flag 0x8000)."""
    cost = [0] * g.n
    for b in blocks:
        w = 1 if P["o17b"] else b["weight"]
        for ins in b["ins"]:
            for a in ins["args"]:
                if a[0] == 0 and a[1] == cls and a[2] & 1:
                    cost[a[3]] += w if (a[3] in g.x8 or P["o17b"]) else 2 * w
            for a in ins["args"]:
                if a[0] == 0 and a[1] == cls and a[2] & 2:
                    cost[a[3]] += -w if (a[3] in g.x8 or ins["flags"] & 0x8000) else w
    return cost


def simplify(g, K, nreal, first_new, cost_fn, finite=()):
    """0x5088D0.  Returns [(node, how)] in push order and the costs (None if never needed)."""
    frozen = getattr(g, "frozen", ())
    alive = [i for i in range(nreal, g.n) if g.alias[i] == i and i not in frozen]
    deg = {i: len(g.adj[i]) for i in range(g.n)}
    pushed = set()
    order = []
    cost = None
    while True:
        while True:
            changed = False
            remaining = []
            for i in alive:
                if i in pushed:
                    continue
                if deg[i] < K:
                    pushed.add(i)
                    order.append((i, "deg"))
                    for j in g.adj[i]:
                        deg[j] -= 1
                    changed = True
                else:
                    remaining.insert(0, i)
            if not changed:
                break
        if not remaining:
            return order, cost
        if cost is None:
            cost = cost_fn()
        best = bm = None
        for i in remaining:
            m = BIG if i >= first_new and i not in finite else cost[i] / deg[i]
            if best is None or m < bm:
                best, bm = i, m
        pushed.add(best)
        order.append((best, "cost"))
        for j in g.adj[best]:
            deg[j] -= 1


def assign(g, order, P):
    """assigncolors (0x5087B0): reverse push order; the lowest free register among the volatile
    ones and the saved ones handed out so far, else the next saved one (cursor from the start of
    the list each round), else the node is spilled."""
    nreal = P["nreal"]
    state = P["bstate"]
    mask0 = 0
    for r in P["vol"]:
        if state[r] == 0:
            mask0 |= 1 << r
    saved = [r for r in P["saved"]]
    cur = P["bcursor"]
    col = [-1] * g.n
    for i in range(nreal):
        col[i] = i
    for i in range(nreal, g.n):
        if g.alias[i] != i:
            r = i
            while g.alias[r] != r:
                r = g.alias[r]
            col[i] = r
    spilled = []
    mask = mask0
    for i, _how in reversed(order):
        m = mask
        for j in g.adj[i]:
            c = col[j]
            if c != -1 and c < nreal:
                m &= ~(1 << c)
        if m:
            col[i] = (m & -m).bit_length() - 1
            continue
        r = -1
        while cur < len(saved):
            s = saved[cur]
            cur += 1
            if state[s] == 0:
                r = s
                break
        if r != -1:
            col[i] = r
            mask |= 1 << r
        else:
            spilled.append(i)
    return col, spilled


_ids = [1]


def new_id():
    _ids[0] += 1
    return -_ids[0]


def mem_ins(name, cls, reg, node, sp, store):
    """A spill load (def reg) or store (use reg) of node's stack home through sp."""
    return {"id": new_id(), "op": -1, "name": name, "flags": 4 if store else 2, "spill": node,
            "args": [[0, cls, 1 if store else 2, reg, None], [0, 4, 1, sp, None], [3, 0, 0, 0, ("slot", node)]]}


LOADS = {4: "LWZ", 3: "LFD"}
STORES = {4: "STW", 3: "STFD"}


def insert_spills(blocks, cls, g, spilled, P, notes=None):
    """insertspillcode (0x57CE90).  Every instruction that names a spilled node gets a new
    virtual register for it (one per instruction), loaded just before it from the node's stack
    home, or recomputed there by a copy of the node's single rematerialisable definition, and
    stored just after a definition (a rematerialisable definition, or one in an instruction with
    flag 0x8000, deletes the instruction instead).  Copies: a spilled source is loaded (or
    recomputed) straight into the destination, a spilled destination stored straight from the
    source, both spilled go through one new register; the copy is deleted.  Calls drop spilled
    registers from their argument list.  Returns the new number of virtual registers."""
    nlimit = P["nused"]
    sp = P["sp"]
    spill = set(spilled)
    n = [nlimit]

    def newreg():
        r = n[0]
        n[0] += 1
        return r

    def remat_copy(node, reg):
        src = g.x8[node]
        c = {"id": new_id(), "op": src["op"], "name": src["name"], "flags": src["flags"], "remat": node,
             "args": [list(a) for a in src["args"]]}
        c["args"][0][3] = reg
        return c

    for b in blocks:
        out = []
        for ins in b["ins"]:
            if not any(a[0] == 0 and a[1] == cls and a[3] < nlimit and a[3] in spill for a in ins["args"]):
                out.append(ins)
                continue
            args = ins["args"]
            if ins["flags"] & F_MOVE:
                d, s = args[0][3], args[1][3]
                if s in spill:
                    if d in spill:
                        t = newreg()
                        out.append(remat_copy(s, t) if s in g.x8 else mem_ins(LOADS[cls], cls, t, s, sp, False))
                        out.append(mem_ins(STORES[cls], cls, t, d, sp, True))
                    else:
                        out.append(remat_copy(s, d) if s in g.x8 else mem_ins(LOADS[cls], cls, d, s, sp, False))
                else:
                    out.append(mem_ins(STORES[cls], cls, s, d, sp, True))
                if notes is not None:
                    notes.append(("spillcopy", ins))
                continue
            if ins["flags"] & F_CALL:
                k = sum(P["volcount"])
                ins["args"] = args = args[:k] + [a for a in args[k:] if not (
                    a[0] == 0 and a[1] == cls and a[3] >= P["nreal"] and a[3] in spill)]
            lim = n[0]
            delete = False
            after = []
            for i, a in enumerate(args):
                if not (a[0] == 0 and a[1] == cls and a[3] < lim and a[3] in spill):
                    continue
                node = a[3]
                t = newreg()
                nu = nd = 0
                for a2 in args[i:]:
                    if a2[0] == 0 and a2[1] == cls and a2[3] == node:
                        if a2[2] & 1:
                            nu += 1
                        if a2[2] & 2:
                            nd += 1
                        a2[3] = t
                        a2[2] |= 0x40
                if nu:
                    out.append(remat_copy(node, t) if node in g.x8 else mem_ins(LOADS[cls], cls, t, node, sp, False))
                if nd:
                    if node in g.x8 or ins["flags"] & 0x8000:
                        delete = True
                    else:
                        after.insert(0, mem_ins(STORES[cls], cls, t, node, sp, True))
            if not delete:
                out.append(ins)
                out.extend(after)
            elif notes is not None:
                notes.append(("spilldelete", ins))
        b["ins"] = out
    return n[0]


def kcount(P):
    return sum(1 for r in range(P["nreal"]) if P["bstate"][r] == 0)


def frame_slots(spilled, cursor, homes, cls=4):
    """The spill homes insertspillcode gives a round's spilled nodes (0x57D0C0 -> 0x4F9CE0): in
    ascending node order, each at the frame cursor rounded up to its size (a declared variable's
    own type, 4 for a GPR temporary, 8 for an FPR one); the cursor is the r1 displacement of the
    small-local area and runs on from round to round.  A variable that already has a frame home
    (its object's flag 0x80: address taken, a parameter's home) keeps it.
    homes = {node: (size, fixed offset or None)}.  Returns ({node: offset}, new cursor)."""
    slots = {}
    for i in sorted(spilled):
        size, fixed = homes.get(i, (None, None))[:2]
        if fixed is not None:
            slots[i] = fixed
            continue
        size = size or (8 if cls == 3 else 4)
        al = min(size, 8)
        cursor = (cursor + al - 1) & ~(al - 1)
        slots[i] = cursor
        cursor += (size + al - 1) & ~(al - 1)
    return slots, cursor


def allocate(blocks, cls, P, exit_live, max_rounds=30, notes=False, osize=None, mods=None):
    """All colouring rounds of one class (colorinstructions, 0x508530) on blocks (modified).
    Returns [round] with the graph, push order, costs, colours and spills of each.
    mods = {round: [fn(g, blocks, Pr) -> Pr]}: what-if changes applied to that round's graph (or
    parameters) after the build (see the mod_* helpers)."""
    rounds = []
    n = P["nused"]
    cursor = P.get("area0", 8)
    osize = osize or {}
    mods = mods or {}
    for k in range(max_rounds):
        Pr = dict(P, nused=n)
        nt = [] if notes else None
        g = build(blocks, cls, Pr, exit_live, nt)
        for fn in mods.get(k, []):
            Pr = fn(g, blocks, Pr) or Pr
        costfix = Pr.get("costfix", {})

        def cost_fn(g=g, Pr=Pr):
            c = spill_costs(blocks, cls, g, Pr)
            c += [0] * (g.n - len(c))
            for i, d in costfix.items():
                c[i] += d
            return c
        order, cost = simplify(g, kcount(Pr), Pr["nreal"], P["first_new"], cost_fn, Pr.get("finite", ()))
        col, spilled = assign(g, order, Pr)
        r = {"g": g, "order": order, "cost": cost, "col": col, "spilled": spilled, "nused": n, "notes": nt,
             "K": kcount(Pr)}
        rounds.append(r)
        if not spilled:
            break
        real = [i for i in spilled if i < n]
        r["slots"], cursor = frame_slots(real, cursor, osize, cls)
        n = insert_spills(blocks, cls, g, real, Pr, nt)
    return rounds


# What-if changes for allocate(mods=...).  Each returns fn(g, blocks, Pr) -> Pr.

def mod_unavailable(reg):
    """One register fewer: reg is not handed out in that round (K - 1)."""
    def fn(g, blocks, Pr):
        st = list(Pr["bstate"])
        st[reg] = 1
        return dict(Pr, bstate=st)
    fn.spec = ("unavailable", reg)
    return fn


def mod_phantom(neigh, root=None, cost=None, degree_only=False, real=False):
    """A node the IR does not have, with neighbours neigh.  root: it is a copy coalesced into
    root (never simplified or coloured, a permanent neighbour of neigh in that round; root takes
    its edges as the build does); degree_only: the same without a root (a coalesced copy whose
    root already has all of neigh); else an ordinary node with spill cost `cost` (a value that
    is gone in the next round only if it is spilled there and rematerialisable).  real: the
    ordinary node is a value the front end numbered (simplify may push it by cost); otherwise it
    is numbered like spill code (never pushed by cost, spilled only when select finds no colour)."""
    def fn(g, blocks, Pr):
        i = g.n
        g.n += 1
        g.adj.append(set())
        g.alias.append(i if root is None else root)
        if degree_only:
            g.frozen = set(getattr(g, "frozen", ())) | {i}
        for x in neigh:
            if x != i and x != root:
                g.edge(i, x)
                if root is not None:
                    g.edge(root, x)
        if root is None and not degree_only:
            cf = dict(Pr.get("costfix", {}))
            cf[i] = cost if cost is not None else 0
            if real:
                return dict(Pr, costfix=cf, finite=set(Pr.get("finite", ())) | {i})
            return dict(Pr, costfix=cf)
        return Pr
    fn.spec = ("phantom", tuple(neigh), root, cost, degree_only, real)
    return fn


def mod_edges(add=(), remove=()):
    def fn(g, blocks, Pr):
        for a, b in add:
            g.edge(a, b)
        for a, b in remove:
            g.adj[a].discard(b)
            g.adj[b].discard(a)
        return Pr
    fn.spec = ("edges", tuple(add), tuple(remove))
    return fn


def mod_cost(node, delta):
    def fn(g, blocks, Pr):
        cf = dict(Pr.get("costfix", {}))
        cf[node] = cf.get(node, 0) + delta
        return dict(Pr, costfix=cf)
    fn.spec = ("cost", node, delta)
    return fn


def mod_costx(node, f, cls):
    """One node's spill cost times f (as the first stall computes it)."""
    def fn(g, blocks, Pr):
        c = spill_costs(blocks, cls, g, Pr)
        cf = dict(Pr.get("costfix", {}))
        cf[node] = cf.get(node, 0) + int(c[node] * (f - 1))
        return dict(Pr, costfix=cf)
    fn.spec = ("costx", node, f, cls)
    return fn


def remap_mods(mods, mp):
    """mods with every node number renumbered by mp (old -> new; numbers not in mp stay)."""
    def r(x):
        return mp.get(x, x) if x is not None else None
    out = {}
    for k, fns in (mods or {}).items():
        new = []
        for fn in fns:
            sp = getattr(fn, "spec", None)
            if sp is None:
                raise ValueError("a what-if change without a spec cannot be renumbered")
            if sp[0] == "unavailable":
                new.append(fn)
            elif sp[0] == "phantom":
                new.append(mod_phantom([r(x) for x in sp[1]], r(sp[2]), sp[3], sp[4], sp[5]))
            elif sp[0] == "edges":
                new.append(mod_edges([(r(a), r(b)) for a, b in sp[1]], [(r(a), r(b)) for a, b in sp[2]]))
            elif sp[0] == "cost":
                new.append(mod_cost(r(sp[1]), sp[2]))
            elif sp[0] == "costx":
                new.append(mod_costx(r(sp[1]), sp[2], sp[3]))
            else:
                new.append(fn)
        out[k] = new
    return out


def ir_renumber(blocks, cls, mapping):
    """Renumber virtual registers (mapping {old: new}, a permutation): a declaration-order change
    of declared locals (they are numbered in reverse declaration order)."""
    for b in blocks:
        for ins in b["ins"]:
            for x in ins["args"]:
                if x[0] == 0 and x[1] == cls and x[3] in mapping:
                    x[3] = mapping[x[3]]
    return blocks


def ir_find(blocks, pred):
    """[(block, index)] of the instructions pred(ins) accepts."""
    return [(bi, ii) for bi, b in enumerate(blocks) for ii, ins in enumerate(b["ins"]) if pred(ins)]


def ir_copy(blocks, cls, src, at, renames, new):
    """What-if source change: a second variable `new` = src (a copy MR new, src inserted after
    the instruction at (block, index) `at`), read instead of src by the instructions at the
    positions `renames` (positions in the original numbering).  The copy coalesces only as the
    build allows (both nodes compiler temporaries in [clo, chi], or one physical)."""
    bi0, ii0 = at
    for bi, ii in renames:
        for a in blocks[bi]["ins"][ii]["args"]:
            if a[0] == 0 and a[1] == cls and a[3] == src and a[2] & 1:
                a[3] = new
    mv = {"id": new_id(), "op": -1, "name": "MR", "flags": F_MOVE, "args": [[0, cls, 2, new, None], [0, cls, 1, src, None]]}
    blocks[bi0]["ins"].insert(ii0 + 1, mv)
    return blocks


def ir_value(blocks, cls, at, uses, new, name="LI", based=None):
    """What-if source change: a new value `new` defined after (block, index) `at` by an
    instruction `name` (LI: a constant, always rematerialisable; ADDI with based = 13/2/1: an
    address off r13/r2/sp, rematerialisable; anything else is not) and read by the instructions
    at the positions `uses` (positions in the original numbering)."""
    for bi, ii in uses:
        blocks[bi]["ins"][ii]["args"].append([0, cls, 1, new, None])
    args = [[0, cls, 2, new, None]]
    if name in ("ADDI", "ADDIS", "ORI", "ORIS"):
        args.append([0, cls, 1, based if based is not None else 0, None])
    args.append([2, 0, 0, 0, None])
    bi0, ii0 = at
    blocks[bi0]["ins"].insert(ii0 + 1, {"id": new_id(), "op": -1, "name": name, "flags": 0, "args": args})
    return blocks


def live_points(blocks, cls, exit_live, nreal):
    """[(block, index, instruction id, frozenset of virtual nodes live just after it)] in block
    order: the neighbour sets a value defined there and still live would have."""
    use, dfn, lin, lout = liveness(blocks, cls, exit_live)
    out = []
    for bi, b in enumerate(blocks):
        live = lout[bi]
        pts = []
        for ii in range(len(b["ins"]) - 1, -1, -1):
            ins = b["ins"][ii]
            pts.append((bi, ii, ins["id"], frozenset(r for r in range(nreal, live.bit_length()) if live >> r & 1)))
            for r in regs(ins, cls, 2):
                live &= ~(1 << r)
            for r in regs(ins, cls, 1):
                live |= 1 << r
        out += pts[::-1]
    return out


# ---------------------------------------------------------------------------------------------
# Validation against the compiler

def exit_live_of(rnd, blocks, cls):
    """The registers the compiler adds to the exits' use sets (return value, ...), read from a
    traced round's liveness: {block number: bits}."""
    if "live" not in rnd:
        return {}
    use, _d, _i, _o = liveness(blocks, cls, {})
    out = {}
    for bi, b in enumerate(blocks):
        t = rnd["live"].get(b["addr"])
        if t and t[0] & ~use[bi]:
            out[bi] = t[0] & ~use[bi]
    return out


def compare_round(mr, tr, cls, label, out):
    """Differences between a model round and a traced round (lists of strings appended to out)."""
    g = mr["g"]
    T = tr["graph"]["nodes"]
    nreal = tr["params"]["nreal"]
    bad = 0
    if g.n != tr["params"]["nused"]:
        out.append("%s: %d nodes, traced %d" % (label, g.n, tr["params"]["nused"]))
        return 1
    for i in range(nreal, g.n):
        t = T.get(i)
        if t is None:
            continue
        ta = set(t["adj"])
        if ta != g.adj[i]:
            bad += 1
            if bad <= 6:
                out.append("%s: v%d neighbours +%s -%s" % (label, i, sorted(g.adj[i] - ta), sorted(ta - g.adj[i])))
        tco = bool(t["flags"] & 4)
        if tco != (g.alias[i] != i):
            bad += 1
            out.append("%s: v%d coalesced %s, traced %s" % (label, i, g.alias[i] != i, tco))
        tx8 = t["x8"] != 0
        mx8 = i in g.x8
        if tx8 != mx8 or (mx8 and g.x8[i]["id"] > 0 and g.x8[i]["id"] != t["x8"]):
            bad += 1
            out.append("%s: v%d remat %s, traced %s" % (label, i, mx8, tx8))
        if mr["cost"] is not None and not (g.alias[i] != i) and mr["cost"][i] != t["cost"]:
            bad += 1
            if bad <= 12:
                out.append("%s: v%d cost %d, traced %d" % (label, i, mr["cost"][i], t["cost"]))
    st = [i for i, _h in mr["order"]][::-1]
    if st != tr["graph"]["stack"]:
        bad += 1
        out.append("%s: push order differs" % label)
    tcol = {i: n["col"] for i, n in T.items() if i >= nreal and not n["flags"] & 4}
    for i, c in tcol.items():
        mc = mr["col"][i] if i not in mr["spilled"] else -1
        if c != mc:
            bad += 1
            if bad <= 20:
                out.append("%s: v%d colour %d, traced %d" % (label, i, mc, c))
    tsp = sorted(i for i, n in T.items() if n.get("flags2", 0) & 1)
    if tsp != sorted(mr["spilled"]):
        bad += 1
        out.append("%s: spills %s, traced %s" % (label, sorted(mr["spilled"]), tsp))
    if "slots" in tr and mr.get("slots") is not None:
        ts = {i: s["off"] for i, s in tr["slots"].items()}
        if ts != mr["slots"]:
            bad += 1
            out.append("%s: slots %s, traced %s" % (label, mr["slots"], ts))
    return bad


def local_refs(ir):
    """Local objects named by memory arguments (kind 3, byte 1 = 1: a local; displacement at +2,
    object at +6) in a traced IR."""
    out = set()
    for b in ir:
        for p in b["pc"]:
            for a in p["args"]:
                if a[0] == 3 and a[4][1] == 1:
                    out.add(struct.unpack_from("<I", a[4], 6)[0])
    return out


def align_of(size):
    return size if size in (1, 2, 4, 8) else 4


def final_frame(prelist, base_used, spill_objs):
    """The final local layout (0x4F70C0, called by the frame layout 0x4F9960): the area lists in
    allocation order (area 1 with the spill homes appended, then areas 2 and 3), every object
    still referenced re-laid from 0 at its alignment.  prelist = the traced area lists before
    the first spill ([{obj, size, area}]); base_used = objects referenced by the code itself;
    spill_objs = [(key, size, used[, align])] in allocation order (a fixed home already in prelist is
    given by its obj as key).  Returns {key or obj: offset} for the used objects; the r1
    displacement is offset + 8 + the outgoing parameter area."""
    fixed = {o[0]: o[2] for o in spill_objs if o[0] in {x["obj"] for x in prelist}}
    seq = [(x["obj"], x["size"], x["obj"] in base_used or fixed.get(x["obj"], False), x.get("align")) for x in prelist if x["area"] == 0]
    seq += [tuple(o) + (None,) * (4 - len(o)) for o in spill_objs if o[0] not in fixed]
    seq += [(x["obj"], x["size"], x["obj"] in base_used, x.get("align")) for x in prelist if x["area"] > 0]
    cur = 0
    out = {}
    for key, size, used, al in seq:
        if not used:
            continue
        al = al or align_of(size)
        cur = (cur + al - 1) & ~(al - 1)
        out[key] = cur
        cur += (size + al - 1) & ~(al - 1)
    return out


def round0_sizes(tr):
    """{node: (size, fixed frame offset or None, object)} for a traced round's nodes that have a
    variable object (frame_slots' homes)."""
    out = {}
    for i, nd in tr.get("graph", {}).get("nodes", {}).items():
        if nd.get("osize"):
            out[i] = (nd["osize"], nd["ooff"] if nd.get("oinfo", 0) & 0x80 else None, nd["obj"])
    return out


def frame_context(R):
    """What the final frame layout needs from a traced function: the area lists before the first
    spill pass, the locals the code itself references, the outgoing parameter area (cec) and the
    traced final layout ({obj: offset} of the used objects)."""
    pre = fr = None
    for c in sorted(k for k in R if isinstance(k, int)):
        for r in R[c]:
            if pre is None and "list" in r:
                pre = r["list"]
            if "frame" in r:
                fr = r["frame"]
    if fr is None:
        return None
    if pre is None:
        pre = [dict(x, area=0) for x in fr["list"]]
    first = R[min(k for k in R if isinstance(k, int))][0]
    return {"pre": pre, "base_used": local_refs(first["ir"]), "cec": fr["cec"],
            "final": {x["obj"]: x["off"] for x in fr["list"] if x["used"]}}


def spill_objects(rounds, cls, homes, traced=False):
    """[(key, size, used, align)] of the spill homes of one class's rounds in allocation order;
    key = the variable's object (a declared variable) or (cls, round, node).  traced: the rounds
    are traced ones (their slot records), else model rounds (allocate)."""
    out = []
    for k, r in enumerate(rounds):
        if traced:
            nodes = r.get("graph", {}).get("nodes", {})
            for i in sorted(r.get("slots", {})):
                sl = r["slots"][i]
                out.append((sl["obj"], sl["size"], nodes.get(i, {}).get("x8", 0) == 0, None))
            continue
        for i in sorted(r["spilled"]):
            h = homes.get(i) if k == 0 or i < rounds[0]["nused"] else None
            obj = h[2] if h and len(h) > 2 else None
            size = (h[0] if h else None) or (8 if cls == 3 else 4)
            out.append((obj if obj else (cls, k, i), size, i not in r["g"].x8, None))
    return out


def frame_homes(R, cls, sim, homes):
    """{(round, node): r1 displacement} of the spill homes of the simulated rounds sim of class
    cls, the other classes as traced (final_frame); None without a traced frame."""
    fc = frame_context(R)
    if fc is None:
        return None
    seq = []
    keys = {}
    for c in sorted(k for k in R if isinstance(k, int)):
        if c == cls:
            objs = spill_objects(sim, cls, homes)
            n = 0
            for k, r in enumerate(sim):
                for i in sorted(r["spilled"]):
                    keys[(k, i)] = objs[n][0]
                    n += 1
            seq += objs
        else:
            seq += spill_objects(R[c], c, {}, traced=True)
    lay = final_frame(fc["pre"], fc["base_used"], seq)
    return {ki: 8 + fc["cec"] + lay[key] for ki, key in keys.items() if key in lay}


def traced_homes(R, cls):
    """{(round, node): r1 displacement} of the traced spill homes of class cls."""
    fc = frame_context(R)
    if fc is None:
        return None
    out = {}
    for k, r in enumerate(R[cls]):
        for i, sl in r.get("slots", {}).items():
            if sl["obj"] in fc["final"]:
                out[(k, i)] = 8 + fc["cec"] + fc["final"][sl["obj"]]
    return out


def validate(R, cls, verbose=True):
    """Check the model against a trace: (a) each traced round rebuilt from its own input IR,
    (b) all rounds simulated from round 0's IR alone.  Returns (problems, lines)."""
    rs = R.get(cls, [])
    lines = []
    bad = 0
    if not rs:
        return 0, ["class %d: no rounds" % cls]
    b0 = from_trace(rs[0]["ir"])
    ex = exit_live_of(rs[0], b0, cls)
    for k, tr in enumerate(rs):
        blocks = from_trace(tr["ir"])
        P = tr["params"]
        g = build(blocks, cls, P, ex)
        order, cost = simplify(g, kcount(P), P["nreal"], P["first_new"], lambda: spill_costs(blocks, cls, g, P))
        col, spilled = assign(g, order, P)
        slots = frame_slots(spilled, P.get("area0", 8), round0_sizes(tr), cls)[0] if spilled else None
        bad += compare_round({"g": g, "order": order, "cost": cost, "col": col, "spilled": spilled, "slots": slots}, tr, cls,
                             "round %d (own IR)" % k, lines)
    blocks = from_trace(rs[0]["ir"])
    sim = allocate(blocks, cls, rs[0]["params"], ex, osize=round0_sizes(rs[0]))
    if len(sim) != len(rs):
        bad += 1
        lines.append("simulated %d rounds, traced %d" % (len(sim), len(rs)))
    for k, (mr, tr) in enumerate(zip(sim, rs)):
        bad += compare_round(mr, tr, cls, "round %d (from round 0)" % k, lines)
    th = traced_homes(R, cls)
    if th is not None:
        mh = frame_homes(R, cls, sim, round0_sizes(rs[0]))
        if mh != th:
            bad += 1
            lines.append("spill homes (r1 displacement) %s, traced %s" % (sorted(mh.items()), sorted(th.items())))
    return bad, lines


def variant_source(unit, spec):
    """'TABLE:NAME' (a REPL variant of probes/TABLE.py) written out as build/t/<unit>_<NAME>.c;
    a plain path is returned as it is."""
    if ":" not in spec or os.path.exists(spec):
        return spec
    table, name = spec.rsplit(":", 1)
    path = os.path.join(ROOT, "probes", table + ".py")
    ns = {"__file__": path}
    exec(compile(open(path, encoding="utf-8").read(), path, "exec"), ns)
    for ext in (".c", ".cpp", ".cp"):
        src = os.path.join(ROOT, "src", unit + ext)
        if os.path.exists(src):
            break
    text = open(src, encoding="utf-8").read()
    for old, new in ns["REPL"][name]:
        if old not in text:
            raise SystemExit("%s: anchor missing: %r" % (spec, old[:60]))
        text = text.replace(old, new, 1)
    out = os.path.join(ROOT, "build", "t", "%s_%s%s" % (os.path.basename(unit), name, ext))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(text)
    return out


# ---------------------------------------------------------------------------------------------
# Presentation

def fmt_ins(ins, cls=4, col=None):
    pre = {4: "r", 3: "f"}
    parts = []
    for a in ins["args"]:
        if a[0] == 0:
            if a[1] == cls and col is not None and a[3] < len(col) and a[3] >= 32:
                t = "v%d:%s%d" % (a[3], pre.get(cls, "c"), col[a[3]])
            else:
                t = "%s%d" % (pre.get(a[1], "c%d_" % a[1]), a[3])
            parts.append(t + ("=" if a[2] & 2 else ""))
        elif a[0] in (1, 2):
            parts.append("%d" % a[3])
        elif a[0] == 3:
            parts.append("slot(v%d)" % a[4][1] if isinstance(a[4], tuple) else "mem")
        elif a[0] == 4:
            parts.append("lbl")
    return "%s %s" % (ins["name"], ", ".join(parts))


def describe(blocks, cls, names):
    """{node: short text}: a variable's name, else its first definition."""
    d = dict(names)
    for b in blocks:
        for ins in b["ins"]:
            for a in ins["args"]:
                if a[0] == 0 and a[1] == cls and a[2] & 2 and a[3] not in d:
                    d[a[3]] = "<%s>" % fmt_ins(ins, cls)[:40]
    return d


def names_of(rnd):
    return {i: n["name"] for i, n in rnd.get("graph", {}).get("nodes", {}).items() if n.get("name")}


def summary(rounds, P, desc, saved_only=True):
    lines = []
    for k, r in enumerate(rounds):
        g = r["g"]
        cost = r["cost"]
        sp = r["spilled"]
        sv = sorted(set(c for i, c in enumerate(r["col"]) if i >= P["nreal"] and c >= 13 and g.alias[i] == i and i not in sp))
        lines.append("round %d: %d nodes, %d cost pushes, spilled %s; saved registers %s" % (
            k, g.n, sum(1 for _i, h in r["order"] if h == "cost"),
            ", ".join("v%d %s (cost %s, degree %d)" % (i, desc.get(i, "?"), cost[i] if cost else "?", len(g.adj[i])) for i in sp) or "nothing",
            ("r%d-r%d" % (sv[0], sv[-1])) if sv else "none"))
    return lines


# ---------------------------------------------------------------------------------------------
# Retail's registers for our nodes

_REGRE = re.compile(r"\b([rf])(\d+)\b")


def asm_regs(text, pre):
    ops = text.split(None, 1)
    if len(ops) < 2:
        return []
    return [int(m.group(2)) for m in _REGRE.finditer(ops[1]) if m.group(1) == pre]


def retail_want(unit, objsym, rnd, cls, ours_obj):
    """{node: retail register} for the nodes of a traced (final) round: the round's IR rows are
    aligned with our object by mnemonic, our object with retail's register-blind (difflib), and
    every aligned operand votes.  Returns (want, conflicts {node: Counter})."""
    import difflib
    import collections
    import fnside
    pre = "r" if cls == 4 else "f"
    col = {i: n["col"] for i, n in rnd["graph"]["nodes"].items()}
    nreal = rnd["params"]["nreal"]
    ir = []
    for b in rnd["ir"]:
        for p in b["pc"]:
            rs = []
            for a in p["args"]:
                if a[0] == 0 and a[1] == cls:
                    v = a[3]
                    rs.append((v, col.get(v, v)) if v >= nreal else (None, v))
            m = p["name"].lower()
            if m == "mr" and len(rs) == 2 and rs[0][1] == rs[1][1]:
                continue
            ir.append((m, rs))
    ours = fnside.instructions(ours_obj, objsym)
    ret = fnside.instructions(os.path.join(ROOT, "build", "GUPE8P", "obj", unit + ".o"), objsym)
    om = [t[2].split()[0].rstrip(".+-") if t[2].split() else "" for t in ours]
    im = [x[0].rstrip(".") for x in ir]
    o2r = {}
    ob = [fnside.regblind(t[2]) for t in ours]
    rb = [fnside.regblind(t[2]) for t in ret]
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ob, rb, autojunk=False).get_opcodes():
        if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
            for d in range(i2 - i1):
                o2r[i1 + d] = j1 + d
    votes = collections.defaultdict(collections.Counter)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, im, om, autojunk=False).get_opcodes():
        if tag != "equal":
            continue
        for d in range(i2 - i1):
            i, j = i1 + d, j1 + d
            if j not in o2r:
                continue
            rs = ir[i][1]
            orr = asm_regs(ours[j][2], pre)
            rr = asm_regs(ret[o2r[j]][2], pre)
            if len(orr) != len(rs) or len(rr) != len(orr):
                continue
            for (node, c), o, r in zip(rs, orr, rr):
                if node is not None and c == o:
                    votes[node][r] += 1
    want = {n: c.most_common(1)[0][0] for n, c in votes.items()}
    conf = {n: c for n, c in votes.items() if len(c) > 1}
    return want, conf


# ---------------------------------------------------------------------------------------------
# Retail's allocation for our nodes by VALUE matching (wave 64, X5).  retail_want above aligns
# instruction sequences (difflib) and misreads nodes when the schedules or the instruction counts
# differ (fn_804091B4's prologue: u, v, cpw, ypw, skip).  Here both objects are read as data flow:
# every instruction's register uses are resolved through copies (mr/fmr) and stack-slot store ->
# load pairs to the instructions that produced the value; instructions get labels refined from
# their producers' labels (Weisfeiler-Lehman style: mnemonic, immediates, relocation, then the
# producers' labels, round after round; stack displacements and registers are ignored), and an
# instruction of ours is paired with retail's that has the same label, unique labels first, deep
# labels first.  The final colouring round's IR is paired with our object by (mnemonic family,
# concrete registers).  A node's occurrences in round 0 (instruction, operand) are followed to the
# final round (same pcode), our object, retail's instruction and retail's register there; a use
# whose register retail loaded from r1 (or a definition retail only stores to r1) votes "S" with
# that home, a use of a rematerialised constant retail recomputed votes "S" without one.

COMMUTATIVE = {"add", "addc", "adde", "and", "or", "xor", "nand", "nor", "eqv", "mullw", "mulhw", "mulhwu",
               "fadd", "fadds", "fmul", "fmuls", "ps_add", "ps_mul"}
_FAMILY = {"slwi": "rlwinm", "srwi": "rlwinm", "clrlwi": "rlwinm", "clrrwi": "rlwinm", "rotlwi": "rlwinm",
           "rotrwi": "rlwinm", "extlwi": "rlwinm", "extrwi": "rlwinm", "clrlslwi": "rlwinm", "rotlw": "rlwnm",
           "inslwi": "rlwimi", "insrwi": "rlwimi", "mfgqr": "mfspr", "mtgqr": "mtspr", "subi": "addi",
           "subis": "addis", "cmpwi": "cmpi", "cmpw": "cmp", "cmplwi": "cmpli", "cmplw": "cmpl", "not": "nor",
           "la": "addi", "subic": "addic"}
_MEMOP = re.compile(r"(-?(?:0x)?[0-9a-f]+)\((r\d+)\)")
VOLATILE = [("r", 0)] + [("r", i) for i in range(3, 13)] + [("f", i) for i in range(0, 14)]


def family(mn):
    m = mn.lower().rstrip(".+-")
    return _FAMILY.get(m, m)


class ObjCode:
    """One function of an object as data flow: rows, blocks, reaching definitions per register
    (('r', n), ('f', n), stack slots ('s', r1 displacement)), producers and labels."""

    def __init__(self, obj, sym):
        import fnside
        self.rows = []
        self.frame = 0
        for off, text, bare, rel in fnside.detailed(obj, sym):
            mn, _, ops = bare.partition(" ")
            fam = family(mn)
            regs = [(m.group(1), int(m.group(2))) for m in _REGRE.finditer(ops)]
            mem = _MEMOP.search(ops)
            row = {"off": off, "text": text, "mn": mn.rstrip("+-"), "fam": fam, "ops": ops, "regs": regs,
                   "rel": re.sub(r"@\d+", "@", rel or ""), "defs": set(), "uses": set(), "kind": "op",
                   "base": int(mem.group(2)[1:]) if mem else None,
                   "disp": int(mem.group(1), 0) if mem else None, "target": None}
            m = re.match(r"^(b\w*)\s+(?:cr\d,)?([+-]0x[0-9a-f]+)$", text)
            if m:
                row["target"] = off + int(m.group(2), 16)
            self.roles(row)
            self.rows.append(row)
        if self.rows and self.rows[0]["fam"] == "stwu" and self.rows[0]["regs"][:1] == [("r", 1)]:
            self.frame = -self.rows[0]["disp"]
        self.blocks()
        self.reaching()
        self._res = {}

    @staticmethod
    def roles(row):
        fam, mn, regs = row["fam"], row["mn"].lower().rstrip("."), row["regs"]
        n = len(regs)
        upd = re.match(r"^(l|st|psq_l|psq_st)\w*ux?$", mn) and not mn.startswith(("lmw", "stmw")) and row["base"] is not None
        if fam in ("mr", "fmr", "ps_mr") and n == 2:
            row["defs"], row["uses"], row["kind"] = {0}, {1}, "copy"
        elif fam == "stmw":
            row["uses"], row["kind"] = set(range(n)), "save"
        elif fam == "lmw":
            row["defs"], row["kind"] = set(range(n)), "save"
        elif mn.startswith(("st", "psq_st", "dcb", "icb", "cmp", "fcmp", "ps_cmp", "tw", "mt")) or fam.startswith("b"):
            row["uses"] = set(range(n))
        elif mn.startswith(("l", "psq_l", "mf")):
            row["defs"], row["uses"] = {0} if n else set(), set(range(1, n))
        elif fam == "rlwimi":
            row["defs"], row["uses"] = {0}, set(range(n))
        else:
            row["defs"], row["uses"] = ({0}, set(range(1, n))) if n else (set(), set())
        if upd:
            b = [k for k, r in enumerate(regs) if r == ("r", row["base"])]
            if b:
                row["defs"].add(b[-1])
        base1 = row["base"] == 1 and row["kind"] == "op" and fam not in ("stwu", "stmw", "lmw")
        if base1 and mn.startswith(("st", "psq_st")) and not upd:
            row["kind"] = "slotst"
        elif base1 and mn.startswith(("l", "psq_l")) and not upd:
            row["kind"] = "slotld"
        if fam == "bl":
            # the register save/restore helpers clobber nothing the body uses
            row["kind"] = "save" if row["rel"].startswith(("_save", "_rest")) else "call"

    def blocks(self):
        rows = self.rows
        at = {r["off"]: i for i, r in enumerate(rows)}
        lead = {0}
        for i, r in enumerate(rows):
            if r["fam"].startswith("b") and r["kind"] != "call":
                lead.add(i + 1)
                if r["target"] in at:
                    lead.add(at[r["target"]])
        lead = sorted(x for x in lead if x < len(rows))
        self.bstart = lead
        self.bof = [0] * len(rows)
        for k, s in enumerate(lead):
            e = lead[k + 1] if k + 1 < len(lead) else len(rows)
            for i in range(s, e):
                self.bof[i] = k
        self.succ = []
        for k, s in enumerate(lead):
            e = (lead[k + 1] if k + 1 < len(lead) else len(rows)) - 1
            r = rows[e]
            out = []
            mn = r["mn"].lower()
            if r["fam"].startswith("b") and r["kind"] != "call":
                if r["target"] in at:
                    out.append(self.bof[at[r["target"]]])
                uncond = mn in ("b", "blr", "bctr", "rfi") or (r["target"] is None and mn.endswith(("lr", "ctr")) and mn in ("blr", "bctr"))
                if not uncond and e + 1 < len(rows):
                    out.append(k + 1)
            elif e + 1 < len(rows):
                out.append(k + 1)
            self.succ.append(out)

    def dkeys(self, i):
        """[(key, position or None)] the row defines (slots: ('s', disp))."""
        r = self.rows[i]
        out = [(r["regs"][p], p) for p in sorted(r["defs"])]
        if r["kind"] == "slotst":
            out.append((("s", r["disp"]), None))
        if r["kind"] == "call":
            out += [(k, None) for k in VOLATILE]
        return out

    def ukeys(self, i):
        r = self.rows[i]
        out = [(r["regs"][p], p) for p in sorted(r["uses"])]
        if r["kind"] == "slotld":
            out.append((("s", r["disp"]), None))
        return out

    def reaching(self):
        """self.rd[i] = {key: frozenset of def sites} reaching row i's uses; a site is a row
        index or ('entry', key)."""
        nb = len(self.bstart)
        ends = [(self.bstart[k + 1] if k + 1 < nb else len(self.rows)) for k in range(nb)]
        preds = [[] for _ in range(nb)]
        for k, ss in enumerate(self.succ):
            for s in ss:
                preds[s].append(k)
        IN = [None] * nb
        OUT = [None] * nb

        def walk(k, state, record):
            st = dict(state)
            for i in range(self.bstart[k], ends[k]):
                if record is not None:
                    record[i] = {key: st.get(key, frozenset([("entry", key)])) for key, _p in self.ukeys(i)}
                for key, _p in self.dkeys(i):
                    st[key] = frozenset([i])
            return st
        keys = set()
        for i in range(len(self.rows)):
            keys |= set(k for k, _p in self.ukeys(i)) | set(k for k, _p in self.dkeys(i))
        entry = {key: frozenset([("entry", key)]) for key in keys}
        changed = True
        while changed:
            changed = False
            for k in range(nb):
                st = dict(entry) if k == 0 else {}
                for p in preds[k]:
                    if OUT[p] is None:
                        continue
                    for key, v in OUT[p].items():
                        st[key] = st.get(key, frozenset()) | v
                if IN[k] != st or OUT[k] is None:
                    IN[k] = st
                    o = walk(k, st, None)
                    if o != OUT[k]:
                        OUT[k] = o
                        changed = True
        self.rd = {}
        for k in range(nb):
            walk(k, IN[k] or {}, self.rd)
        # consumers of each def site
        self.cons = collections.defaultdict(list)
        for i, m in self.rd.items():
            for key, sites in m.items():
                for s in sites:
                    self.cons[(s, key)].append(i)

    def resolve(self, site, key, seen=None):
        """Producer tokens of the value a def site gives key: ('ins', row), ('entry', key),
        ('call', row, key), through copies and slot stores/loads."""
        memo = self._res.get((site, key))
        if memo is not None:
            return memo
        seen = seen or set()
        if (site, key) in seen:
            return frozenset()
        seen = seen | {(site, key)}
        if isinstance(site, tuple):
            out = frozenset([("entry", key if key[0] != "s" else ("s", key[1] - self.frame))])
        else:
            r = self.rows[site]
            if r["kind"] == "call" and key in VOLATILE:
                out = frozenset([("call", site, key)])
            elif r["kind"] == "copy":
                out = self.resolve_use(site, r["regs"][1], seen)
            elif r["kind"] == "slotld" and key[0] != "s":
                out = self.resolve_use(site, ("s", r["disp"]), seen)
            elif r["kind"] == "slotst" and key[0] == "s":
                out = self.resolve_use(site, r["regs"][0], seen)
            else:
                out = frozenset([("ins", site)])
        if len(seen) == 1:
            self._res[(site, key)] = out
        return out

    def resolve_use(self, i, key, seen=None):
        out = set()
        for s in self.rd.get(i, {}).get(key, ()):
            out |= self.resolve(s, key, seen)
        return frozenset(out)

    def nodes(self):
        return [i for i, r in enumerate(self.rows) if r["kind"] in ("op", "call", "save")]

    def label0(self, i):
        r = self.rows[i]
        sig = _REGRE.sub("R", r["ops"])
        if r["base"] == 1 or ("r", 1) in r["regs"]:
            sig = re.sub(r"-?(?:0x)?[0-9a-f]+(?=\(R\))", "S", sig)
        if r["target"] is not None:
            sig = ""
        return hash((r["fam"], sig, r["rel"]))

    def labels(self, depth):
        """[{row: label}] for depths 0..depth."""
        nodes = self.nodes()
        L = [{i: self.label0(i) for i in nodes}]
        uses = {i: [self.resolve_use(i, key) for key, _p in self.ukeys(i)] for i in nodes}

        def tok(t, lab):
            if t[0] == "ins":
                return lab.get(t[1], 0)
            if t[0] == "call":
                return hash(("call", self.rows[t[1]]["rel"], t[2]))
            return hash(t)
        for _d in range(depth):
            prev = L[-1]
            cur = {}
            for i in nodes:
                u = [hash(frozenset(tok(t, prev) for t in ts)) for ts in uses[i]]
                if self.rows[i]["fam"] in COMMUTATIVE:
                    u = sorted(u)
                cur[i] = hash((prev[i], tuple(u)))
            L.append(cur)
        return L


def match_code(a, b, depth=8):
    """{row of a: row of b}: instructions with equal labels, unique ones first, deepest first,
    then equal-sized groups in order."""
    import collections as _c
    La, Lb = a.labels(depth), b.labels(depth)
    m, used = {}, set()
    for uniq in (True, False):
        for d in range(depth, -1, -1):
            ga, gb = _c.defaultdict(list), _c.defaultdict(list)
            for i, l in La[d].items():
                if i not in m:
                    ga[l].append(i)
            for j, l in Lb[d].items():
                if j not in used:
                    gb[l].append(j)
            for l, xs in ga.items():
                ys = gb.get(l, [])
                if not ys or len(xs) != len(ys) or (uniq and len(xs) > 1):
                    continue
                for x, y in zip(xs, ys):
                    m[x] = y
                    used.add(y)
    return m


def ir_rows_to_obj(ir, col, cls, obj, slot_disp=None):
    """{pcode id: our object's row} for a traced round's IR: keys (mnemonic family, registers with
    class-cls virtuals coloured, other virtuals as wildcards, the r1 displacement of a local's
    memory operand: slot_disp(raw argument) -> displacement or None) aligned by difflib, the rest
    by unique key."""
    import difflib
    import collections as _c
    pre = {4: "r", 3: "f"}

    def key_ir(p):
        out = []
        for a in p["args"]:
            if a[0] == 0 and a[1] in pre:
                v = a[3]
                if a[1] == cls:
                    out.append("%s%d" % (pre[cls], v if v < 32 else col(v)))
                else:
                    out.append("%s%s" % (pre[a[1]], v if v < 32 else "?"))
            elif a[0] == 3 and slot_disp is not None and family(p["name"]).startswith(("l", "st", "psq_")):
                d = slot_disp(a[4])
                if d is not None:
                    out.append("@%d" % d)
                    dset.add(d)
        return family(p["name"]), tuple(out)
    dset = set()
    irk = []
    for b in ir:
        for p in b["pc"]:
            irk.append((p["addr"], key_ir(p)))
    ok = []
    for r in obj.rows:
        ok.append((r["fam"], tuple("%s%d" % rg for rg in r["regs"]) +
                   (("@%d" % r["disp"],) if r["base"] == 1 and r["kind"] in ("slotst", "slotld") and r["disp"] in dset else ())))

    def loose(k, kk):
        return k[0] == kk[0] and len(k[1]) == len(kk[1]) and all(x == y or (x.endswith("?") and x[0] == y[0])
                                                              for x, y in zip(k[1], kk[1]))
    out = {}
    used = set()
    sm = difflib.SequenceMatcher(None, [repr(k) for _i, k in irk], [repr(k) for k in ok], autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for d in range(i2 - i1):
                out[irk[i1 + d][0]] = j1 + d
                used.add(j1 + d)
    byk = _c.defaultdict(list)
    for j, k in enumerate(ok):
        if j not in used:
            byk[k[0]].append(j)
    n = len(irk)
    for pos, (pid, k) in enumerate(irk):
        if pid in out:
            continue
        cands = [j for j in byk.get(k[0], []) if j not in used and loose(k, ok[j])]
        if not cands:
            continue
        j = min(cands, key=lambda j: abs(j / max(1, len(ok)) - pos / max(1, n)))
        if len(cands) > 1 and len([c for c in cands if ok[c] == ok[j]]) > 1 and any("?" in x for x in k[1]):
            continue
        out[pid] = j
        used.add(j)
    # data flow: where several rows share a key, each IR instruction goes to the row its own
    # producers reach and that reaches its consumers (through the rows they are mapped to)
    defs_of, uses_of, regv = _c.defaultdict(list), _c.defaultdict(list), {}
    for b in ir:
        for p in b["pc"]:
            vs = []
            for a in p["args"]:
                if a[0] == 0 and a[1] == cls and a[3] >= 32:
                    vs.append((a[3], a[2]))
                    if a[2] & 2:
                        defs_of[a[3]].append(p["addr"])
                    if a[2] & 1:
                        uses_of[a[3]].append(p["addr"])
            regv[p["addr"]] = vs

    def score(pid, j):
        sc = 0
        for v, fl in regv.get(pid, ()):
            key = (pre[cls], col(v))
            if fl & 1 and any(out.get(d) in obj.rd.get(j, {}).get(key, ()) for d in defs_of[v]):
                sc += 1
            if fl & 2 and any(j in obj.rd.get(out.get(u), {}).get(key, ()) for u in uses_of[v] if out.get(u) is not None):
                sc += 1
        return sc
    groups = _c.defaultdict(list)
    for pid, k in irk:
        if not any(x.endswith("?") for x in k[1]):
            groups[k].append(pid)
    rows_of = _c.defaultdict(list)
    for j, k in enumerate(ok):
        rows_of[k].append(j)
    for _it in range(3):
        changed = False
        for k, pids in groups.items():
            rows = rows_of.get(k, [])
            if len(pids) < 2 or len(rows) < 2:
                continue
            cand = sorted(((score(pid, j) + (0.5 if out.get(pid) == j else 0), pid, j) for pid in pids for j in rows),
                          key=lambda x: -x[0])
            new, taken = {}, set()
            for sc, pid, j in cand:
                if pid in new or j in taken:
                    continue
                new[pid] = j
                taken.add(j)
            for pid in pids:
                if pid in new and out.get(pid) != new[pid]:
                    out[pid] = new[pid]
                    changed = True
        if not changed:
            break
    return out


def slot_of(code, k, pos):
    """The r1 displacements operand pos of row k is moved through (a frozenset): a definition only
    stored to r1 slots, a use only loaded from r1 slots; None otherwise."""
    r = code.rows[k]
    key = r["regs"][pos]
    if pos in r["defs"]:
        cs = code.cons.get((k, key), [])
        st = [c for c in cs if code.rows[c]["kind"] == "slotst" and code.rows[c]["regs"][:1] == [key]]
        if cs and len(st) == len(cs):
            return frozenset(code.rows[c]["disp"] for c in st)
        return None
    sites = code.rd.get(k, {}).get(key, ())
    if sites and all(not isinstance(s, tuple) and code.rows[s]["kind"] == "slotld" for s in sites):
        return frozenset(code.rows[s]["disp"] for s in sites)
    return None


def retail_value(code, k, pos, ours=None, j=None, m=None, ours_homes=None):
    """Retail's allocation of operand pos of row k: its register, ('S', home) when the value is
    loaded from or only stored to an r1 slot (unless ours moves it through a slot that is not one
    of our spill homes, ours_homes: then the slot is a variable in memory in both), ('S', None)
    when it is a rematerialised constant retail recomputes where ours does not."""
    r = code.rows[k]
    key = r["regs"][pos]
    d = slot_of(code, k, pos)
    if d is not None:
        od = slot_of(ours, j, pos) if ours is not None else None
        if od is None or ours_homes is None or od & ours_homes:
            return ("S", next(iter(d)) if len(d) == 1 else None)
        return key[1]
    if pos in r["defs"]:
        return key[1]
    if ours is not None and m is not None:
        rt = code.resolve_use(k, key)
        okey = ours.rows[j]["regs"][pos] if pos < len(ours.rows[j]["regs"]) else None
        ot = ours.resolve_use(j, okey) if okey else frozenset()
        if len(rt) == 1 and len(ot) == 1:
            (rk, rv), (ok_, ov) = next(iter(rt))[:2], next(iter(ot))[:2]
            if rk == "ins" and ok_ == "ins" and m.get(ov) != rv:
                rr, orr = code.rows[rv], ours.rows[ov]
                if rr["fam"] == orr["fam"] and rr["fam"] in ("li", "lis", "addi", "addis") and \
                        (rr["fam"] in ("li", "lis") or rr["regs"][1:2] in ([("r", 2)], [("r", 13)], [("r", 1)])):
                    return ("S", None)
    return key[1]


def _mapped(t, m):
    """An ObjCode producer token of ours as the matching token of retail's."""
    if t[0] == "ins":
        return ("ins", m[t[1]]) if t[1] in m else ("x", t[1])
    if t[0] == "call":
        return ("call", m.get(t[1], -1), t[2])
    return t


def retail_alloc(unit, objsym, R, cls, ours_obj, depth=8, detail=None):
    """Retail's allocation of round 0's nodes by value matching: ({node: register or 'S'},
    {node: retail's r1 home}, {node: Counter of the votes} where they disagree).  detail: a dict
    filled with the match counts and the objects."""
    import collections as _c
    rs = R[cls]
    r0, fin = rs[0], rs[-1]
    P0 = r0["params"]
    nreal, n0 = P0["nreal"], P0["nused"]
    ours = ObjCode(ours_obj, objsym)
    ret = ObjCode(os.path.join(ROOT, "build", "GUPE8P", "obj", unit + ".o"), objsym)
    m = match_code(ours, ret, depth)
    # our colours in the final round (the traced IR is the round's input: copies not yet coalesced)
    b0 = from_trace(r0["ir"])
    g0 = build(from_trace(r0["ir"]), cls, P0, exit_live_of(r0, b0, cls))
    bf = from_trace(fin["ir"])
    gf = build(from_trace(fin["ir"]), cls, fin["params"], exit_live_of(r0, bf, cls))
    tcol = {i: nd["col"] for i, nd in fin["graph"]["nodes"].items()}

    def root(al, v):
        while al[v] != v:
            v = al[v]
        return v

    def colour(v):
        return tcol.get(root(gf.alias, v), -1) if v < len(gf.alias) else -1
    fc = frame_context(R)

    def slot_disp(raw):
        if fc is None or not raw or raw[1] != 1:
            return None
        obj = struct.unpack_from("<I", raw, 6)[0]
        if obj not in fc["final"]:
            return None
        return 8 + fc["cec"] + fc["final"][obj] + struct.unpack_from("<i", raw, 2)[0]
    i2o = ir_rows_to_obj(fin["ir"], colour, cls, ours, slot_disp)
    th = traced_homes(R, cls)
    ohomes = set(th.values()) if th is not None else None
    fpc = {p["addr"]: p for b in fin["ir"] for p in b["pc"]}
    pre = {4: "r", 3: "f"}
    votes = _c.defaultdict(_c.Counter)
    remat = _c.defaultdict(list)
    for b in r0["ir"]:
        for p in b["pc"]:
            pid = p["addr"]
            fp = fpc.get(pid)
            if fp is None or pid not in i2o or len(fp["args"]) != len(p["args"]):
                continue
            j = i2o[pid]
            if j not in m:
                continue
            k = m[j]
            orow, rrow = ours.rows[j], ret.rows[k]
            if len(orow["regs"]) != len(rrow["regs"]):
                continue
            q = -1
            for ai, a in enumerate(p["args"]):
                if a[0] == 0 and a[1] in pre:
                    q += 1
                if not (a[0] == 0 and a[1] == cls and a[3] >= nreal):
                    continue
                n = root(g0.alias, a[3])
                if n >= n0 or n < nreal:
                    continue
                qq = q
                if orow["fam"] in COMMUTATIVE and q in orow["uses"] and len(orow["uses"]) == 2:
                    us = sorted(orow["uses"])
                    lo = [ours.resolve_use(j, orow["regs"][u]) for u in us]
                    lr = [ret.resolve_use(k, rrow["regs"][u]) for u in us]
                    mo = [frozenset(_mapped(t, m) for t in s) for s in lo]
                    if mo[0] != lr[0] and mo[0] == lr[1] and mo[1] == lr[0]:
                        qq = us[1] if q == us[0] else us[0]
                if rrow["regs"][qq][0] != pre[cls]:
                    continue
                v = retail_value(ret, k, qq, ours, j, m, ohomes)
                # calibration on ours: the slot reading must give OUR allocation of this operand
                # (the final round's register is n itself, or a spill temporary of n); where it does
                # not (a peephole merged a reload, a value both stored and used), retail's reading
                # of the same shape is not trusted
                fa = fp["args"][ai]
                ospill = not (fa[0] == 0 and fa[1] == cls and fa[3] < n0 and root(gf.alias, fa[3]) == root(gf.alias, n))
                gs = q < len(orow["regs"]) and slot_of(ours, j, q) is not None
                if gs != ospill:
                    if ospill:
                        if not isinstance(v, tuple):
                            continue
                    else:
                        v = rrow["regs"][qq][1]
                votes[n][v] += 1
                if n in g0.x8 and qq in rrow["uses"] and not isinstance(v, tuple):
                    rt = ret.resolve_use(k, rrow["regs"][qq])
                    if len(rt) == 1 and next(iter(rt))[0] == "ins":
                        remat[n].append((k, next(iter(rt))[1], v))
    # a rematerialisable node (one li/lis/addi-from-base definition): retail spilled it when its
    # uses read DIFFERENT copies of the definition (spill code recomputes it at each using
    # instruction), one copy each, in the user's block
    for n, us in remat.items():
        prod = {}
        for k, p, _v in us:
            prod[k] = p
        if not prod:
            continue
        ps = set(prod.values())
        local = all(ret.bof[p] == ret.bof[k] and len(set(c for c in ret.cons.get((p, ret.rows[p]["regs"][0]), []))) == 1
                    for k, p in prod.items())
        if (len(ps) > 1 or len(prod) == 1) and local and len(ps) == len(prod):
            if len(prod) == 1:
                # one using instruction: spilled if ours' own definition (when ours keeps it) is
                # not the copy retail reads
                defs = [i2o[q["addr"]] for b in r0["ir"] for q in b["pc"] if q["addr"] in i2o and q["addr"] in fpc
                        and any(a[0] == 0 and a[1] == cls and a[2] & 2 and root(g0.alias, a[3]) == n for a in q["args"])]
                if defs and m.get(defs[0]) == next(iter(ps)):
                    continue
            votes[n] = _c.Counter({("S", None): len(us)})
        elif len(ps) == 1 and len(prod) > 1:
            votes[n] = _c.Counter(v for _k, _p, v in us)
    want, homes, conf = {}, {}, {}
    for n, c in votes.items():
        (v, _cnt), = c.most_common(1)
        if isinstance(v, tuple):
            want[n] = "S"
            if v[1] is not None:
                homes[n] = v[1]
        else:
            want[n] = v
        if len(c) > 1:
            conf[n] = c
    if detail is not None:
        detail.update(ours=ours, ret=ret, match=m, ir2obj=i2o, votes=votes)
    return want, homes, conf


# ---------------------------------------------------------------------------------------------
# Studies: one traced function, its model rounds, retail's target and what-if searches

def retail_homes(unit, objsym):
    """r1 displacements of retail's spill stores in the body (stw/stb/sth/stfd to r1 that are
    not the register saves), in order of first appearance."""
    import fnside
    out = []
    for _o, _h, t in fnside.instructions(os.path.join(ROOT, "build", "GUPE8P", "obj", unit + ".o"), objsym):
        m = re.match(r"(stw|sth|stb|stfs|stfd)\s+[rf]\d+,(\d+)\(r1\)", t)
        if m and int(m.group(2)) not in out:
            out.append(int(m.group(2)))
    return out


def retail_low(unit, objsym):
    """The lowest saved GPR retail's prologue stores (stmw rN, or stw rN to r1), None if none."""
    import fnside
    regs = []
    for k, (_o, _h, t) in enumerate(fnside.instructions(os.path.join(ROOT, "build", "GUPE8P", "obj", unit + ".o"), objsym)):
        if k > 40:
            break
        m = re.match(r"stmw\s+r(\d+),", t) or re.match(r"stw\s+r(1[3-9]|2\d|3[01]),-?\d+\(r1\)", t)
        if m:
            regs.append(int(m.group(1)))
    return min(regs) if regs else None


class Study:
    """A function traced once (trace()), with the model's rounds, names and retail's registers.
    target = {"spill0": [nodes retail spills in round 0] (optional), "homes": {node: r1
    displacement} (optional), "low": lowest saved register retail uses (optional), "cols":
    {node: retail register}} (default: retail_want of the final traced round)."""

    def __init__(self, unit, sym, src=None, cls=4, objsym=None, R=None):
        import copy as _copy
        self.copy = _copy
        self.unit, self.sym, self.cls = unit, sym, cls
        self.objsym = objsym or sym
        obj = os.path.join(ROOT, "build", "t", "spillsim_study_%d.o" % threading.get_ident())
        self.R = R or trace(unit, sym, src, live=True, obj=obj)
        rs = self.R[cls]
        self.P = rs[0]["params"]
        self.b0 = from_trace(rs[0]["ir"])
        self.ex = exit_live_of(rs[0], self.b0, cls)
        self.homes = round0_sizes(rs[0])
        names = {}
        for r in rs:
            names.update(names_of(r))
        self.desc = describe(from_trace(rs[0]["ir"]), cls, names)
        self.base = self.run()
        try:
            if R is not None:
                self.want, self.rhomes, self.conflicts = {}, {}, {}
            elif Study.old_target:
                self.want, self.conflicts = retail_want(unit, self.objsym, rs[-1], cls, obj)
                self.rhomes = {}
            else:
                self.want, self.rhomes, self.conflicts = retail_alloc(unit, self.objsym, self.R, cls, obj)
        except Exception as e:
            print("spillsim: retail target not read (%r)" % e, file=sys.stderr)
            self.want, self.rhomes, self.conflicts = {}, {}, {}
        if R is None and os.path.exists(obj):
            os.remove(obj)
        n0 = self.P["nused"]
        fn = rs[-1].get("graph", {}).get("nodes", {}) if Study.old_target else {}
        self.target = {"low": retail_low(unit, self.objsym) if R is None else None,
                       "cols": {i: c for i, c in self.want.items()
                                if self.P["nreal"] <= i < n0 and not fn.get(i, {}).get("flags", 0) & 4}}
        if self.rhomes:
            self.target["homes"] = dict(self.rhomes)

    old_target = False   # True: wave 63's sequence-aligned retail_want (no spills, no homes)

    def name(self, i):
        return "v%d %s" % (i, self.desc.get(i, "?"))

    pre = {}

    def run(self, mods=None, blocks=None, P=None):
        b = self.copy.deepcopy(self.b0) if blocks is None else blocks
        return allocate(b, self.cls, P or self.P, self.ex, osize=self.homes,
                        mods=self.pre if mods is None else mods)

    def outcome(self, sim):
        fin = sim[-1]
        n0 = self.P["nused"]
        nreal = self.P["nreal"]
        used = set(c for i, c in enumerate(fin["col"]) if nreal <= i < fin["g"].n and fin["g"].alias[i] == i
                   and c >= 13 and i not in fin["spilled"] and i not in getattr(fin["g"], "frozen", ()))
        cols = {}
        for i in range(nreal, n0):
            if any(i in r["spilled"] for r in sim):
                cols[i] = "S"
            elif i < fin["g"].n and fin["g"].alias[i] == i:
                cols[i] = fin["col"][i]
        return {"spills": [sorted(r["spilled"]) for r in sim], "low": min(used) if used else None,
                "homes": frame_homes(self.R, self.cls, sim, self.homes), "cols": cols}

    def score(self, o, target=None):
        """(problems, text): spill set, slots, lowest saved register and colour mismatches."""
        t = target or self.target
        bad = 0
        txt = []
        if "spill0" in t:
            got = set(x for x in o["spills"][0] if x < self.P["nused"])
            if got != set(t["spill0"]):
                bad += 10
                txt.append("round-0 spills %s" % sorted(got))
        if "homes" in t and o["homes"] is not None:
            got = {i: d for (k, i), d in o["homes"].items()}
            wrong = {i: got.get(i) for i, d in t["homes"].items() if got.get(i) != d}
            if wrong:
                bad += 10
                txt.append("homes %s" % wrong)
        if "low" in t and o["low"] != t["low"]:
            bad += 10
            txt.append("lowest saved r%s" % o["low"])
        mism = [(i, o["cols"].get(i), c) for i, c in sorted(t["cols"].items()) if o["cols"].get(i) != c]
        bad += len(mism)
        if mism:
            txt.append("colours " + ", ".join("%s r%s (retail r%s)" % (self.name(i)[:22], a, c) for i, a, c in mism[:12])
                       + (" ..." if len(mism) > 12 else ""))
        return bad, "; ".join(txt) or "retail's allocation"

    def round_ir(self, k, mods=None):
        """The IR a model round k starts from (the base run, or with mods)."""
        b = self.copy.deepcopy(self.b0)
        P = self.P
        n = P["nused"]
        for j in range(k):
            Pr = dict(P, nused=n)
            g = build(b, self.cls, Pr, self.ex)
            for fn in (mods or {}).get(j, []):
                Pr = fn(g, b, Pr) or Pr
            order, cost = simplify(g, kcount(Pr), Pr["nreal"], P["first_new"], lambda: spill_costs(b, self.cls, g, Pr))
            col, spilled = assign(g, order, Pr)
            n = insert_spills(b, self.cls, g, [i for i in spilled if i < n], Pr)
        return b, n


def ir_insert(blocks, at, ins):
    """Insert instruction ins before position at = (block, index) (index 0: the block's head)."""
    bi, ii = at
    blocks[bi]["ins"].insert(ii, ins)
    return blocks


def ir_op(name, cls, d, uses, imm=3):
    """A plain IR instruction `name d, uses..., imm` (not a copy, not rematerialisable unless name
    is LI/LIS, deletable when its result is dead)."""
    args = [[0, cls, 2, d, None]] + [[0, cls, 1, u, None] for u in uses] + [[2, 0, imm, imm, None]]
    return {"id": new_id(), "op": -1, "name": name, "flags": 0, "args": args}


def loops_of(blocks):
    """[(head, tail)]: block ranges closed by a back edge (tail -> head, head <= tail)."""
    out = []
    for t, b in enumerate(blocks):
        for s in b["succs"]:
            if s <= t:
                out.append((s, t))
    return sorted(set(out))


def block_text(st, blocks, bi, n=3):
    """A block in source terms: its weight, the variables it names, its first instructions."""
    b = blocks[bi]
    names = []
    for ins in b["ins"]:
        for a in ins["args"]:
            if a[0] == 0 and a[1] == st.cls and a[3] >= st.P["nreal"]:
                nm = st.desc.get(a[3], "")
                if nm and not nm.startswith("<") and nm not in names:
                    names.append(nm)
    first = "; ".join(fmt_ins(i, st.cls)[:26] for i in b["ins"][:n])
    return "block %d (weight %d; names %s; starts %s)" % (bi, b["weight"], ",".join(names[:6]) or "-", first)


def remap_study(st, p, c, newdesc=None):
    """A Study whose nodes >= p are renumbered +c (room for c new nodes numbered p..p+c-1):
    IR, parameters, homes, names, target and fixed changes.  Returns (study, mapping)."""
    top = st.P["nused"] + 4096
    mp = {i: i + c for i in range(p, top)}
    d = object.__new__(Study)
    d.__dict__.update(st.__dict__)
    d.b0 = ir_renumber(st.copy.deepcopy(st.b0), st.cls, mp)
    P = dict(st.P)
    for key in ("nused", "first_new", "clo", "chi"):
        if P[key] >= p:
            P[key] += c
    d.P = P
    d.homes = {mp.get(i, i): v for i, v in st.homes.items()}
    d.desc = {mp.get(i, i): v for i, v in st.desc.items()}
    d.desc.update(newdesc or {})
    t = dict(st.target)
    t["cols"] = {mp.get(i, i): v for i, v in st.target["cols"].items()}
    if "homes" in t:
        t["homes"] = {mp.get(i, i): v for i, v in st.target["homes"].items()}
    if "spill0" in t:
        t["spill0"] = [mp.get(i, i) for i in t["spill0"]]
    d.target = t
    d.ex = {k: _remap_bits(v, mp) for k, v in st.ex.items()}
    d.pre = remap_mods(st.pre, mp)
    d.base = None
    return d, mp


def _remap_bits(v, mp):
    out = 0
    while v:
        low = v & -v
        j = low.bit_length() - 1
        v ^= low
        out |= 1 << mp.get(j, j)
    return out


def remap_target(t, mp):
    t2 = dict(t)
    t2["cols"] = {mp.get(i, i): v for i, v in t["cols"].items()}
    if "homes" in t:
        t2["homes"] = {mp.get(i, i): v for i, v in t["homes"].items()}
    if "spill0" in t:
        t2["spill0"] = [mp.get(i, i) for i in t["spill0"]]
    return t2


def first_local(st):
    """The first number after the parameters' variables (declared locals are numbered after them,
    in reverse declaration order): one past the last node defined in the entry blocks by a copy of
    an argument register (r3-r10 / f1-f8)."""
    last = st.P["nreal"] - 1
    for blk in st.b0[:3]:
        for ins in blk["ins"]:
            a = ins["args"]
            if ins["flags"] & F_MOVE and len(a) > 1 and a[0][0] == 0 and a[0][1] == st.cls and a[1][0] == 0                     and (3 <= a[1][3] <= 10 if st.cls == 4 else 1 <= a[1][3] <= 8) and a[0][3] < st.P["clo"]:
                last = max(last, a[0][3])
    return last + 1


DEAD_POS = []    # extra numbering positions for the 'dead' what-if (--deadpos)


def dead_candidates(st, pre, numbering=("top", "first", "last")):
    """IR what-ifs 'dead' (a value present in round 0 only, wave 63 C5's x_ys_end): X = a multiply
    at the head of block a, read only by a dead multiply D at the head of block b.  The allocator's
    dead-code pass (0x57C110) deletes D in round 0 AFTER liveness was computed with it, so X is live
    from a to b in round 0 (its definition survives, it is coloured or spilled there) and its own
    definition is dead from round 1 on (no instruction, no home - if it was coloured).
    'deaduse': an existing value V read by a dead multiply at the head of block b: V's range
    reaches b in round 0 only.  Numbering of X and D (D one below X, as `T X, D;` declares them):
    'top' (temporaries numbered after every node), 'first' (declared last: the lowest local
    numbers, right after the parameters), 'last' (declared first: the highest local numbers), or
    any position in DEAD_POS (--deadpos)."""
    nreal, n0 = st.P["nreal"], st.P["nused"]
    blocks = st.b0
    nb = len(blocks)
    use, dfn, lin, lout = liveness(blocks, st.cls, st.ex)
    reach = []
    for a in range(nb):
        seen, todo = set(), list(blocks[a]["succs"])
        while todo:
            x = todo.pop()
            if x not in seen:
                seen.add(x)
                todo += blocks[x]["succs"]
        reach.append(seen)
    # X's operand: the stack pointer, so that no value's range or cost changes (in source, any
    # value live there: its cost grows by 2 x the block's weight)
    y = st.P["sp"]
    for a in range(nb):
        for b in range(nb):
            if b == a or b not in reach[a]:
                continue
            for num in list(numbering) + ["@%d" % x for x in DEAD_POS]:
                if num == "top":
                    X, D, p = n0, n0 + 1, None
                else:
                    p = first_local(st) if num == "first" else st.P["clo"] if num == "last" else int(num[1:])
                    X, D = p + 1, p
                lab = "dead chain (%s): X = (a value live there) * 3 at the head of %s, read only by a dead D = X * 3 at the head of %s" % (
                    num, block_text(st, blocks, a, 1), block_text(st, blocks, b, 1))

                def irf(blk, a=a, b=b, X=X, D=D, y=y):
                    ir_insert(blk, (b, 0), ir_op("MULLI", st.cls, D, [X]))
                    ir_insert(blk, (a, 0), ir_op("MULLI", st.cls, X, [y]))
                    return blk
                if p is None:
                    P2 = dict(st.P, nused=n0 + 2, first_new=st.P["first_new"] + 2)
                    yield (lab, pre, irf, P2, None, (X, D))
                else:
                    yield (lab, None, irf, None, (p, 2), (X, D))
    for v in range(nreal, n0):
        if not st.base[0]["g"].adj[v]:
            continue
        defb = set(bi for bi, blk in enumerate(blocks) for ins in blk["ins"] if v in regs(ins, st.cls, 2))
        for b in range(nb):
            if lin[b] >> v & 1 or not any(b in reach[x] for x in defb):
                continue
            lab = "dead use of %s at the head of %s (round 0 only)" % (st.name(v)[:24], block_text(st, blocks, b, 1))

            def irf(blk, b=b, v=v):
                return ir_insert(blk, (b, 0), ir_op("MULLI", st.cls, n0, [v]))
            yield (lab, pre, irf, dict(st.P, nused=n0 + 1, first_new=st.P["first_new"] + 1), None, (n0,))


def weight_candidates(st, pre):
    """IR what-ifs 'weight' (wave 63 C8: an inner loop whose body starts with an asm statement has
    the outer loop's weight, 8 instead of 64): one block's, or one loop's blocks', weight times 8 or
    divided by 8 (spill cost = weight x (defs + 2 x uses), 0x57DB30)."""
    blocks = st.b0
    ranges = [((bi, bi), "%s" % block_text(st, blocks, bi)) for bi in range(len(blocks))]
    ranges += [((h, t), "the loop of blocks %d..%d (head %s)" % (h, t, block_text(st, blocks, h))) for h, t in loops_of(blocks) if t > h]
    for (h, t), what in ranges:
        for f in (8, 0.125):
            if f < 1 and all(blocks[x]["weight"] < 8 for x in range(h, t + 1)):
                continue

            def irf(blk, h=h, t=t, f=f):
                for x in range(h, t + 1):
                    blk[x]["weight"] = max(1, int(blk[x]["weight"] * f))
                return blk
            yield ("weight x%s: %s" % ("8" if f > 1 else "1/8", what), pre, irf, None, None, None)


def candidates(st, kinds, rounds=(0,), pre=None, focus=None):
    """What-if candidates (label, mods, ir_fn or None, P or None, renumbering (p, c) or None,
    watched new nodes or None).  pre = mods applied before each candidate's own (a fixed first
    change, e.g. {0: [mod_unavailable(14)]}).  Kinds: k1 (one register fewer), edge (one edge added
    or removed), phantom (a node at each distinct live set: degree-only = a coalesced copy, or
    ordinary with a low / high spill cost), cost (one node's spill cost halved / doubled), copy (IR:
    a second, uncoalesced name for a value, read by a suffix of its uses or one use), swap (IR: two
    declared locals' numbers exchanged = declaration order), dead (IR: a value present in round 0
    only, and a dead use lengthening an existing value in round 0 only), weight (IR: a block's or
    a loop's weight x8 or /8).  focus = nodes the edge, cost and copy what-ifs are limited to."""
    pre = pre or {}

    def merged(k, fn):
        m = {r: list(v) for r, v in pre.items()}
        m.setdefault(k, []).append(fn)
        return m
    nreal = st.P["nreal"]
    for k in rounds:
        if "k1" in kinds:
            for r in st.P["saved"]:
                if st.P["bstate"][r] == 0:
                    yield ("round %d: r%d not available" % (k, r), merged(k, mod_unavailable(r)), None, None, None, None)
        if k >= len(st.base) and not pre:
            continue
        if any(x in kinds for x in ("edge", "phantom", "cost")):
            bk, nk = st.round_ir(k, pre)
            g = build(st.copy.deepcopy(bk), st.cls, dict(st.P, nused=nk), st.ex)
            nodes = [i for i in range(nreal, g.n) if g.alias[i] == i]
        if "edge" in kinds:
            for ai, a in enumerate(nodes):
                for b in nodes[ai + 1:]:
                    if focus and a not in focus and b not in focus:
                        continue
                    if b in g.adj[a]:
                        yield ("round %d: no edge %s - %s" % (k, st.name(a)[:20], st.name(b)[:20]),
                               merged(k, mod_edges(remove=[(a, b)])), None, None, None, None)
                    else:
                        yield ("round %d: edge %s - %s" % (k, st.name(a)[:20], st.name(b)[:20]),
                               merged(k, mod_edges(add=[(a, b)])), None, None, None, None)
        if "phantom" in kinds:
            seen = set()
            for bi, ii, iid, live in live_points(bk, st.cls, st.ex, nreal):
                if live in seen or not live:
                    continue
                seen.add(live)
                where = "after block %d ins %d" % (bi, ii)
                yield ("round %d: coalesced copy live %s (%d neighbours)" % (k, where, len(live)),
                       merged(k, mod_phantom(live, degree_only=True)), None, None, None, None)
                for c in (1, 10 ** 6):
                    yield ("round %d: value live %s, cost %d" % (k, where, c),
                           merged(k, mod_phantom(live, cost=c)), None, None, None, None)
        if "cost" in kinds:
            for i in nodes:
                if focus and i not in focus:
                    continue
                for f in (0.5, 2):
                    yield ("round %d: %s cost x%s" % (k, st.name(i)[:24], f), merged(k, mod_costx(i, f, st.cls)),
                           None, None, None, None)
    n0 = st.P["nused"]
    if "copy" in kinds:
        P2 = dict(st.P, nused=n0 + 1, first_new=st.P["first_new"] + 1)
        for src in range(nreal, n0):
            if focus and src not in focus:
                continue
            d = ir_find(st.b0, lambda ins: any(a[0] == 0 and a[1] == st.cls and a[3] == src and a[2] & 2 for a in ins["args"]))
            u = ir_find(st.b0, lambda ins: any(a[0] == 0 and a[1] == st.cls and a[3] == src and a[2] & 1 for a in ins["args"]))
            if not d or not u:
                continue
            for j in range(len(u)):
                for lab, ren in (("uses %d.. of %d" % (j + 1, len(u)), u[j:]), ("use %d of %d" % (j + 1, len(u)), [u[j]])):
                    def irf(b, src=src, at=d[-1], ren=ren):
                        return ir_copy(b, st.cls, src, at, ren, n0)
                    yield ("second name for %s read by its %s" % (st.name(src)[:24], lab), pre, irf, P2, None, None)
    if "swap" in kinds:
        band = range(nreal, st.P["clo"])
        for a in band:
            for b in band:
                if b <= a or not (st.base[0]["g"].adj[a] or st.base[0]["g"].alias[a] != a) \
                        or not (st.base[0]["g"].adj[b] or st.base[0]["g"].alias[b] != b):
                    continue

                def irf(blk, a=a, b=b):
                    for bb in blk:
                        for ins in bb["ins"]:
                            for x in ins["args"]:
                                if x[0] == 0 and x[1] == st.cls and x[3] in (a, b):
                                    x[3] = a + b - x[3]
                    return blk
                yield ("numbers of %s and %s exchanged" % (st.name(a)[:20], st.name(b)[:20]), pre, irf, None, None, None)
    if "dead" in kinds:
        for c in dead_candidates(st, pre):
            yield c
    if "weight" in kinds:
        for c in weight_candidates(st, pre):
            yield c


def watch_text(sim, nodes):
    """How watched (new) nodes fare round by round: degree, colour or spill, gone."""
    out = []
    for x in nodes:
        parts = []
        for k, r in enumerate(sim):
            g = r["g"]
            if x >= g.n or (not g.adj[x] and g.alias[x] == x):
                parts.append("r%d gone" % k)
                break
            if g.alias[x] != x:
                parts.append("r%d coalesced" % k)
                continue
            parts.append("r%d deg %d %s" % (k, len(g.adj[x]), "spilled" if x in r["spilled"] else "r%d" % r["col"][x]))
        out.append("v%d: %s" % (x, ", ".join(parts)))
    return "; ".join(out)


def run_candidate(st, cand, target=None):
    """(problems, outcome text, study the candidate's numbers refer to) of one candidate."""
    label, mods, irf, P, remap, watch = cand
    s = st
    t = target
    if remap:
        s, mp = remap_study(st, remap[0], remap[1])
        if mods is None:
            mods = s.pre
        P = P or s.P
        if target is not None:
            t = remap_target(target, mp)
    b = s.copy.deepcopy(s.b0)
    if irf:
        b = irf(b)
    sim = allocate(b, s.cls, P or s.P, s.ex, osize=s.homes, mods=mods)
    o = s.outcome(sim)
    bad, txt = s.score(o, t)
    txt = "spills %s, lowest saved r%s; %s" % (o["spills"], o["low"], txt)
    if watch:
        txt += "; new nodes: " + watch_text(sim, watch)
    return bad, txt, s


def search(st, kinds, rounds=(0,), pre=None, top=15, target=None, focus=None):
    """Run every candidate; [(problems, label, outcome text, candidate)] best first."""
    out = []
    for cand in candidates(st, kinds, rounds, pre, focus):
        try:
            bad, txt, _s = run_candidate(st, cand, target)
        except Exception as e:  # a what-if the model cannot run (reported, not hidden)
            out.append((10 ** 6, cand[0], "model error %r" % e, cand))
            continue
        out.append((bad, cand[0], txt, cand))
    out.sort(key=lambda x: x[0])
    return out[:top] if top else out


def derive(st, irf=None, P=None, mods=None, remap=None):
    """A Study of the same function with an IR change (irf) and/or a new P applied for good, and
    mods as its fixed first change (st.pre); remap = (p, c): renumber first (a candidate that
    adds numbered nodes)."""
    if remap:
        d, _mp = remap_study(st, remap[0], remap[1])
        if mods is None:
            mods = d.pre
        P = P or d.P
    else:
        d = object.__new__(Study)
        d.__dict__.update(st.__dict__)
    if irf:
        d.b0 = irf(d.copy.deepcopy(d.b0))
    d.P = P or d.P
    d.pre = mods or {}
    d.base = d.run(d.pre)
    return d


def derive_cand(st, cand, target=None):
    """(the derived Study, its target) after applying one search candidate for good."""
    label, mods, irf, P, remap, watch = cand
    t = target
    if remap and target is not None:
        _d, mp = remap_study(st, remap[0], remap[1])
        t = remap_target(target, mp)
    return derive(st, irf, P, mods, remap), t


def _wrong_focus(cur, t):
    o = cur.outcome(cur.base)
    return set(i for i, c in t["cols"].items() if o["cols"].get(i) != c)


def greedy(st, kinds, rounds=(0,), steps=3, target=None, focus=None, log=print):
    """Chain the best single change steps times (each step searched on top of the last);
    focus "wrong" is recomputed after every step.  Returns [(problems, label)]."""
    chain = []
    cur = st
    t = target or st.target
    for k in range(steps):
        f = _wrong_focus(cur, t) if focus == "wrong" else focus
        res = search(cur, kinds, rounds, cur.pre, 1, t, f)
        if not res:
            break
        bad, label, txt, cand = res[0]
        chain.append((bad, label))
        log("step %d: %4d  %s\n          %s" % (k + 1, bad, label, txt))
        if bad == 0:
            break
        cur, t = derive_cand(cur, cand, t)
    return chain


def beam(st, kinds, rounds=(0,), steps=3, width=4, target=None, focus=None, log=print, kinds_by_step=None):
    """Combinations of up to `steps` changes: after each step the `width` best distinct states are
    kept and each is searched again (kinds_by_step: a list of kind lists per step, else kinds).
    Returns [(problems, [labels])] best first."""
    t0 = target or st.target
    states = [(st.score(st.outcome(st.base), t0)[0], [], st, t0)]
    best = []
    for k in range(steps):
        ks = kinds_by_step[k] if kinds_by_step and k < len(kinds_by_step) else kinds
        nxt = []
        for _bad, labels, cur, t in states:
            f = _wrong_focus(cur, t) if focus == "wrong" else focus
            for bad, label, txt, cand in search(cur, ks, rounds, cur.pre, max(width * 3, 10), t, f):
                nxt.append((bad, labels + [label], txt, cur, cand, t))
        nxt.sort(key=lambda x: x[0])
        seen = set()
        states = []
        for bad, labels, txt, cur, cand, t in nxt:
            key = (bad, txt)
            if key in seen:
                continue
            seen.add(key)
            log("step %d: %4d  %s\n          %s" % (k + 1, bad, "  +  ".join(labels), txt[:400]))
            best.append((bad, labels, txt))
            if len(states) < width:
                d, t2 = derive_cand(cur, cand, t)
                states.append((bad, labels, d, t2))
            if len(seen) >= width:
                break
        if states and states[0][0] == 0:
            break
    best.sort(key=lambda x: x[0])
    return best


def show(st, sim=None, target=None):
    """Lines: rounds, homes and the node table against retail."""
    sim = sim or st.base
    t = target or st.target
    lines = ["K %d, nreal %d, nused %d, coalescing range %d..%d, first_new %d" % (
        kcount(st.P), st.P["nreal"], st.P["nused"], st.P["clo"], st.P["chi"], st.P["first_new"])]
    lines += summary(sim, st.P, st.desc)
    fh = frame_homes(st.R, st.cls, sim, st.homes)
    if fh:
        lines.append("spill homes: " + ", ".join("%s %d(r1)" % (st.name(i)[:20], d) for (k, i), d in sorted(fh.items(), key=lambda kv: kv[1])))
    g0 = sim[0]["g"]
    o = st.outcome(sim)
    lines.append("node  name                              cost   deg  final  retail")
    for i in range(st.P["nreal"], st.P["nused"]):
        if not g0.adj[i] and g0.alias[i] == i:
            continue
        c = o["cols"].get(i, "c")
        w = t["cols"].get(i, "")
        cost = sim[0]["cost"][i] if sim[0]["cost"] else ""
        lines.append("v%-4d %-32s %6s %5d %6s %7s%s" % (i, st.desc.get(i, "?")[:32], cost, len(g0.adj[i]), c, w,
                                                     "  <--" if w != "" and w != c else ""))
    return lines


def parse_target(st, args):
    t = dict(st.target)
    t["cols"] = dict(t["cols"])
    for kv in (args.want or "").split(","):
        if "=" in kv:
            k, v = kv.split("=")
            t["cols"][int(k.lstrip("v"))] = int(v.lstrip("r"))
    if args.spills:
        t["spill0"] = [int(x.lstrip("v")) for x in args.spills.split(",")]
    if args.homes:
        t["homes"] = dict(t.get("homes", {}))
        t["homes"].update({int(k.lstrip("v")): int(v) for k, v in (x.split("=") for x in args.homes.split(","))})
    if args.low:
        t["low"] = args.low
    return t


SELFCHECK = [("CRI/cftcnv", None), ("CRI/cft", None), ("CRI/adx_adpcm", None),
             ("CRI/mwsffrm", "fn_80402AF8"), ("RenderWare/RpTriStrip", "fn_8045D898"),
             ("Game/PlayerShadowMotion", "__sinit_PlayerShadowMotion_cpp"),
             ("PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/strtold", "__strtold"),
             ("CRI/mwsfcre", "fn_8040543C"), ("CRI/sfd_hn", "fn_803F9808"),
             ("RenderWare/RpCollision", None), ("RenderWare/RwPaletteQuantize", None)]
# Retail targets read by hand from retail's asm (wave 63 X4 / wave 64 X5): fn_804091B4 in wave 63's
# all-variable shape, whose instruction count and schedule differ from retail's
TARGETCHECK = [("CRI/cftcnv", "fn_804091B4", "CRI_cftcnv_W63C8a:v_cl",
                {"u": 10, "v": 11, "cpw": 15, "ypw": 8, "skip": 9, "p": 17, "out0": 3, "out1": 4, "ys": 6,
                 "pu0": 7, "pv0": 8, "ut": 12, "vt": 31, "zero": 0, "y": ("S", 16), "bh": ("S", 8),
                 "bw": ("S", 12)})]


# What-ifs checked against the source change compiled (wave 64 X5): (unit, function, starting
# form, compiled form, what-if kind, label prefix and parts, DEAD_POS).  The modelled change must
# give the compiled form's allocation: every named node's colour or spill, and the spill homes.
WHATIFCHECK = [("CRI/cftcnv", "fn_8040977C", "CRI_cftcnv_W62C5a:sh_mid_s", "CRI_cftcnv_W63C5a:x_ys_end", "dead",
                ("dead chain (@37): ", "head of block 7 (", "dead D = X * 3 at the head of block 14 ("), [37]),
               ("CRI/cftcnv", "fn_804091B4", "CRI_cftcnv_W63C8a:v_or_zgq", "CRI_cftcnv_W63C8a:v_cl", "weight",
                ("weight x8: block 6 (",), [])]


def whatif_check(unit, name, base, compiled, kind, parts, pos):
    """Problems of one modelled source change against its compiled form (see WHATIFCHECK)."""
    DEAD_POS[:] = pos
    try:
        st = Study(unit, name, variant_source(unit, base))
        cs = Study(unit, name, variant_source(unit, compiled))
        cands = [c for c in candidates(st, [kind]) if c[0].startswith(parts[0]) and all(x in c[0] for x in parts[1:])]
    finally:
        DEAD_POS[:] = []
    if len(cands) != 1:
        return 1, ["%d candidates match %r" % (len(cands), parts)]
    d, _t = derive_cand(st, cands[0])
    o, oc = d.outcome(d.base), cs.outcome(cs.base)
    by = {d.desc.get(i): c for i, c in o["cols"].items() if not d.desc.get(i, "<").startswith("<")}
    byc = {cs.desc.get(i): c for i, c in oc["cols"].items() if not cs.desc.get(i, "<").startswith("<")}
    bad = ["%s %s (compiled %s)" % (n, by.get(n), byc[n]) for n in sorted(byc) if n in by and by[n] != byc[n]]
    hs = sorted((o["homes"] or {}).values())
    hc = sorted((oc["homes"] or {}).values())
    if hs != hc:
        bad.append("homes %s (compiled %s)" % (hs, hc))
    if [len(x) for x in o["spills"]] != [len(x) for x in oc["spills"]]:
        bad.append("spills per round %s (compiled %s)" % ([len(x) for x in o["spills"]], [len(x) for x in oc["spills"]]))
    return len(bad), bad


def target_check(unit, name, R, obj, c):
    """Problems of the retail target reader on a function whose code is retail's byte for byte:
    the target must be our own allocation (colours, spills, homes)."""
    import fnside
    ours = [t for _o, t, _b, _r in fnside.detailed(obj, name)]
    ret = [t for _o, t, _b, _r in fnside.detailed(os.path.join(ROOT, "build", "GUPE8P", "obj", unit + ".o"), name)]
    if not ours or ours != ret:
        return None, ""
    st = Study(unit, name, cls=c, R=R)
    want, homes, _conf = retail_alloc(unit, name, R, c, obj)
    t = {"cols": want, "homes": homes} if homes else {"cols": want}
    return st.score(st.outcome(st.base), t)


def selfcheck():
    """Validate the model on whole units and multi-round matched functions, and the retail
    target reader on every byte-identical function among them (it must read our own allocation)
    and on hand-read targets; 0 = all exact."""
    tot = ttot = nt = 0
    for unit, sym in SELFCHECK:
        obj = os.path.join(ROOT, "build", "t", "spillsim_check_%s.o" % os.path.basename(unit))
        F = trace(unit, sym, live=True, obj=obj)
        F = {sym: F} if sym else F
        for name in sorted(F):
            for c in sorted(k for k in F[name] if isinstance(k, int)):
                bad, lines = validate(F[name], c)
                tot += bad
                tb, ttxt = target_check(unit, name, F[name], obj, c)
                if tb is not None:
                    nt += 1
                    ttot += tb
                if bad or tb or len(F[name][c]) > 1:
                    print("%-22s %-30s class %d: %d rounds, spills %s, %d problems%s" % (
                        unit.split("/")[-1], name[:30], c, len(F[name][c]),
                        [len(r.get("slots", {})) for r in F[name][c]], bad,
                        "" if tb is None else ", target %d" % tb))
                    for l in lines[:6] if bad else ():
                        print("    ", l)
                    if tb:
                        print("     target:", ttxt[:300])
        print("%s: %d functions checked" % (unit, len(F)))
    for unit, name, spec, known in TARGETCHECK:
        obj = os.path.join(ROOT, "build", "t", "spillsim_check_t.o")
        R = trace(unit, name, variant_source(unit, spec), live=True, obj=obj)
        want, homes, _conf = retail_alloc(unit, name, R, 4, obj)
        names = {}
        for r in R[4]:
            names.update(names_of(r))
        node = {v: i for i, v in names.items()}
        wrong = []
        for nm, val in known.items():
            i = node.get(nm)
            got = (want.get(i), homes.get(i)) if want.get(i) == "S" else want.get(i)
            exp = ("S", val[1]) if isinstance(val, tuple) else val
            if got != exp:
                wrong.append("%s %s (by hand %s)" % (nm, got, exp))
        ttot += len(wrong)
        print("%s %s from %s: %d of %d hand-read targets wrong%s" % (unit, name, spec, len(wrong), len(known),
                                                                    (": " + ", ".join(wrong)) if wrong else ""))
    wtot = 0
    for unit, name, base, compiled, kind, parts, pos in WHATIFCHECK:
        bad, lines = whatif_check(unit, name, base, compiled, kind, parts, pos)
        wtot += bad
        print("what-if %s on %s %s = %s: %d problems%s" % (kind, name, base.split(":")[-1], compiled.split(":")[-1], bad,
                                                          (": " + "; ".join(lines[:6])) if bad else ""))
    print("selfcheck: %d model problems; retail target: %d problems (%d byte-identical functions, %d hand-read); "
          "%d what-if problems (%d checked against compiles)" % (tot, ttot, nt, len(TARGETCHECK), wtot, len(WHATIFCHECK)))
    return 1 if tot or ttot or wtot else 0


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("-u", help="unit, e.g. CRI/cftcnv")
    ap.add_argument("-s", help="function (the name the compiler colours)")
    ap.add_argument("--selfcheck", action="store_true", help="validate the model on matched functions")
    ap.add_argument("--sym", default="", help="object symbol when it differs (C++)")
    ap.add_argument("--src", default="", help="source file, or TABLE:VARIANT (a REPL variant of probes/TABLE.py)")
    ap.add_argument("--cls", type=int, default=4, help="4 = GPR, 3 = FPR")
    ap.add_argument("--validate", action="store_true", help="check the model against the compiler on this function")
    ap.add_argument("--show", action="store_true", help="rounds, spill homes and the node table against retail")
    ap.add_argument("--what", default="", help="comma list of what-if kinds: k1,edge,phantom,cost,copy,swap,dead,weight")
    ap.add_argument("--rounds", default="0", help="rounds the graph-level what-ifs apply to (comma list)")
    ap.add_argument("--pre", default="", help="fixed first changes: k1@ROUND (r14 not available in that round), "
                    "k1@ROUND:r15 (another register); comma list")
    ap.add_argument("--want", default="", help="extra or corrected retail registers: v35=10,v36=8")
    ap.add_argument("--spills", default="", help="retail's round-0 spill set: v40,v41,...")
    ap.add_argument("--homes", default="", help="retail's spill homes: v40=8,v41=12,...")
    ap.add_argument("--low", type=int, default=0, help="lowest saved register retail uses (15 for stmw r15)")
    ap.add_argument("--oldtarget", action="store_true", help="wave 63's sequence-aligned retail colours (no spills/homes)")
    ap.add_argument("--focus", default="", help="nodes the edge/cost/copy what-ifs touch: v46,v48, or "
                    "'wrong' = the nodes retail colours differently (default all)")
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--deadpos", default="", help="extra node numbers for the 'dead' what-if's new X/D (comma list)")
    ap.add_argument("--greedy", type=int, default=0, help="chain the best single change this many times")
    ap.add_argument("--beam", type=int, default=0, help="with --greedy N (default 3): combinations of up to N changes, "
                    "keeping this many best states per step")
    a = ap.parse_args()
    if a.selfcheck:
        sys.exit(selfcheck())
    if not (a.u and a.s):
        ap.error("-u and -s are required")
    src = variant_source(a.u, a.src) if a.src else None
    if a.validate:
        R = trace(a.u, a.s, src, live=True)
        tot = 0
        for c in sorted(R):
            bad, lines = validate(R, c)
            tot += bad
            th = traced_homes(R, c)
            print("class %d: %d rounds, spills %s, homes %s: %d problems" % (
                c, len(R[c]), [len(r.get("slots", {})) for r in R[c]], sorted(set(th.values())) if th else [], bad))
            for l in lines:
                print("   ", l)
        sys.exit(1 if tot else 0)
    Study.old_target = a.oldtarget
    DEAD_POS[:] = [int(x) for x in a.deadpos.split(",") if x]
    st = Study(a.u, a.s, src, a.cls, a.sym or None)
    t = parse_target(st, a)
    if a.show or not a.what:
        print("\n".join(show(st, target=t)))
        print("base:", st.score(st.outcome(st.base), t)[1])
    if a.what:
        pre = {}
        for item in filter(None, a.pre.split(",")):
            kind, k = item.split("@")
            reg = 14
            if ":" in k:
                k, reg = k.split(":")
                reg = int(reg.lstrip("r"))
            if kind == "k1":
                pre.setdefault(int(k), []).append(mod_unavailable(reg))
        rounds = [int(x) for x in a.rounds.split(",")]
        focus = None
        if a.focus == "wrong":
            o = st.outcome(st.base)
            focus = set(i for i, c in t["cols"].items() if o["cols"].get(i) != c)
        elif a.focus:
            focus = set(int(x.lstrip("v")) for x in a.focus.split(","))
        if a.beam:
            beam(derive(st, mods=pre), a.what.split(","), rounds, a.greedy or 3, a.beam, t,
                 "wrong" if a.focus == "wrong" else focus)
        elif a.greedy:
            greedy(derive(st, mods=pre), a.what.split(","), rounds, a.greedy, t, "wrong" if a.focus == "wrong" else focus)
        else:
            for bad, label, txt, _c in search(st, a.what.split(","), rounds, pre, a.top, t, focus):
                print("%4d  %s\n      %s" % (bad, label, txt))


if __name__ == "__main__":
    main()
