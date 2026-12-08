# Wave 58 (C6): fn_8040A0E0 written naturally: per row the four bytes then `src += pitch - 4`
# (or `src += pitch` after src[0..3]), as fn_8040A30C walks its words; reads through *src++.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
B0 = F.index("            step = pitch - 4;\n")
B1 = F.index("            out += 16;\n")
BODY = F[B0:B1]
I = "            "
def rows(rowf, nxt, last):
    s = ""
    for k in range(4):
        s += rowf(k)
        s += nxt(k) if k < 3 else last
    return s
def idx(k):
    return (I + "a = (tbl[src[0]] << 24) | (tbl[src[1]] << 8);\n" + I + "b = (tbl[src[2]] << 24) | (tbl[src[3]] << 8);\n" +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) + I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))
def inc(k):
    return (I + "a = tbl[*src++] << 24;\n" + I + "a |= tbl[*src++] << 8;\n" + I + "b = tbl[*src++] << 24;\n" + I + "b |= tbl[*src++] << 8;\n" +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) + I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))
def inc2(k):
    return (I + "a = tbl[src[0]] << 24;\n" + I + "a |= tbl[src[1]] << 8;\n" + I + "b = tbl[src[2]] << 24;\n" + I + "b |= tbl[src[3]] << 8;\n" + I + "src += 4;\n" +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) + I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))
REPL = {"base": []}
P4 = lambda k: I + "src += pitch - 4;\n"
REPL["N1"] = [(BODY, rows(lambda k: idx(k) + I + "src += 4;\n", P4, P4(3) + I + "src = src - pitch * 4 + 4;\n"))]
REPL["N2"] = [(BODY, rows(inc, P4, P4(3) + I + "src = src - pitch * 4 + 4;\n"))]
REPL["N3"] = [(BODY, rows(idx, lambda k: I + "src += pitch;\n", I + "src += pitch;\n" + I + "src = src - pitch * 4 + 4;\n"))]
REPL["N4"] = [(BODY, rows(inc2, P4, P4(3) + I + "src = src - pitch * 4 + 4;\n"))]
REPL["N5"] = [(BODY, rows(inc, P4, P4(3) + I + "src -= pitch * 4;\n" + I + "src += 4;\n"))]
REPL["N6"] = [(BODY, rows(inc, P4, P4(3) + I + "src = src + 4 - pitch * 4;\n"))]
SCORE = ["fn_8040A0E0"]
# N1 (src += 4; src += pitch - 4 per row, no step variable) with optimizer pragmas round the
# function: retail neither hoists pitch - 4 nor shares one temporary for all four rows.
_N1 = F
for _o, _n in REPL["N1"]:
    _N1 = _N1.replace(_o, _n)
_N1 = _N1.replace("    Sint32 x, skip, step;\n", "    Sint32 x, skip;\n")
PR = ["opt_common_subs", "opt_loop_invariants", "opt_propagation", "opt_lifetimes", "opt_strength_reduction", "opt_dead_assignments"]
for _p in PR:
    REPL["N1_" + _p] = [(F, "#pragma %s off\n" % _p + _N1 + "#pragma %s reset\n" % _p)]
for _i, _p in enumerate(PR):
    for _q in PR[_i + 1:]:
        REPL["N1_%s+%s" % (_p[4:], _q[4:])] = [(F, "#pragma %s off\n#pragma %s off\n" % (_p, _q) + _N1 + "#pragma %s reset\n#pragma %s reset\n" % (_p, _q))]
