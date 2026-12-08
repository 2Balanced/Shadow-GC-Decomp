"""Wave 58 (R4): fn_8048E47C (41 rows, registers). colsim on the traced graph (build/t/e47*.py):
retail's colours need the far corners numbered above the positions above col0 above col1
(each group k = 3 lowest), the cell size above the far corners, and the second test's a2/a3
at the bottom. Generated forms: which of positions, size, col0, col1, far corners are declared
locals (and in which declaration order) and which difference sets are separate variables.
Its SIG matches the source before the wave-58 fix (a0 apart, applied from REPL6 x_base);
it no longer applies to the current file."""
SCORE = ["fn_8048E47C"]
import re as _re, itertools as _it
_s = open("src/RenderWare/RwPaletteQuantize.c", "rb").read().decode().replace("\r\n", "\n")
OLD = _re.search(r"void fn_8048E47C\(rwPalQuantNode \*node, s32 \*pos, s32 level, const rwPalQuantBox \*box,\n *rwPalQuantLeaf \*sum\) \{\n.*?\n}\n", _s, _re.S).group(0)
SIG = OLD[:OLD.index("    s32 a0, a1, a2, a3;\n")]
TAIL = OLD[OLD.index("    if (level > 0) {\n"):]
R = (1, 2, 3, 0)
N4 = range(4)
def gen(decl, P=True, S=True, C0=False, C1=False, E=False, A="aaaa", o=(N4, R, R, R), init="ps", eord=None):
    p = (lambda k: "p%d" % k) if P else (lambda k: "pos[%d]" % k)
    s = "size" if S else "(1 << level)"
    c0 = (lambda k: "c0%d" % k) if C0 else (lambda k: "box->col0[%d]" % k)
    c1 = (lambda k: "c1%d" % k) if C1 else (lambda k: "box->col1[%d]" % k)
    e = (lambda k: "e%d" % k) if E else (lambda k: "%s + %s" % (p(k), s))
    ep = (lambda k: "e%d" % k) if E else (lambda k: "(%s + %s)" % (p(k), s))
    out = SIG + "".join("    s32 %s;\n" % d for d in decl) + "\n    if (!node) {\n        return;\n    }\n"
    if init == "ps":   # p0, size, p1, p2, p3 (the current order)
        seq = (["p0"] if P else []) + (["size"] if S else []) + (["p1", "p2", "p3"] if P else [])
    else:
        seq = init
    for v in seq:
        out += "    %s = %s;\n" % (v, "1 << level" if v == "size" else "pos[%s]" % v[1])
    if C0:
        out += "".join("    c0%d = box->col0[%d];\n" % (k, k) for k in N4)
    if E:
        out += "".join("    e%d = %s + %s;\n" % (k, p(k), s) for k in (eord or N4))
    t = lambda name, k: "%s%d" % (name, k)
    out += "".join("    %s = %s - %s;\n" % (t(A[0], k), e(k), c0(k)) for k in o[0])
    out += "    if (%s) {\n        return;\n    }\n" % " || ".join("%s <= 0" % t(A[0], k) for k in N4)
    if C1:
        out += "".join("    c1%d = box->col1[%d];\n" % (k, k) for k in N4)
    out += "".join("    %s = %s - %s;\n" % (t(A[1], k), p(k), c1(k)) for k in o[1])
    out += "    if (%s) {\n        return;\n    }\n" % " || ".join("%s >= 0" % t(A[1], k) for k in N4)
    out += "".join("    %s = %s - %s;\n" % (t(A[2], k), p(k), c0(k)) for k in o[2])
    out += "    if (%s) {\n" % " && ".join("%s >= 0" % t(A[2], k) for k in N4)
    out += "".join("        %s = %s - %s;\n" % (t(A[3], k), c1(k), ep(k)) for k in o[3])
    out += "        if (%s) {\n            fn_8048D9C8(sum, sum, &node->leaf);\n            return;\n        }\n    }\n" % " && ".join("%s >= 0" % t(A[3], k) for k in N4)
    return [(OLD, out + TAIL)]
G = {"P": "p0, p1, p2, p3", "S": "size", "C0": "c00, c01, c02, c03", "C1": "c10, c11, c12, c13",
     "E": "e0, e1, e2, e3", "a": "a0, a1, a2, a3", "b": "b0, b1, b2, b3", "c": "d0, d1, d2, d3", "d": "f0, f1, f2, f3"}
REPL = {"cur": [], "gen_cur": gen(["a0, a1, a2, a3", "p0, size, p1, p2, p3"])}
for groups in ("P C0 C1", "P C0 C1 S", "S P C0 C1", "E P C0 C1", "S E P C0 C1", "E P C0", "P C0", "P C1 C0", "E P C1 C0"):
    gl = groups.split()
    for As in ("aaaa", "abbb", "abaa", "baaa", "abcd"):
        for apos in ("last", "first"):
            letters = sorted(set(As))
            adecl = [G[l] for l in letters]
            decl = [G[x] for x in gl]
            decl = decl + adecl if apos == "last" else adecl + decl
            name = "g_%s_%s_%s" % ("".join(gl), As, apos)
            A = As.replace("c", "d").replace("d", "f") if False else As
            Amap = {"a": "a", "b": "b", "c": "d", "d": "f"}
            REPL[name] = gen(decl, P="P" in gl, S="S" in gl, C0="C0" in gl, C1="C1" in gl, E="E" in gl,
                             A="".join(Amap[x] for x in As), init=(["p0", "p1", "p2", "p3"] if "P" in gl else []) + (["size"] if "S" in gl else []))
