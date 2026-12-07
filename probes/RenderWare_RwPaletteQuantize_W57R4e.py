"""Wave 57 (R4): fn_8048E47C (47 rows) with fn_8048E300's locals (W57R4 L1).
cur 47, L1 45, L1r 45, cur_np 55, L1np 48, L1rnp 48, V1 47, V1np 47, Z1111 45, Z0111 45,
Z1111np 41, Z0111np 41 (in the source; consistent with fn_8048E300, whose first test keeps the source
order). All 41 rows are registers. colsim (build/t/e47s2.py anneals node orders on the Z1111np graph,
e47r.py prints each node's free range around a zero-cost order) finds orders giving retail's registers,
with the far corners above the positions above the box corners (e0..e3 > p0..p3 > c00..c03 > c10..c13);
group declaration orders of them as locals (build/t/e47g.py) do not give it. Written against the
source before Z0111np."""
SCORE = ["fn_8048E47C"]
import re as _re
_s = open("src/RenderWare/RwPaletteQuantize.c", "rb").read().decode().replace("\r\n", "\n")
OLD = _re.search(r"void fn_8048E47C\(rwPalQuantNode \*node, s32 \*pos, s32 level, const rwPalQuantBox \*box,\n *rwPalQuantLeaf \*sum\) \{\n.*?\n}\n", _s, _re.S).group(0)
HEAD = OLD[:OLD.index("    if (level > 0) {\n")]
TAIL = OLD[len(HEAD):]
SIG = OLD[:OLD.index("    s32 a0, a1, a2, a3;\n")]
NULL = "    if (!node) {\n        return;\n    }\n"
def T(fmt, order, cond, ind="    ", tail="        return;\n"):
    return "".join(ind + fmt % (k, k, k) + ";\n" for k in order) + ind + "if (" + cond + ") {\n" + tail + ind + "}\n"
OR_LE = "a0 <= 0 || a1 <= 0 || a2 <= 0 || a3 <= 0"
OR_GE = "a0 >= 0 || a1 >= 0 || a2 >= 0 || a3 >= 0"
AND_GE = "a0 >= 0 && a1 >= 0 && a2 >= 0 && a3 >= 0"
ADD = "            fn_8048D9C8(sum, sum, &node->leaf);\n            return;\n"
def body(decl, pre, t1, t2, t3, t4):
    return [(OLD, SIG + "    s32 a0, a1, a2, a3;\n" + decl + "\n" + NULL + pre + t1 + t2 + t3[:-6] + t4 + "    }\n" + TAIL)]
LA = "    p0 = pos[0];\n    size = 1 << level;\n    p1 = pos[1];\n    p2 = pos[2];\n    p3 = pos[3];\n"
D1 = "    s32 p0, size, p1, p2, p3;\n"
t1 = T("a%d = p%d + size - box->col0[%d]", range(4), OR_LE)
t2 = T("a%d = p%d - box->col1[%d]", range(4), OR_GE)
t2r = T("a%d = p%d - box->col1[%d]", (1, 2, 3, 0), OR_GE)
t3 = T("a%d = p%d - box->col0[%d]", range(4), AND_GE, tail="")
t4 = T("a%d = box->col1[%d] - (p%d + size)".replace("[%d] - (p%d", "[%d] - (p%d"), range(4), AND_GE, ind="        ", tail=ADD)
REPL = {"cur": []}
REPL["L1"] = body(D1, LA, t1, t2, t3, t4)
REPL["L1r"] = body(D1, LA, t1, t2r, t3, t4)
# Without wave 43's `#pragma opt_lifetimes off` (retail's differences change registers between tests).
NP = [("#pragma opt_lifetimes off\nvoid fn_8048E47C", "void fn_8048E47C"), ("}\n#pragma opt_lifetimes reset\n", "}\n")]
REPL["cur_np"] = NP
REPL["L1np"] = body(D1, LA, t1, t2, t3, t4) + NP
REPL["L1rnp"] = body(D1, LA, t1, t2r, t3, t4) + NP
# One set of difference variables per test (with opt_lifetimes off a variable is one web, so one
# shared set cannot change registers between the tests as retail's do).
def TV(fmt, order, cond, var, ind="    ", tail="        return;\n"):
    return T(fmt.replace("a%d", var + "%d"), order, cond.replace("a", var), ind, tail)
tv1 = TV("a%d = p%d + size - box->col0[%d]", range(4), OR_LE, "a")
tv2 = TV("a%d = p%d - box->col1[%d]", range(4), OR_GE, "b")
tv3 = TV("a%d = p%d - box->col0[%d]", range(4), AND_GE, "c", tail="")
tv4 = TV("a%d = box->col1[%d] - (p%d + size)", range(4), AND_GE, "d", ind="        ", tail=ADD)
DV = "    s32 b0, b1, b2, b3;\n    s32 c0, c1, c2, c3;\n    s32 d0, d1, d2, d3;\n"
REPL["V1"] = body(DV + D1, LA, tv1, tv2, tv3, tv4)
REPL["V1np"] = body(DV + D1, LA, tv1, tv2, tv3, tv4) + NP
# Each test's first difference computed last, so that its compare folds into `subf.` before the first
# scheduling pass (fn_8048E300's second test; colsim on L1np cannot give the tests' first and second
# differences one register while the first is still live). Z<flags> = which tests (1..4) do so.
R = (1, 2, 3, 0)
def Z(f1, f2, f3, f4, np):
    o = lambda f: R if f else range(4)
    return body(D1, LA, T("a%d = p%d + size - box->col0[%d]", o(f1), OR_LE), T("a%d = p%d - box->col1[%d]", o(f2), OR_GE),
                T("a%d = p%d - box->col0[%d]", o(f3), AND_GE, tail=""),
                T("a%d = box->col1[%d] - (p%d + size)", o(f4), AND_GE, ind="        ", tail=ADD)) + (NP if np else [])
for flags in ("1111", "0111"):
    REPL["Z" + flags] = Z(*[int(c) for c in flags], False)
    REPL["Z" + flags + "np"] = Z(*[int(c) for c in flags], True)
