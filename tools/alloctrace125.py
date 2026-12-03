"""GC/1.2.5n allocator trace (same idea as tools/alloctrace.py, addresses of 1.2.5n's mwcceppc.exe).

    python tools/alloctrace125.py <unit> <function> [variant source | -] [--all] [--ir]

   Written in wave 47 (agent s1) for the Dolphin SDK units built with GC/1.2.5n; its replay
   reproduces the compiler's colouring on OSFatal's ScreenReport and the axfx reverbs' Create.

   simplifygraph(class, K, nused) 0x4CE400, assigncolors(class, stack) 0x4CE2D0 (ret 0x4CE3F4),
   node array *(IGNode***)0x587E3C; node: +0 next, +8 cost, +0xC index, +0xE degree, +0x10 colour,
   +0x12 flags (1 spilled, 2 pushed, 4 coalesced into the node or register in +0x10), +0x14 count,
   +0x16 s16 adj[]. class 0 = GPR (K 29), 1 = FPR (measured in wave 49). tools/colsim.py reads these
   traces too (by the unit's compiler).

   The IR (--ir; wave 52, agent T1; docs/research-notes.md 'GC 1.2.5n IR (wave 52)') is read at
   buildinterferencegraph's entry for the general class (0x530A04, arg 2 == 0), i.e. before
   coalescing, as alloctrace.py does for 2.7:
     block list  *(PCodeBlock **)0x587C74, block +0 next, +0x14 first instruction, +0x1C the
                 compiler's block number (with gaps; the dump numbers blocks 0, 1, 2... in list order)
     instruction +0 next, +4 prev, +8 block, +0x14 s16 opcode, +0x16 u16 flags, +0x1A s16 argc,
                 +0x1C args[argc], 12 bytes each
     argument    +0 u8 kind, +1 u8 flags/sub-kind, +2 payload:
                 kind 0 GPR, 1 FPR, 2 SPR, 3 CR field: +1 flags (1 use, 2 def, 4 set by liveness
                   later), +2 s16 register (virtual >= 32, the interference graph's node index)
                 kind 4 immediate: +2 s32 value
                 kind 5 memory/symbol: +1 relocation (1 plain, 2 small-data, 4 call target, 6 lo,
                   8 ha), +2 s32 offset, +6 Object * (its name read like a procedure's)
                 kind 6 label: +2 PCodeLabel * (label +4 its block, +0xA the block's number)
                 kind 9 and 10: placeholders without a register (10 follows MR/ADDI's operands)
     opcode table 0x5654B0, 16-byte entries {char *name; char *format; ...}, 468 opcodes 'B'..'PEXIT'
                 (the table at 0x569578 that wave 49 used is the inline ASSEMBLER's, 22-byte entries
                 'abs'..'ps_madds1.' from 0x568028: wrong names, hence the garbage dump).
   dump_ir returns 2.7's tuple form, (block, opname, [(kind, class, flags, value)]): registers as
   kind 0 with 2.7's class numbers (4 GPR, 3 FPR, 1 CR field, 0 SPR), immediates kind 1, memory kind
   2 ('name+offset'), labels kind 3 ('B<n>'), so tools/autowant.py reads both compilers alike.
   trace(..., ir=True) asks for it from Python."""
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
    OPS, BLOCKS = 0x5654B0, 0x587C74
    CLS27 = {0: 4, 1: 3, 2: 0, 3: 1}     # 1.2.5n register kind -> 2.7 register class

    def opname(self, op):
        if op not in self.opnames:
            p = self.u32(self.OPS + 16 * op) if 0 <= op < 468 else 0
            self.opnames[op] = self.rd(p, 16).split(bytes(1), 1)[0].decode("latin1") if 0x400000 < p < 0x600000 else "op%d" % op
        return self.opnames[op]

    def objname(self, o):
        if not o:
            return "?"
        if o not in self.objnames:
            self.objnames[o] = self.procname(o)
        return self.objnames[o]

    def dump_ir(self):
        """[(block, opname, [(kind, class, flags, value)])] in alloctrace.py's (2.7's) form."""
        self.objnames = getattr(self, "objnames", {})
        blocks = []
        blk = self.u32(self.BLOCKS)
        while blk and len(blocks) < 5000:
            blocks.append(blk)
            blk = self.u32(blk)
        bix = {b: i for i, b in enumerate(blocks)}
        out = []
        for bi, blk in enumerate(blocks):
            pc = self.u32(blk + 0x14)
            n = 0
            while pc and n < 100000:
                h = self.rd(pc, 0x1C)
                op, iflags, _x, argc = struct.unpack_from("<hHhh", h, 0x14)
                raw = self.rd(pc + 0x1C, 12 * argc) if 0 < argc < 64 else b""
                args = []
                for a in range(len(raw) // 12):
                    kind, fl = raw[12 * a], raw[12 * a + 1]
                    if kind in self.CLS27:
                        args.append((0, self.CLS27[kind], fl, struct.unpack_from("<h", raw, 12 * a + 2)[0]))
                    elif kind == 4:
                        args.append((1, 0, fl, struct.unpack_from("<i", raw, 12 * a + 2)[0]))
                    elif kind == 5:
                        off, obj = struct.unpack_from("<iI", raw, 12 * a + 2)
                        args.append((2, fl, 0, "%s%+d" % (self.objname(obj), off) if off else self.objname(obj)))
                    elif kind == 6:
                        lab = struct.unpack_from("<I", raw, 12 * a + 2)[0]
                        args.append((3, 0, 0, "B%s" % bix.get(self.u32(lab + 4), "?")))
                    else:
                        args.append((10 + kind, fl, 0, struct.unpack_from("<h", raw, 12 * a + 2)[0]))
                out.append((bi, self.opname(op), args))
                pc = self.u32(pc)
                n += 1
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

def trace(unit, sym, src=None, obj=None, ir=None):
    cmd = pprobe.unit_cmd(unit); k = 2 if "sjiswrap" in cmd[0].lower() else 1
    if not src:
        src = [os.path.join("src", unit + e) for e in (".c", ".cpp") if os.path.exists(os.path.join("src", unit + e))][0]
    obj = obj or os.path.join("build", "alloctrace125_" + os.path.basename(unit) + ".o")
    t = T125(lambda n: n == sym if sym else True)
    t.want_ir = ("--ir" in sys.argv) if ir is None else ir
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

def colour(N, v, depth=0):
    """The register node v ended in: a coalesced node's +0x10 names the node or register it was
    merged into, so follow it."""
    n = N.get(v)
    if n is None:
        return v
    if n["flags"] & 4 and depth < 16 and n["col"] != v:
        return colour(N, n["col"], depth + 1) if n["col"] >= 32 else n["col"]
    return n["col"]


def format_ir(g):
    """The general-class graph's IR as text: v59:r17 = node 59 coloured r17, v39>10 = node 39
    coalesced (into r10), '=' marks a definition; f/cr/spr registers are physical or virtual
    numbers of their own class."""
    N = g["nodes"]
    lines = []
    for bi, op, args in g.get("ir") or []:
        parts = []
        for kind, c, fl, v in args:
            if kind == 0:
                if c == 4 and v >= 32 and v in N:
                    t = ("v%d>%d" if N[v]["flags"] & 4 else "v%d:r%d") % (v, colour(N, v))
                else:
                    t = "%s%d" % ({4: "r", 3: "f", 1: "cr", 0: "spr"}[c], v)
                parts.append(t + ("=" if fl & 2 else ""))
            elif kind == 1:
                parts.append("%d" % v)
            elif kind in (2, 3):
                parts.append("%s" % v)
        lines.append("  B%-3d %-8s %s" % (bi, op, ", ".join(parts)))
    return "\n".join(lines)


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
        print(format_ir(out[sym][0][-1]))
