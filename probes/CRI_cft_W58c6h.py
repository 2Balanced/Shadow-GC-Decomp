# Wave 58 (C6): fn_8040A0E0. W57c6t's F2 (row pointers s1..s3 set to pitch - 4 at the top of the
# tile, advanced by the previous row + 4; s4 for the next tile) under opt_propagation off keeps
# retail's chain literal (src + 4, then the add; no reassociated +4). Retail's adds take the
# previous row as the first operand: `s1 = (Sint32)src + s1`.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
B0 = F.index("            step = pitch - 4;\n")
B1 = F.index("            out += 16;\n")
BODY = F[B0:B1]
I = "            "
DECL = "    Sint32 x, skip, step;\n"
def row(p, k):
    return (I + "a = (tbl[%s[0]] << 24) | (tbl[%s[1]] << 8);\n" % (p, p) +
            I + "b = (tbl[%s[2]] << 24) | (tbl[%s[3]] << 8);\n" % (p, p) +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) +
            I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))
INIT = I + "s1 = pitch - 4;\n" + I + "s2 = pitch - 4;\n" + I + "s3 = pitch - 4;\n"
def body(adv, init=INIT, end=None, d="    Sint32 x, skip;\n    Sint32 s1, s2, s3, s4;\n"):
    vs = ["src", "s1", "s2", "s3"]
    s = init
    for k in range(4):
        s += row("src" if k == 0 else "((Uint8 *)%s)" % vs[k], k) + I + "%s += 4;\n" % vs[k]
        if k < 3:
            s += I + adv(vs[k + 1], "(Sint32)src" if k == 0 else vs[k])
    if end is None:
        end = I + "s4 = pitch - 4;\n" + I + adv("s4", "s3") + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n"
    return [(BODY, s + end), (DECL, d)]
P0, P1 = "#pragma opt_propagation off\n", "#pragma opt_propagation reset\n"
def wrap(repl, pre=P0, post=P1):
    f = F
    for o, n in repl:
        f = f.replace(o, n)
    return [(F, pre + f + post)]
ADD_CMP = lambda d, s: "%s += %s;\n" % (d, s)
ADD_REV = lambda d, s: "%s = %s + %s;\n" % (d, s, d)
REPL = {"base": []}
REPL["c"] = wrap(body(ADD_CMP))
REPL["r"] = wrap(body(ADD_REV))
REPL["r_d2"] = wrap(body(ADD_REV, d="    Sint32 x, skip;\n    Sint32 s4, s3, s2, s1;\n"))
REPL["r_d3"] = wrap(body(ADD_REV, d="    Sint32 s1, s2, s3, s4;\n    Sint32 x, skip;\n"))
SCORE = ["fn_8040A0E0"]
# The copies written out (s1's init has three uses, so `s1 = src + s1` keeps it).
INITH = I + "s1 = pitch - 4;\n" + I + "s2 = s1;\n" + I + "s3 = s1;\n"
INITH2 = I + "s1 = pitch - 4;\n" + I + "s2 = s1;\n" + I + "s3 = s2;\n"
REPL["h"] = wrap(body(ADD_REV, init=INITH))
REPL["h2"] = wrap(body(ADD_REV, init=INITH2))
REPL["h_on"] = body(ADD_REV, init=INITH)
REPL["hc"] = wrap(body(ADD_CMP, init=INITH))
# Declaration orders under the compound form (the add's operand order may follow variable ranks).
HDRD = "    Sint32 y;\n    Sint32 bw;\n    Sint32 bh;\n    Uint32 *out;\n    Uint8 *src;\n    Sint32 pitch;\n    Sint32 width;\n    Sint32 x, skip, step;\n    Uint32 a, b;\n"
assert HDRD in F
def wrapd(repl, hdr):
    f = F
    for o, n in repl:
        f = f.replace(o, n)
    f = f.replace(HDRD.replace("    Sint32 x, skip, step;\n", "    Sint32 x, skip;\n    Sint32 s1, s2, s3, s4;\n"), hdr)
    return [(F, P0 + f + P1)]
