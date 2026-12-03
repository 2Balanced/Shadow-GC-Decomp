#!/usr/bin/env python3
"""autowant: trace one function, align the allocator's IR with our object and retail's (same
instruction count assumed for the register-only case), and print the --want string for colsim
(node=retail register), with conflicts.  Then optionally run colsim's search.

    python tools/autowant.py -u RenderWare/X -s fn_ [--src FILE] [--cls 4] [--colsim] [--greedy N]

C++ functions: -s takes the unmangled name the trace sees, --sym the mangled object symbol.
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
    alloctrace.use_version(alloctrace.compiler_version(cmd[k - 1]) or "2.7")
    src = a.src
    if not src:
        for ext in (".c", ".cpp"):
            src = os.path.join(ROOT, "src", a.u + ext)
            if os.path.exists(src):
                break
    obj = os.path.join(ROOT, "build", "autowant_" + os.path.basename(a.u) + ".o")
    code, out = alloctrace.trace(cmd[k - 1:k] + cmd[k:] + ["-i", "src/" + os.path.dirname(a.u), "-w", "off",
                                                          "-c", src, "-o", obj], ROOT,
                                 want=lambda n: n == a.s, ir=True)
    g = out[a.s][a.cls][-1]
    g["cls"] = a.cls
    N, nreal = g["nodes"], g["nreal"]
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
                    rs.append((v, N[v]["col"]))
                else:
                    rs.append((None, v))
        m = op.lower()
        if m == "mr" and len(rs) == 2 and rs[0][1] == rs[1][1]:
            continue
        ir.append((m, rs))
    om = [t[2].split()[0].rstrip(".+-") if t[2].split() else "" for t in ours]
    im = [x[0].rstrip(".") for x in ir]
    sm = difflib.SequenceMatcher(None, im, om, autojunk=False)
    rb = [fnside.regblind(t[2]) for t in ret]
    ob = [fnside.regblind(t[2]) for t in ours]
    o2r = {}
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ob, rb, autojunk=False).get_opcodes():
        if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
            for d in range(i2 - i1):
                o2r[i1 + d] = j1 + d
    votes = collections.defaultdict(collections.Counter)
    bad = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            continue
        for d in range(i2 - i1):
            m, rs = ir[i1 + d]
            j = j1 + d
            orr = regs_of(ours[j][2], pre)
            rr = regs_of(ret[o2r[j]][2], pre) if j in o2r else []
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
    diff = {n: (N[n]["col"], r) for n, r in want.items() if N[n]["col"] != r}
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
