"""GC/1.2.5n allocator trace (same idea as tools/alloctrace.py, addresses of 1.2.5n's mwcceppc.exe).

    python tools/alloctrace125.py <unit> <function> [variant source | -] [--all] [--ir]

   Written in wave 47 (agent s1) for the Dolphin SDK units built with GC/1.2.5n; its replay
   reproduces the compiler's colouring on OSFatal's ScreenReport and the axfx reverbs' Create.

   simplifygraph(class, K, nused) 0x4CE400, assigncolors(class, stack) 0x4CE2D0 (ret 0x4CE3F4),
   node array *(IGNode***)0x587E3C; node: +0 next, +8 cost, +0xC index, +0xE degree, +0x10 colour,
   +0x12 flags (1 spilled, 2 pushed, 4 coalesced into the node or register in +0x10), +0x14 count,
   +0x16 s16 adj[]. class 0 = GPR (K 29), 1 = FPR (measured in wave 49). tools/colsim.py reads these
   traces too (by the unit's compiler)."""
import sys, os, struct, ctypes
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(root); sys.path.insert(0, os.path.join(root, "tools"))
import alloctrace as A, pprobe
k32 = A.k32
BP_SIMP, BP_ASSIGN, BP_RET, BP_BUILD = 0x4CE400, 0x4CE2D0, 0x4CE3F4, 0x530A04

