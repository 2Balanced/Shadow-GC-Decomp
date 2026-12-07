"""Wave 57 (R4): fn_8048E300 (7 rows). Two causes, traced:
- the second test's first difference: retail folds its compare into `subf.` BEFORE the first
  scheduling pass, which GC/2.7 does when the compare follows the difference's statement (a0
  computed last: W53R4 T1); then the pass-0 order is retail's and a0 no longer lives across the
  fourth col1 load (schedtrace block 7);
- with that order the position words are CSE temps numbered pos3 < pos2 < pos1 < pos0 < size,
  and retail needs pos3 < pos2 < pos1 < size < pos0 (colsim, build/t/pq5.py, pq6.py: pos0 anywhere
  in 50.5..57.5, i.e. with the back end's first temporaries of the first test).
Result: L1 = 0 rows and is in the source (the four position words and the size as locals declared
p0, size, p1, p2, p3, numbered p3 < p2 < p1 < size < p0; build/t/pq7.py: any placement in that order
below the first test's back-end temporaries colours as retail). This table was written against the
source before L1 and no longer applies to it."""
SCORE = ["fn_8048E300"]
import re as _re
_s = open("src/RenderWare/RwPaletteQuantize.c", "rb").read().decode().replace("\r\n", "\n")
OLD = _re.search(r"void fn_8048E300\(rwPalQuantNode \*node, s32 \*pos, s32 level, const rwPalQuantBox \*box,\n *u8 index\) \{\n.*?\n}\n", _s, _re.S).group(0)
T1 = "".join("    a%d = (1 << level) + pos[%d] - box->col0[%d];\n" % (k, k, k) for k in range(4))
T2 = "".join("    a%d = pos[%d] - box->col1[%d];\n" % (k, k, k) for k in range(4))
assert T1 in OLD and T2 in OLD
def first(order, fmt="    a%d = pos[%d] + (1 << level) - box->col0[%d];\n"):
    return "".join(fmt % (k, k, k) for k in order)
def second(order, fmt="    a%d = pos[%d] - box->col1[%d];\n"):
    return "".join(fmt % (k, k, k) for k in order)
def v(t1, t2, *pairs, pre="", post=""):
    fn = OLD.replace(T1, t1).replace(T2, t2)
    for a, b in pairs:
        assert a in fn, a
        fn = fn.replace(a, b, 1)
    return [(OLD, pre + fn + post)]
D = "    s32 a0, a1, a2, a3;\n"
REPL = {"cur": []}
F, S = first((0, 1, 2, 3)), second((1, 2, 3, 0))
REPL["T1"] = v(F, S)
# pos[0] read through an alias in one of the tests (the optimizer does not unite the alias with pos;
# the code generator's value numbering may still share the load).
REPL["al_s"] = v(F, S.replace("pos[0] - box->col1[0]", "q[0] - box->col1[0]"), (D, D + "    const s32 *q;\n"), ("    if (!node) {\n", "    q = pos;\n    if (!node) {\n"))
REPL["al_f"] = v(F.replace("pos[0] + (1 << level)", "q[0] + (1 << level)"), S, (D, D + "    const s32 *q;\n"), ("    if (!node) {\n", "    q = pos;\n    if (!node) {\n"))
REPL["al_s2"] = v(F, S.replace("pos[0] - box->col1[0]", "*q - box->col1[0]"), (D, D + "    const s32 *q = pos;\n"))
# pos[0] through an inline getter, with the second test ending in a0 (W53R4 U/V had a0 first).
GET1 = "static inline s32 PalQuantPosWordW57(const s32 *p) {\n    return p[0];\n}\n\n"
GET2 = "static inline s32 PalQuantPosWordW57(const s32 *p) {\n    s32 w;\n\n    w = p[0];\n    return w;\n}\n\n"
for nm, g in (("g1", GET1), ("g2", GET2)):
    REPL[nm + "_both"] = v(F.replace("pos[0] + (1 << level)", "PalQuantPosWordW57(pos) + (1 << level)"),
                          S.replace("pos[0] - box->col1[0]", "PalQuantPosWordW57(pos) - box->col1[0]"), pre=g)
    REPL[nm + "_first"] = v(F.replace("pos[0] + (1 << level)", "PalQuantPosWordW57(pos) + (1 << level)"), S, pre=g)
# Numbering experiments (build/t/pqnum.py prints the position words' and the size's nodes).
REPL["n1"] = v(F, "    a0 = pos[0];\n" + second((1, 2, 3)) + "    a0 -= box->col1[0];\n")
REPL["n2"] = v(first((1, 2, 3, 0)), S)
REPL["n4"] = v(F, S.replace("    a0 = pos[0] - box->col1[0];\n", "    a0 = -box->col1[0] + pos[0];\n"))
REPL["n5"] = v(F.replace("    a0 = pos[0] + (1 << level) - box->col0[0];\n", "    a0 = pos[0] - box->col0[0] + (1 << level);\n"), S)
REPL["n7"] = v(T1, S)
# Numbering experiments only (code changes): where an extra use of the size / pos[0] moves them.
N1S = "    a0 = pos[0];\n" + second((1, 2, 3)) + "    a0 -= box->col1[0];\n"
REPL["x1"] = v(F, N1S, ("        node->leaf.index = index;\n", "        node->leaf.index = index + (1 << level);\n"))
REPL["x2"] = v(F.replace("    a0 = pos[0] + (1 << level) - box->col0[0];\n", "    a0 = pos[0] + (1 << level) - box->col0[0] + pos[0];\n"), N1S)
REPL["x3"] = v(F, N1S.replace("    a0 = pos[0];\n", "    a0 = pos[0] + (1 << level);\n"))
REPL["x4"] = v(F, N1S.replace("    a0 = pos[0];\n", "    a0 = (1 << level) + pos[0];\n"))
REPL["x5"] = v(F.replace("    a1 = pos[1] + (1 << level) - box->col0[1];\n", "    a1 = pos[1] + (1 << level) - box->col0[1] + pos[0];\n"), N1S)
# The position words and the size as locals (colsim, build/t/pq7.py: any placement in retail's order
# p3 < p2 < p1 < size < p0 below the first test's back-end temporaries gives retail's registers).
LF = "".join("    a%d = p%d + size - box->col0[%d];\n" % (k, k, k) for k in range(4))
LS = "".join("    a%d = p%d - box->col1[%d];\n" % (k, k, k) for k in (1, 2, 3, 0))
LA = "    p0 = pos[0];\n    size = 1 << level;\n    p1 = pos[1];\n    p2 = pos[2];\n    p3 = pos[3];\n"
for nm, decl in (("L1", "    s32 p0, size, p1, p2, p3;\n"), ("L2", "    s32 p3, p2, p1, size, p0;\n")):
    REPL[nm] = v(LA + LF, LS, (D, D + decl))
REPL["L3"] = v("    size = 1 << level;\n" + first((0, 1, 2, 3), "    a%d = pos[%d] + size - box->col0[%d];\n"), S, (D, D + "    s32 size;\n"))
# L1 with the second test in source order (a0 first).
REPL["L1n"] = v(LA + LF, "".join("    a%d = p%d - box->col1[%d];\n" % (k, k, k) for k in range(4)), (D, D + "    s32 p0, size, p1, p2, p3;\n"))
