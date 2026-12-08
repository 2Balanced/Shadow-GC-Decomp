# Wave 59 (C6): fn_8040A0E0 on W59c6c's o1 order; builders from W59c6d. The first add's operand
# order (s1 += src gives add s1,s1,src; retail src first) and the row steps' add propagation.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cft_W59c6d.py")).read())
SCORE = ["fn_8040A0E0"]
REPL = {}
REPL["o1"] = _o1
REPL["pi"] = var(row=rowpi, step=None)
REPL["first_rev2"] = var(first="s1 = s1 + (Sint32)src;\n")
REPL["dA"] = var(step=DEAD) + [DECL_D, FNDA, FNDA_END]
REPL["dB"] = var(step=DEADP) + [DECL_D]
REPL = {}
for ni, ini in [("i0", INIT), ("ih", INITH), ("ih2", INITH2), ("ih3", INITH3)]:
    for np_, prs in [("", []), ("_li", ["opt_loop_invariants"]), ("_pr", ["opt_propagation"]), ("_lipr", ["opt_loop_invariants", "opt_propagation"])]:
        REPL["H" + ni + np_] = wrapP(var(row=rowpi, step=None, adv=REV, first="s1 = (Sint32)src + s1;\n", end=ENDR, init=ini), prs)
for n in range(0, 3):
    for combo in itertools.combinations(PR, n):
        nm = "R_" + "_".join(p[4:8] for p in combo)
        REPL[nm] = wrapP(var(row=rowpi, step=None, adv=REV, first="s1 = (Sint32)src + s1;\n", end=ENDR), list(combo))
# o1 numbers the unit @107/@170 (the named row-end term: one temporary fewer); one loop as a `for`
# with the same code costs the number back (wave 57 measure).
FOR_OUT = [("    y = 0;\n    while (y < bh) {\n        x = 0;\n", "    for (y = 0; y < bh; y++) {\n        x = 0;\n"),
           ("        out += skip * 16;\n        y++;\n    }\n}\n", "        out += skip * 16;\n    }\n}\n")]
FOR_IN = [("        x = 0;\n        while (x < bw) {\n            s1 = pitch - 4;\n", "        for (x = 0; x < bw; x++) {\n            s1 = pitch - 4;\n"),
          ("            out += 16;\n            x++;\n        }\n", "            out += 16;\n        }\n")]
REPL = {"o1": _o1, "o1_forout": _o1 + FOR_OUT, "o1_forin": _o1 + FOR_IN}
# colsim (autowant on o1): the out[k] load numbered after the OR (v80 -> 81.3): `out[k] &= ...`,
# and the AND written OR first.
import re as _re
def _body(pairs):
    s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), encoding="utf-8").read()
    for o, n in pairs:
        s = s.replace(o, n, 1)
    a0 = s.index("void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n")
    return s[a0:s.index("\n}\n", a0)]
def amp(pairs, form):
    b = _body(pairs)
    nb = _re.sub(r"out\[(\d+)\] = out\[\1\] & \((\w+) \| 0xFF00FF\);", form, b)
    assert nb != b
    return pairs + [(b, nb)]
B0 = _o1 + FOR_OUT
REPL = {"o1f": B0}
REPL["amp"] = amp(B0, r"out[\1] &= \2 | 0xFF00FF;")
REPL["orfirst"] = amp(B0, r"out[\1] = (\2 | 0xFF00FF) & out[\1];")
# orfirst (OR numbered before the load) gives retail's row-1 copy and first registers but puts the
# AND's operands OR first; forms that number the OR first and keep `load & or`.
def amp2(pairs, form, extra=()):
    r = amp(pairs, form)
    for o, n in extra:
        b = _body(r)
        assert o in b, o
        r = r + [(b, b.replace(o, n, 1))]
    return r
OUT8 = [("            out += 16;\n", "            out += 8;\n")]
REPL = {"o1f": B0}
REPL["P1"] = amp2(B0, r"*out++ &= \2 | 0xFF00FF;", OUT8)
REPL["P2"] = amp2(B0, r"*out = *out & (\2 | 0xFF00FF);\n            out++;", OUT8)
REPL["P3"] = amp2(B0, r"*out++ = *out & (\2 | 0xFF00FF);", OUT8)
REPL["G3a"] = amp2(B0, r"c = \2 | 0xFF00FF;\n            out[\1] = out[\1] & c;", [("    Uint32 a, b;\n", "    Uint32 a, b;\n    Uint32 c;\n")])
REPL["G2"] = amp2(B0, r"\2 |= 0xFF00FF;\n            out[\1] = out[\1] & \2;")
# A heavier right operand is evaluated (numbered) first with the operands kept in order.
REPL = {"o1f": B0}
REPL["Q1"] = amp(B0, r"out[\1] = out[\1] & (\2 | 0xFF0000 | 0xFF);")
REPL["Q4"] = amp(B0, r"out[\1] = out[\1] & (0xFF00FF | \2);")
REPL["Q5"] = amp(B0, r"out[\1] = out[\1] & (\2 | 0xFF | 0xFF0000);")
REPL["Q6"] = amp(B0, r"out[\1] = out[\1] & (\2 | (Uint32)0xFF00FF);")
# Results (rows differing from retail's 139): o1/o1f 87 (o1f = o1 + outer `for`: same code, @108/@171,
# kept in the source); pi 107; first_rev2 87; dA 106; dB 87; every Hi*/R_* (prev-first adds) 146 and
# up; amp 87 (same code as o1f); orfirst 135 (139 instructions: row 1's a copy appears, AND operands
# swapped); P1/P3 96; P2 87; G3a 125 (copy appears, c coloured with a); G2 136; Q1/Q4/Q5/Q6 87.
