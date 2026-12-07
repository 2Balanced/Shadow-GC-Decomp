# Wave 57 (C6): fn_8040A0E0 with a pointer per row. Retail walks the four rows of a tile in
# five registers (r6, r31, r7, r4, r26): each row's pointer is (previous + 4) + (pitch - 4) in the
# register of a copy of pitch - 4 (mr r7,r31; mr r4,r31 at the top, the fourth recomputed), so
# the rows are separate webs. Ours walks one src. Forms with p1..p3 (and the @N they cost: the
# file must keep @108/@171).
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
B0 = F.index("            step = pitch - 4;\n")
B1 = F.index("            out += 16;\n")
BODY = F[B0:B1]
DECL = "    Sint32 x, skip, step;\n"
assert F.count(DECL) == 1
I = "            "


def row(p, k):
    return (I + "a = (tbl[%s[0]] << 24) | (tbl[%s[1]] << 8);\n" % (p, p) +
            I + "b = (tbl[%s[2]] << 24) | (tbl[%s[3]] << 8);\n" % (p, p) +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) +
            I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))


def form(nxt, last, pre="", decl="    Sint32 x, skip, step;\n    Uint8 *p1, *p2, *p3;\n"):
    s = pre
    ps = ["src", "p1", "p2", "p3"]
    for k in range(4):
        s += row(ps[k], k) + I + "%s += 4;\n" % ps[k]
        if k < 3:
            s += I + nxt(ps[k], ps[k + 1])
    s += last
    return [(BODY, s), (DECL, decl)]


REPL = {"base": []}
REPL["F1"] = form(lambda p, q: "%s = %s + pitch - 4;\n" % (q, p), I + "src = p3 + pitch - 4;\n" + I + "src = src - pitch * 4 + 4;\n")
REPL["F1b"] = form(lambda p, q: "%s = %s + (pitch - 4);\n" % (q, p), I + "src = p3 + (pitch - 4);\n" + I + "src = src - pitch * 4 + 4;\n")
REPL["F1c"] = form(lambda p, q: "%s = %s + step;\n" % (q, p), I + "src = p3 + step;\n" + I + "src = src - pitch * 4 + 4;\n", pre=I + "step = pitch - 4;\n")
REPL["F1d"] = form(lambda p, q: "%s = %s + (pitch - 4);\n" % (q, p), I + "src = p3 + (pitch - 4) - pitch * 4 + 4;\n")
REPL["F1e"] = form(lambda p, q: "%s = %s + (pitch - 4);\n" % (q, p), I + "p3 += pitch - 4;\n" + I + "src = p3 - pitch * 4 + 4;\n")
REPL["F1f"] = form(lambda p, q: "%s = %s + pitch - 4;\n" % (q, p), I + "p3 += pitch - 4;\n" + I + "src = p3 - pitch * 4 + 4;\n")
# the step's holders become the row pointers (Sint32 addresses)
D2 = "    Sint32 x, skip, step;\n    Sint32 s1, s2, s3, s4;\n"
def form2(last):
    s = I + "s1 = pitch - 4;\n" + I + "s2 = pitch - 4;\n" + I + "s3 = pitch - 4;\n"
    ps = ["src", "(Uint8 *)s1", "(Uint8 *)s2", "(Uint8 *)s3"]
    vs = ["src", "s1", "s2", "s3"]
    for k in range(4):
        s += row("(" + ps[k] + ")" if k else "src", k) + I + "%s += 4;\n" % vs[k]
        if k < 3:
            s += I + "%s += (Sint32)%s;\n" % (vs[k + 1], vs[k])
    return [(BODY, s + last), (DECL, D2)]
REPL["F2"] = form2(I + "s4 = pitch - 4;\n" + I + "s4 += s3;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n")
SCORE = ["fn_8040A0E0"]
# F2 gives retail's step copies (addi -4; mr; mr; add) and the recomputed fourth step, but its
# `s1 += src` folds src's +4 into the next row's displacements (y + (x + 4) reassociates);
# `s1 = src + s1` is the (x + 4) + y form that keeps the addi.
def form3(init, last, nx=lambda p, q: "%s = %s + %s;\n" % (q, p, q), first="(Sint32)src", d=D2):
    s = init
    ps = ["src", "(Uint8 *)s1", "(Uint8 *)s2", "(Uint8 *)s3"]
    vs = [first, "s1", "s2", "s3"]
    for k in range(4):
        s += row("(" + ps[k] + ")" if k else "src", k) + I + "%s += 4;\n" % ["src", "s1", "s2", "s3"][k]
        if k < 3:
            s += I + nx(vs[k], ["s1", "s2", "s3"][k])
    return [(BODY, s + last), (DECL, d)]
