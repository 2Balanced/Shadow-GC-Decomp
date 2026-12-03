#!/usr/bin/env python3
"""autowant: trace one function, align the allocator's IR with our object and retail's (same
instruction count assumed for the register-only case), and print the --want string for colsim
(node=retail register), with conflicts.  Then optionally run colsim's search.

    python tools/autowant.py -u RenderWare/X -s fn_ [--src FILE] [--cls 4] [--colsim] [--greedy N]

C++ functions: -s takes the unmangled name the trace sees, --sym the mangled object symbol.

GC/1.2.5n units (the Dolphin SDK) are traced with tools/alloctrace125.py (wave 52): its IR is
read before coalescing and returned in alloctrace.py's form, and a coalesced node's colour is
followed to the node or register it was merged into.  -s is the name the compiler sees after the
unit's #defines (fn_80387898 for reverb_std's ReverbSTDCreate), which is also the object symbol.
GC/2.7 and GC/1.3.2 units go through alloctrace.py exactly as before.
"""
import argparse, difflib, os, re, sys, collections
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import alloctrace, pprobe, fnside, colsim  # noqa

REG = re.compile(r"\b([rf])(\d+)\b")


def regs_of(text, pre):
    ops = text.split(None, 1)
    if len(ops) < 2:
        return []
    return [int(m.group(2)) for m in REG.finditer(ops[1]) if m.group(1) == pre]


# GC/1.2.5n only: the IR's opcode names against the object's simplified mnemonics (1.2.5n also
# writes MR as 'addi rD,rS,0'), so both sides are reduced to one family before aligning them.
ALIAS125 = {"mr": "addi", "li": "addi", "subi": "addi", "la": "addi", "lis": "addis",
            "clrlwi": "rlwinm", "slwi": "rlwinm", "srwi": "rlwinm", "clrrwi": "rlwinm",
            "rotlwi": "rlwinm", "rotrwi": "rlwinm", "extlwi": "rlwinm", "extrwi": "rlwinm",
            "clrlslwi": "rlwinm", "inslwi": "rlwimi", "insrwi": "rlwimi", "rotlw": "rlwnm",
            "cmpw": "cmp", "cmpwi": "cmpi", "cmplw": "cmpl", "cmplwi": "cmpli",
            "sub": "subf", "subc": "subfc", "subic": "addic", "not": "nor", "nop": "ori",
            "mtlr": "mtspr", "mflr": "mfspr"}
for _b in ("bt", "bf", "bc", "blt", "bge", "bgt", "ble", "beq", "bne", "bso", "bns", "bnl", "bng",
           "bdnz", "bdz", "bdnzt", "bdnzf", "bdzt", "bdzf"):
    ALIAS125[_b] = "bc"
for _b in ("btlr", "bflr", "bltlr", "bgelr", "bgtlr", "blelr", "beqlr", "bnelr", "bclr"):
    ALIAS125[_b] = "bclr"


def canon125(m):
    m = m.lower().rstrip(".+-")
    return ALIAS125.get(m, m)


def regs125(text, pre):
    """regs_of, with 'sub rD,rA,rB' (= subf rD,rB,rA) put back in the IR's operand order."""
    rs = regs_of(text, pre)
    if text.split()[0].rstrip(".") in ("sub", "subc") and len(rs) == 3:
        rs = [rs[0], rs[2], rs[1]]
    return rs