DS = {
 "o1": "    Sint32 s1, s2, s3, s4;\n    Sint32 y;\n    Sint32 bw;\n    Sint32 bh;\n    Uint32 *out;\n    Uint8 *src;\n    Sint32 pitch;\n    Sint32 width;\n    Sint32 x, skip;\n    Uint32 a, b;\n",
 "o2": "    Sint32 y;\n    Sint32 bw;\n    Sint32 bh;\n    Uint32 *out;\n    Sint32 s1, s2, s3, s4;\n    Uint8 *src;\n    Sint32 pitch;\n    Sint32 width;\n    Sint32 x, skip;\n    Uint32 a, b;\n",
 "o3": "    Sint32 y;\n    Sint32 bw;\n    Sint32 bh;\n    Uint32 *out;\n    Uint8 *src;\n    Sint32 pitch;\n    Sint32 width;\n    Sint32 x, skip;\n    Uint32 a, b;\n    Sint32 s1, s2, s3, s4;\n",
 "o4": "    Sint32 s4, s3, s2, s1;\n    Sint32 y;\n    Sint32 bw;\n    Sint32 bh;\n    Uint32 *out;\n    Uint8 *src;\n    Sint32 pitch;\n    Sint32 width;\n    Sint32 x, skip;\n    Uint32 a, b;\n",
}
for k, h in DS.items():
    REPL[k] = wrapd(body(ADD_CMP), h)
# Propagation on (retail's prev-first add operands) with row 1 read through *src++ (N2 kept row
# 1's addi 4; add): only rows 2-4 through the s variables.
def body2(r1, init=INIT, d="    Sint32 x, skip;\n    Sint32 s1, s2, s3, s4;\n", adv=ADD_CMP, end=None):
    vs = ["src", "s1", "s2", "s3"]
    s = init + r1 + I + adv("s1", "(Sint32)src")
    for k in range(1, 4):
        s += row("((Uint8 *)%s)" % vs[k], k) + I + "%s += 4;\n" % vs[k]
        if k < 3:
            s += I + adv(vs[k + 1], vs[k])
    if end is None:
        end = I + "s4 = pitch - 4;\n" + I + adv("s4", "s3") + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n"
    return [(BODY, s + end), (DECL, d)]
R1A = (I + "a = tbl[*src++] << 24;\n" + I + "a |= tbl[*src++] << 8;\n" + I + "b = tbl[*src++] << 24;\n" + I + "b |= tbl[*src++] << 8;\n" +
       I + "out[0] = out[0] & (a | 0xFF00FF);\n" + I + "out[1] = out[1] & (b | 0xFF00FF);\n")
R1B = (I + "a = (tbl[src[0]] << 24) | (tbl[src[1]] << 8);\n" + I + "b = (tbl[src[2]] << 24) | (tbl[src[3]] << 8);\n" + I + "src += 4;\n" +
       I + "out[0] = out[0] & (a | 0xFF00FF);\n" + I + "out[1] = out[1] & (b | 0xFF00FF);\n")
R1C = (I + "a = (tbl[src[0]] << 24) | (tbl[src[1]] << 8);\n" + I + "b = (tbl[src[2]] << 24) | (tbl[src[3]] << 8);\n" +
       I + "out[0] = out[0] & (a | 0xFF00FF);\n" + I + "src += 4;\n" + I + "out[1] = out[1] & (b | 0xFF00FF);\n")
R1D = (I + "a = (tbl[src[0]] << 24) | (tbl[src[1]] << 8);\n" + I + "b = (tbl[src[2]] << 24) | (tbl[src[3]] << 8);\n" +
       I + "out[0] = out[0] & (a | 0xFF00FF);\n" + I + "out[1] = out[1] & (b | 0xFF00FF);\n" + I + "src++;\n" + I + "src++;\n" + I + "src++;\n" + I + "src++;\n")
for k, r1 in [("pA", R1A), ("pB", R1B), ("pC", R1C), ("pD", R1D)]:
    REPL[k] = body2(r1)
