# Wave 58 (C6): fn_8040A0E0 from W57c6t's F2 (retail's step copies and recomputed fourth step);
# F2's only structural miss is row 1: `src += 4; s1 += (Sint32)src;` folds src's +4 into row 2's
# displacements. Rows 2-4 (`s1 += 4; s2 += s1;`, Sint32) keep addi; add. Row 1 the same way.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
B0 = F.index("            step = pitch - 4;\n")
B1 = F.index("            out += 16;\n")
BODY = F[B0:B1]
I = "            "
def row(p, k):
    return (I + "a = (tbl[%s[0]] << 24) | (tbl[%s[1]] << 8);\n" % (p, p) +
            I + "b = (tbl[%s[2]] << 24) | (tbl[%s[3]] << 8);\n" % (p, p) +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) +
            I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))
INIT = I + "s1 = pitch - 4;\n" + I + "s2 = pitch - 4;\n" + I + "s3 = pitch - 4;\n"
def body(v0, init=INIT, end=None, pre=""):
    vs = [v0, "s1", "s2", "s3"]
    s = pre + init
    for k in range(4):
        s += row("((Uint8 *)%s)" % vs[k], k) + I + "%s += 4;\n" % vs[k]
        if k < 3:
            s += I + "%s += %s;\n" % (vs[k + 1], vs[k])
    if end is None:
        end = I + "s4 = pitch - 4;\n" + I + "s4 += s3;\n" + I + "%s = s4 - pitch * 4 + 4;\n" % v0
    return s + end
DECL = "    Sint32 x, skip, step;\n"
REPL = {"base": []}
# src an Sint32 address throughout
FS = F.replace("    Uint8 *src;\n", "    Sint32 src;\n").replace("    src = dst->f00;\n", "    src = (Sint32)dst->f00;\n")
FS = FS.replace(BODY, body("src"))
REPL["S1"] = [(F, FS.replace(DECL, "    Sint32 x, skip, step;\n    Sint32 s1, s2, s3, s4;\n"))]
REPL["S1d"] = [(F, FS.replace(DECL, "    Sint32 x, skip;\n    Sint32 s1, s2, s3, s4;\n"))]
REPL["S1e"] = [(F, FS.replace(DECL, "    Sint32 x, skip;\n    Sint32 s4, s3, s2, s1;\n"))]
# a Sint32 copy of src for row 1
F0 = F.replace(BODY, body("s0", pre=I + "s0 = (Sint32)src;\n", end=I + "s4 = pitch - 4;\n" + I + "s4 += s3;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n"))
REPL["S0"] = [(F, F0.replace(DECL, "    Sint32 x, skip;\n    Sint32 s0, s1, s2, s3, s4;\n"))]
SCORE = ["fn_8040A0E0"]
# F2 (`s1 += (Sint32)src` etc.) with other initialisations of s1..s3: the fold of row 1 needs s1's
# init visible as pitch - 4; copies are not.
def f2(init, end=None, v0="(Sint32)src", decl="    Sint32 x, skip, step;\n    Sint32 s1, s2, s3, s4;\n"):
    vs = ["src", "s1", "s2", "s3"]
    s = init
    for k in range(4):
        s += row("src" if k == 0 else "((Uint8 *)%s)" % vs[k], k) + I + "%s += 4;\n" % vs[k]
        if k < 3:
            s += I + "%s += %s;\n" % (vs[k + 1], v0 if k == 0 else vs[k])
    if end is None:
        end = I + "s4 = pitch - 4;\n" + I + "s4 += s3;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n"
    return [(BODY, s + end), (DECL, decl)]
REPL["F2"] = f2(INIT)
REPL["F2c"] = f2(I + "s1 = s2 = s3 = pitch - 4;\n")
REPL["F2r"] = f2(I + "s3 = pitch - 4;\n" + I + "s2 = pitch - 4;\n" + I + "s1 = pitch - 4;\n")
REPL["F2st"] = f2(I + "step = pitch - 4;\n" + I + "s1 = step;\n" + I + "s2 = step;\n" + I + "s3 = step;\n")
REPL["F2st4"] = f2(I + "step = pitch - 4;\n" + I + "s1 = step;\n" + I + "s2 = step;\n" + I + "s3 = step;\n",
                   end=I + "s4 = step;\n" + I + "s4 += s3;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n")
REPL["F2cp"] = f2(I + "s1 = pitch - 4;\n" + I + "s2 = s1;\n" + I + "s3 = s1;\n")
REPL["F2sw"] = f2(INIT, v0="(Sint32)src")
# Row 1's add written other ways (rows 2-4 as F2).
def f2r1(init, r1, decl="    Sint32 x, skip, step;\n    Sint32 s1, s2, s3, s4;\n", end=None):
    vs = ["src", "s1", "s2", "s3"]
    s = init
    for k in range(4):
        s += row("src" if k == 0 else "((Uint8 *)%s)" % vs[k], k)
        if k == 0:
            s += r1
        else:
            s += I + "%s += 4;\n" % vs[k]
            if k < 3:
                s += I + "%s += %s;\n" % (vs[k + 1], vs[k])
    if end is None:
        end = I + "s4 = pitch - 4;\n" + I + "s4 += s3;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n"
    return [(BODY, s + end), (DECL, decl)]
REPL["R2"] = f2r1(INIT, I + "src += 4;\n" + I + "s1 = (Sint32)src + s1;\n")
REPL["R3"] = f2r1(INIT, I + "s1 += (Sint32)(src + 4);\n")
REPL["R4"] = f2r1(INIT, I + "s1 += (Sint32)src + 4;\n")
REPL["R5"] = f2r1(INIT, I + "s1 += 4;\n" + I + "s1 += (Sint32)src;\n")
REPL["R6"] = f2r1(I + "s2 = pitch - 4;\n" + I + "s3 = pitch - 4;\n", I + "src += 4;\n" + I + "s1 = pitch - 4;\n" + I + "s1 += (Sint32)src;\n")
REPL["R7"] = f2r1(INIT, I + "src += 4;\n" + I + "s1 = s1 + (Sint32)src;\n")
REPL["R8"] = f2r1(INIT, I + "src = src + 4;\n" + I + "s1 += (Sint32)src;\n")
REPL["R9"] = f2r1(INIT, I + "s1 += (Sint32)(src += 4);\n")
REPL["R10"] = f2r1(INIT, I + "src += 4;\n" + I + "s1 += (Sint32)src;\n", end=I + "s4 = pitch - 4;\n" + I + "s4 += s3;\n" + I + "src = (Uint8 *)s4 - pitch * 4 + 4;\n")
# diagnostics: s1 a copy (root elsewhere)
REPL["D1"] = f2r1(I + "s4 = pitch - 4;\n" + INIT, I + "src += 4;\n" + I + "s1 += (Sint32)src;\n", end=I + "s4 += s3;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n")
REPL["D2"] = f2r1(I + "step = pitch - 4;\n" + INIT, I + "src += 4;\n" + I + "s1 += (Sint32)src;\n", end=I + "s4 = step;\n" + I + "s4 += s3;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n")