class T125(A.Tracer):
    def procname(self, proc):
        p = self.u32(proc + 0xA)
        s = self.rd(p + 0xA, 0x200)
        return s.split(bytes(1), 1)[0].decode("latin1") or "?%d" % self.seq
    def dump(self, cls, K, nused):
        arr = self.u32(0x587E3C)
        ptrs = struct.unpack("<%dI" % nused, self.rd(arr, 4 * nused))
        nodes = {}
        for i, p in enumerate(ptrs):
            if not p or i < 32: continue
            h = self.rd(p, 0x16)
            nxt, x4, cost, idx, deg, col, flags, asz = struct.unpack("<IIihhhHh", h)
            adj = list(struct.unpack("<%dh" % asz, self.rd(p + 0x16, 2 * asz))) if asz > 0 else []
            nodes[i] = {"p": p, "cost": cost, "deg": deg, "flags": flags & 0xFF, "adj": adj, "col": col, "idx": idx}
        return {"cls": cls, "K": K, "nused": nused, "nreal": 32, "nodes": nodes}
    def opname(self, op):
        if op not in self.opnames:
            p = self.u32(0x569578 + 22 * op)
            self.opnames[op] = self.rd(p, 16).split(bytes(1), 1)[0].decode("latin1") if 0x400000 < p < 0x600000 else "op%d" % op
        return self.opnames[op]
    def dump_ir(self):
        out = []; blk = self.u32(0x587C74); bi = 0
        while blk and bi < 5000:
            pc = self.u32(blk + 0x14)
            while pc:
                h = self.rd(pc, 0x1C)
                op, argc = struct.unpack_from("<hh", h, 0x18)
                raw = self.rd(pc + 0x1C, 12 * argc) if 0 < argc < 64 else b""
                args = []
                for a in range(len(raw) // 12):
                    kind, x1, v = struct.unpack_from("<BBh", raw, 12 * a)
                    args.append((kind, x1, v, raw[12*a:12*a+12].hex()))
                out.append((bi, self.opname(struct.unpack_from("<h", h, 0x14)[0]), args))
                pc = self.u32(pc)
            blk = self.u32(blk); bi += 1
        return out
    def run(self, cmd, cwd):
        si = A.STARTUPINFO(); si.cb = ctypes.sizeof(si); pi = A.PROCESS_INFORMATION()
        cl = ctypes.create_unicode_buffer(" ".join(A.quote(a) for a in cmd))
        if not k32.CreateProcessW(None, cl, None, None, False, A.DEBUG_ONLY_THIS_PROCESS, None, cwd, ctypes.byref(si), ctypes.byref(pi)):
            raise OSError(ctypes.get_last_error())
        self.hp = pi.hProcess
        threads = {pi.tid: pi.hThread}
        ev = A.DEBUG_EVENT(); orig = {}; ctx = ctypes.create_string_buffer(716); code = None
        while True:
            if not k32.WaitForDebugEvent(ctypes.byref(ev), 120000): break
            cont = A.DBG_CONTINUE
            if ev.code == A.CREATE_PROCESS:
                hf = struct.unpack_from("<Q", bytes(ev.u), 0)[0]
                if hf: k32.CloseHandle(hf)
                for bp in (BP_SIMP, BP_ASSIGN, BP_RET, BP_BUILD):
                    orig[bp] = self.rd(bp, 1); self.wr(bp, b"\xCC")
            elif ev.code == A.CREATE_THREAD:
                threads[ev.tid] = struct.unpack_from("<Q", bytes(ev.u), 0)[0]
            elif ev.code == A.LOAD_DLL:
                hf = struct.unpack_from("<Q", bytes(ev.u), 0)[0]
                if hf: k32.CloseHandle(hf)
            elif ev.code == A.EXCEPTION_DEBUG_EVENT:
                u = bytes(ev.u); exc = struct.unpack_from("<I", u, 0)[0]; addr = struct.unpack_from("<Q", u, 16)[0]
                if exc in (A.WX86_BREAKPOINT, A.BREAKPOINT) and addr in orig:
                    ht = threads.get(ev.tid)
                    struct.pack_into("<I", ctx, 0, 0x10007); k32.Wow64GetThreadContext(ht, ctx)
                    esp = struct.unpack_from("<I", ctx, 196)[0]; ebx = struct.unpack_from("<I", ctx, 164)[0]
                    if addr == BP_BUILD:
                        if getattr(self, "want_ir", False) and self.u32(esp + 8) == 0:
                            self.pre_ir = self.dump_ir()
                    if addr == BP_SIMP:
                        cls, K, nused = self.u32(esp + 4), self.u32(esp + 8), self.u32(esp + 12)
                        self.seq += 1
                        name = self.procname(ebx); self.seen.append(name)
                        self.cur = name if (self.want is None or self.want(name)) else None
                        self.pending = self.dump(cls, K, nused) if self.cur is not None else None
                        if self.pending is not None and getattr(self, "want_ir", False):
                            self.pending["ir"] = self.pre_ir or self.dump_ir()
                    elif addr == BP_ASSIGN:
                        if self.pending is not None:
                            head = self.u32(esp + 8); g = self.pending
                            byp = {n["p"]: i for i, n in g["nodes"].items()}
                            st = []; p = head
                            while p:
                                st.append(byp.get(p, -1)); p = self.u32(p)
                            g["stack"] = st
                            for i, n in g["nodes"].items():
                                n["cost"] = struct.unpack("<i", self.rd(n["p"] + 8, 4))[0]
                    elif addr == BP_RET:
                        if self.pending is not None and "stack" in self.pending:
                            g = self.pending
                            for i, n in g["nodes"].items():
                                n["col"] = struct.unpack("<h", self.rd(n["p"] + 0x10, 2))[0]
                                n["flags2"] = self.rd(n["p"] + 0x12, 1)[0]
                            self.out.setdefault(self.cur, {}).setdefault(g["cls"], []).append(g)
                            self.pending = None
                    if addr == BP_RET:
                        eip = self.u32(esp); esp += 4
                    else:
                        esp -= 4; self.wr(esp, struct.pack("<I", ebx)); eip = addr + 1
                    struct.pack_into("<I", ctx, 184, eip); struct.pack_into("<I", ctx, 196, esp)
                    struct.pack_into("<I", ctx, 0, 0x10007); k32.Wow64SetThreadContext(ht, ctx)
                elif exc in (A.WX86_BREAKPOINT, A.BREAKPOINT):
                    pass
                else:
                    cont = A.DBG_EXCEPTION_NOT_HANDLED
            elif ev.code == A.EXIT_PROCESS:
                code = struct.unpack_from("<I", bytes(ev.u), 0)[0]
                k32.ContinueDebugEvent(ev.pid, ev.tid, cont); break
            k32.ContinueDebugEvent(ev.pid, ev.tid, cont)
        k32.CloseHandle(pi.hProcess); k32.CloseHandle(pi.hThread)
        return code

def trace(unit, sym, src=None, obj=None):
    cmd = pprobe.unit_cmd(unit); k = 2 if "sjiswrap" in cmd[0].lower() else 1
    if not src:
        src = [os.path.join("src", unit + e) for e in (".c", ".cpp") if os.path.exists(os.path.join("src", unit + e))][0]
    obj = obj or os.path.join("build", "alloctrace125_" + os.path.basename(unit) + ".o")
    t = T125(lambda n: n == sym if sym else True)
    t.want_ir = "--ir" in sys.argv
    code = t.run(cmd[k-1:k] + cmd[k:] + ["-i", "src/" + os.path.dirname(unit), "-w", "off", "-c", src, "-o", obj], root)
    return code, t.out, t.seen

def replay(g):
    N, K = g["nodes"], g["K"]
    deg = {i: n["deg"] for i, n in N.items()}
    pushed = set(i for i, n in N.items() if n["flags"] & 6)
    order = []
    def passes():
        while True:
            ch = False; rem = []
            for i in sorted(N):
                if i in pushed: continue
                if deg[i] < K:
                    order.append((i, "deg", deg[i])); pushed.add(i)
                    for j in N[i]["adj"]:
                        if j in deg: deg[j] -= 1
                    ch = True
                else: rem.insert(0, i)
            if not ch: return rem
    rem = passes()
    while rem:
        best = None; bm = None
        for i in rem:
            m = N[i]["cost"] / deg[i] if deg[i] else 3.4e38
            if best is None or m < bm: best, bm = i, m
        order.append((best, "cost", deg[best])); pushed.add(best)
        for j in N[best]["adj"]:
            if j in deg: deg[j] -= 1
        rem = passes()
    return order

if __name__ == "__main__":
    unit, sym = sys.argv[1], sys.argv[2]
    src = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != "-" else None
    code, out, seen = trace(unit, sym, src)
    if sym not in out:
        sys.exit("no trace of %s; seen %s" % (sym, seen[:40]))
    for cls, gs in sorted(out[sym].items()):
        g = gs[-1]; N = g["nodes"]
        rp = replay(g)
        info = {i: (h, d) for i, h, d in rp}
        print("class %d K=%d nodes=%d rounds=%d replay_ok=%s" % (cls, g["K"], len(N), len(gs), [i for i, *_ in rp][::-1] == g["stack"]))
        for n, i in enumerate(g["stack"]):
            h, d = info.get(i, ("?", 0))
            if N[i]["col"] >= 13 or "--all" in sys.argv:
                print("  #%-3d v%-4d %s%-2d cost %-4d degree %-3d pushed by %-4s at %-3d flags %x" % (n, i, "r" if cls == 0 else "f", N[i]["col"], N[i]["cost"], N[i]["deg"], h, d, N[i]["flags"]))

    if "--ir" in sys.argv:
        g = out[sym][0][-1]; N = g["nodes"]
        for bi, op, args in g["ir"]:
            parts = []
            for kind, x1, v, hx in args:
                if kind == 0 and v >= 0:
                    if v >= 32 and v in N:
                        n = N[v]
                        parts.append("v%d%s" % (v, (">%d" % n["col"]) if n["flags"] & 4 else (":r%d" % n["col"])))
                    else: parts.append("r%d" % v)
                elif kind == 1: parts.append("f%d" % v)
                else: parts.append("k%d:%d" % (kind, v))
            print("  B%-3d %-8s %s" % (bi, op, ", ".join(parts)))