INIT3 = I + "s1 = pitch - 4;\n" + I + "s2 = pitch - 4;\n" + I + "s3 = pitch - 4;\n"
INITC = I + "s1 = s2 = s3 = pitch - 4;\n"
L4 = I + "s4 = pitch - 4;\n" + I + "s4 = s3 + s4;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n"
L4b = I + "s4 = pitch - 4;\n" + I + "s4 = s3 + s4;\n" + I + "src = (Uint8 *)s4 - pitch * 4 + 4;\n"
REPL["F3a"] = form3(INIT3, L4)
REPL["F3b"] = form3(INITC, L4)
REPL["F3c"] = form3(INIT3, L4b)
REPL["F3d"] = form3(INITC, L4b)
REPL["F3e"] = form3(I + "s3 = pitch - 4;\n" + I + "s2 = pitch - 4;\n" + I + "s1 = pitch - 4;\n", L4)
REPL["F3f"] = form3(INITC, I + "s4 = pitch - 4;\n" + I + "s4 = s3 + s4;\n" + I + "s4 = s4 - pitch * 4 + 4;\n" + I + "src = (Uint8 *)s4;\n")
# `s1 = src + s1` forward-substitutes s1's init (F3*: hoisted, folded); a compound init keeps it.
INITG1 = "".join(I + "%s = pitch;\n" % v + I + "%s -= 4;\n" % v for v in ["s1", "s2", "s3"])
INITG2 = "".join(I + "%s = -4;\n" % v + I + "%s += pitch;\n" % v for v in ["s1", "s2", "s3"])
INITG3 = "".join(I + "%s = pitch;\n" % v for v in ["s1", "s2", "s3"]) + "".join(I + "%s -= 4;\n" % v for v in ["s1", "s2", "s3"])
L4G = I + "s4 = pitch;\n" + I + "s4 -= 4;\n" + I + "s4 = s3 + s4;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n"
REPL["G1"] = form3(INITG1, L4)
REPL["G1b"] = form3(INITG1, L4G)
REPL["G2"] = form3(INITG2, L4)
REPL["G3"] = form3(INITG3, L4)
REPL["G1c"] = form3(INITG1, L4, nx=lambda p, q: "%s += %s;\n" % (q, p))
# Explicit copies: s1's init used three times is not forward-substituted into `s1 = src + s1`.
INITH = I + "s1 = pitch - 4;\n" + I + "s2 = s1;\n" + I + "s3 = s1;\n"
INITH5 = I + "s1 = pitch - 4;\n" + I + "s2 = s1;\n" + I + "s3 = s2;\n"
INITH3 = I + "s1 = pitch - 4;\n" + I + "s2 = s1;\n" + I + "s3 = s1;\n" + I + "s4 = s1;\n"
L4H3 = I + "s4 = s3 + s4;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n"
REPL["H1"] = form3(INITH, L4)
REPL["H5"] = form3(INITH5, L4)
REPL["H3"] = form3(INITH3, L4H3)
REPL["H4"] = form3(INITH, I + "src = (Uint8 *)(s3 + (pitch - 4) - pitch * 4 + 4);\n")
REPL["H6"] = form3(INITH, I + "s4 = pitch - 4;\n" + I + "s4 += s3;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n")
# F2 (retail's copies and recomputed step) with one optimizer pragma round the function.
for _p in ["opt_propagation", "opt_common_subs", "opt_loop_invariants", "opt_strength_reduction", "opt_lifetimes", "opt_dead_assignments", "opt_dead_code"]:
    _f = F
    for o, n in REPL["F2"]:
        _f = _f.replace(o, n)
    REPL["F2_" + _p] = [(F, "#pragma %s off\n" % _p + _f + "#pragma %s reset\n" % _p)]