def pair125(ir, im, om, ours, pre):
    """GC/1.2.5n: the IR is read before scheduling and 1.2.5n's post-allocation scheduler moves
    much more than 2.7's (the unrolled clear loops of OSFatal), so a plain sequence alignment pairs
    the wrong copies.  Pair on (family, every register's colour) instead, which is exact because the
    IR's colours are our object's registers: first a sequence alignment of those signatures, then
    the instructions it left over, signature by signature in order."""
    isig = ["%s %s" % (im[i], ",".join(str(c) for _n, c in ir[i][1])) for i in range(len(ir))]
    osig = ["%s %s" % (om[j], ",".join(str(r) for r in regs125(t[2], pre))) if t[2].split() else ""
            for j, t in enumerate(ours)]
    pairs = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, isig, osig, autojunk=False).get_opcodes():
        if tag == "equal":
            pairs += [(i1 + d, j1 + d) for d in range(i2 - i1)]
    usedi = set(i for i, _ in pairs)
    usedj = set(j for _, j in pairs)
    free = collections.defaultdict(list)
    for j, sg in enumerate(osig):
        if j not in usedj:
            free[sg].append(j)
    for i, sg in enumerate(isig):
        if i not in usedi and free.get(sg):
            pairs.append((i, free[sg].pop(0)))
    return sorted(pairs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-u", required=True)
    ap.add_argument("-s", required=True)
    ap.add_argument("--sym", default="", help="object symbol when it differs from -s (the mangled C++ name)")
    ap.add_argument("--src", default="")
    ap.add_argument("--cls", type=int, default=4)
    ap.add_argument("--colsim", action="store_true")
    ap.add_argument("--greedy", type=int, default=0)
    ap.add_argument("-v", action="store_true")
    a = ap.parse_args()
    pre = "r" if a.cls == 4 else "f"
    cmd = pprobe.unit_cmd(a.u)
    k = 2 if "sjiswrap" in cmd[0].lower() else 1
    ver = alloctrace.compiler_version(cmd[k - 1])
    if ver != "1.2.5n":
        alloctrace.use_version(ver or "2.7")
    src = a.src
    if not src:
        for ext in (".c", ".cpp"):
            src = os.path.join(ROOT, "src", a.u + ext)
            if os.path.exists(src):
                break
    obj = os.path.join(ROOT, "build", "autowant_" + os.path.basename(a.u) + ".o")
    if ver == "1.2.5n":
        import alloctrace125
        code, out, seen = alloctrace125.trace(a.u, a.s, src, obj=obj, ir=True)
        if a.s not in out:
            sys.exit("no trace of %s (compiler exit %s); names the compiler coloured: %s"
                     % (a.s, code, ", ".join(seen[:20])))
        g = out[a.s][{4: 0, 3: 1}.get(a.cls, a.cls)][-1]
        g["cls"] = a.cls
        N, nreal = g["nodes"], g["nreal"]

        def colour(v):
            return alloctrace125.colour(N, v)

        def node_of(v):
            # a coalesced node votes for the node it was merged into (colsim colours only those);
            # one merged into a physical register has nothing to want
            seen = 0
            while v in N and N[v]["flags"] & 4 and N[v]["col"] != v and seen < 16:
                v = N[v]["col"]
                seen += 1
            return v if v >= nreal and v in N else None
    else:
        code, out = alloctrace.trace(cmd[k - 1:k] + cmd[k:] + ["-i", "src/" + os.path.dirname(a.u), "-w", "off",
                                                              "-c", src, "-o", obj], ROOT,
                                     want=lambda n: n == a.s, ir=True)
        g = out[a.s][a.cls][-1]
        g["cls"] = a.cls
        N, nreal = g["nodes"], g["nreal"]

        def colour(v):
            return N[v]["col"]

        def node_of(v):
            return v
    sym = a.sym or a.s
    ours = fnside.instructions(obj, sym)
    ret = fnside.instructions(os.path.join(ROOT, "build", "GUPE8P", "obj", a.u + ".o"), sym)
    if len(ours) != len(ret):
        print("WARNING: counts differ ours %d retail %d" % (len(ours), len(ret)))
    # IR rows with their class registers resolved to (node or phys, colour)
    ir = []
    for bi, op, args in g["ir"]:
        rs = []
        for kind, c, fl, v in args:
            if kind == 0 and c == a.cls:
                if v >= nreal and v in N:
                    rs.append((node_of(v), colour(v)))
                else:
                    rs.append((None, v))
        m = op.lower()
        if m == "mr" and len(rs) == 2 and rs[0][1] == rs[1][1]:
            continue
        ir.append((m, rs))
    om = [t[2].split()[0].rstrip(".+-") if t[2].split() else "" for t in ours]
    im = [x[0].rstrip(".") for x in ir]
    rof = regs_of
    if ver == "1.2.5n":
        om = [canon125(m) for m in om]
        im = [canon125(m) for m in im]
        rof = regs125
    sm = difflib.SequenceMatcher(None, im, om, autojunk=False)
    rb = [fnside.regblind(t[2]) for t in ret]
    ob = [fnside.regblind(t[2]) for t in ours]
    o2r = {}
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ob, rb, autojunk=False).get_opcodes():
        if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
            for d in range(i2 - i1):
                o2r[i1 + d] = j1 + d
    if ver == "1.2.5n":
        pairs = pair125(ir, im, om, ours, pre)
    else:
        pairs = [(i1 + d, j1 + d) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag == "equal"
                 for d in range(i2 - i1)]
    votes = collections.defaultdict(collections.Counter)
    bad = 0
    for i, j in pairs:
        if True:
            m, rs = ir[i]
            orr = rof(ours[j][2], pre)
            rr = rof(ret[o2r[j]][2], pre) if j in o2r else []
            if len(orr) != len(rs) or len(rr) != len(orr):
                continue
            for (node, col), o, r in zip(rs, orr, rr):
                if node is None:
                    continue
                if col != o:
                    bad += 1
                    continue
                votes[node][r] += 1
    want = {}
    conf = []
    for node, c in sorted(votes.items()):
        r, n = c.most_common(1)[0]
        want[node] = r
        if len(c) > 1:
            conf.append((node, dict(c)))
    diff = {n: (colour(n), r) for n, r in want.items() if colour(n) != r}
    print("aligned nodes %d, colour mismatches %d, conflicts %s" % (len(want), bad, conf[:10]))
    print("differ (node: ours->retail):", " ".join("v%d:%d->%d" % (n, o, r) for n, (o, r) in sorted(diff.items())))
    ws = ",".join("v%d=%d" % (n, r) for n, r in sorted(want.items()) if not any(n == cn for cn, _ in conf))
    open(os.path.join(ROOT, "build", "autowant_%s.txt" % a.s), "w").write(ws)
    if a.colsim:
        sys.argv = ["colsim", "-u", a.u, "-s", a.s, "--want", ws, "--only", "--cls", str(a.cls)]
        if a.src:
            sys.argv += ["--src", a.src]
        if a.greedy:
            sys.argv += ["--greedy", str(a.greedy)]
        colsim.main()


if __name__ == "__main__":
    main()