# Test orders (o1..o4 each 0123 or 1230) on the best group forms.
REPL2 = {}
for groups in ("P C0 C1", "S P C0 C1", "P C0 C1 S"):
    gl = groups.split()
    for As in ("baaa", "abaa", "abbb", "bbaa"):
        letters = sorted(set(As))
        decl = [G[x] for x in gl] + [G[l] for l in letters]
        for oo in _it.product((0, 1), repeat=4):
            o = tuple(R if f else N4 for f in oo)
            name = "o_%s_%s_%s" % ("".join(gl), As, "".join(map(str, oo)))
            REPL2[name] = gen(decl, P="P" in gl, S="S" in gl, C0="C0" in gl, C1="C1" in gl, A=As, o=o,
                              init=(["p0", "p1", "p2", "p3"] if "P" in gl else []) + (["size"] if "S" in gl else []))
if __import__("os").environ.get("W58R4_SET") == "2":
    REPL = REPL2
# Difference sets per test (set partitions of the four tests) and their declaration orders, after
# p, col0, col1 locals; size and far corners as expressions; every test in axis order.
def _partitions(n):
    def rec(i, cur):
        if i == n:
            yield list(cur)
            return
        for b in range(max(cur, default=-1) + 2):
            cur.append(b)
            yield from rec(i + 1, cur)
            cur.pop()
    return rec(0, [])
LET = "abdf"
REPL3 = {}
for part in _partitions(4):
    k = max(part) + 1
    for perm in _it.permutations(range(k)):
        As = "".join(LET[perm[b]] for b in part)
        decl_letters = [LET[i] for i in range(k)]   # declared in this order: a first
        decl = [G["P"], G["C0"], G["C1"]] + ["%s0, %s1, %s2, %s3" % (l, l, l, l) for l in decl_letters]
        name = "s_" + As
        REPL3[name] = gen(decl, P=True, S=False, C0=True, C1=True, A=As, o=(N4, N4, N4, N4),
                          init=["p0", "p1", "p2", "p3"])
if __import__("os").environ.get("W58R4_SET") == "3":
    REPL = REPL3
# s_baaa (15 rows) with every statement order of the first and second tests.
REPL4 = {}
for o1 in _it.permutations(range(4)):
    for o2 in _it.permutations(range(4)):
        name = "t_%s_%s" % ("".join(map(str, o1)), "".join(map(str, o2)))
        REPL4[name] = gen([G["P"], G["C0"], G["C1"], G["a"], G["b"]], P=True, S=False, C0=True, C1=True,
                          A="baaa", o=(o1, o2, N4, N4), init=["p0", "p1", "p2", "p3"])
if __import__("os").environ.get("W58R4_SET") == "4":
    REPL = REPL4
# Far corners as declared locals too (declared first), every test in axis order.
REPL5 = {}
for gs in ("E P C0 C1", "S E P C0 C1", "E S P C0 C1", "E P C0 C1 S", "P E C0 C1", "E P C1 C0"):
    gl = gs.split()
    for part in _partitions(4):
        k = max(part) + 1
        if k > 3:
            continue
        for perm in _it.permutations(range(k)):
            As = "".join(LET[perm[b]] for b in part)
            for where in ("after", "before"):
                adecl = ["%s0, %s1, %s2, %s3" % (l, l, l, l) for l in LET[:k]]
                decl = [G[x] for x in gl] + adecl if where == "after" else adecl + [G[x] for x in gl]
                name = "e_%s_%s_%s" % ("".join(gl), As, where)
                REPL5[name] = gen(decl, P="P" in gl, S="S" in gl, C0="C0" in gl, C1="C1" in gl, E=True, A=As,
                                  o=(N4, N4, N4, N4), init=["p0", "p1", "p2", "p3"] + (["size"] if "S" in gl else []))
if __import__("os").environ.get("W58R4_SET") == "5":
    REPL = REPL5
# Wave 58 R4: the E-declared bada form (test 1 'b', test 3 'd', tests 2/4 'a'; tests 3/4 in order
# 1230) with a0 declared on its own just above col1 (colsim: every register as retail).
REPL6 = {}
_E = [G["E"], G["P"]]
for name, decl in (("x_a0_C0C1", _E + [G["C0"], "a0", G["C1"], "a1, a2, a3", G["b"], "d0, d1, d2, d3"]),
                   ("x_a0_PC0", _E + ["a0", G["C0"], G["C1"], "a1, a2, a3", G["b"], "d0, d1, d2, d3"]),
                   ("x_a0_inC0", _E + ["c00, c01, c02, c03, a0", G["C1"], "a1, a2, a3", G["b"], "d0, d1, d2, d3"]),
                   ("x_a0_inP", [G["E"], "a0, p0, p1, p2, p3", G["C0"], G["C1"], "a1, a2, a3", G["b"], "d0, d1, d2, d3"]),
                   ("x_base", _E + [G["C0"], G["C1"], G["a"], G["b"], "d0, d1, d2, d3"])):
    REPL6[name] = gen(decl, P=True, S=False, C0=True, C1=True, E=True, A="bada", o=(N4, N4, R, R),
                      init=["p0", "p1", "p2", "p3"])
if __import__("os").environ.get("W58R4_SET") == "6":
    REPL = REPL6
