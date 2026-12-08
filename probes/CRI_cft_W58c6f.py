# Wave 58 (C6): fn_8040A0E0 with the four rows as a k loop the IR unroller expands: retail's
# step `pitch - 4` sits at the top of the tile loop (hoisted out of the row loop only), copied for
# rows 2-3 and recomputed for row 4, the shape of an unrolled loop's first/last copies.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
B0 = F.index("            step = pitch - 4;\n")
B1 = F.index("            x++;\n")
BODY = F[B0:B1]
I = "            "
J = I + "    "
DECL = "    Sint32 x, skip, step;\n"
D2 = "    Sint32 x, skip, step, k;\n"
def kloop(rowtxt, adv, end, kind="for", outadv=None):
    if kind == "for":
        s = I + "for (k = 0; k < 4; k++) {\n"
    else:
        s = I + "k = 0;\n" + I + "while (k < 4) {\n"
    s += rowtxt + adv
    if kind != "for":
        s += J + "k++;\n"
    s += I + "}\n" + end
    return s
R_IDX = (J + "a = (tbl[src[0]] << 24) | (tbl[src[1]] << 8);\n" + J + "b = (tbl[src[2]] << 24) | (tbl[src[3]] << 8);\n" +
         J + "out[0] = out[0] & (a | 0xFF00FF);\n" + J + "out[1] = out[1] & (b | 0xFF00FF);\n" + J + "out += 2;\n")
R_INC = (J + "a = tbl[*src++] << 24;\n" + J + "a |= tbl[*src++] << 8;\n" + J + "b = tbl[*src++] << 24;\n" + J + "b |= tbl[*src++] << 8;\n" +
         J + "out[0] = out[0] & (a | 0xFF00FF);\n" + J + "out[1] = out[1] & (b | 0xFF00FF);\n" + J + "out += 2;\n")
R_K = (J + "a = (tbl[src[0]] << 24) | (tbl[src[1]] << 8);\n" + J + "b = (tbl[src[2]] << 24) | (tbl[src[3]] << 8);\n" +
       J + "out[k * 2] = out[k * 2] & (a | 0xFF00FF);\n" + J + "out[k * 2 + 1] = out[k * 2 + 1] & (b | 0xFF00FF);\n")
R_NA = (J + "out[0] = out[0] & ((tbl[src[0]] << 24) | (tbl[src[1]] << 8) | 0xFF00FF);\n" +
        J + "out[1] = out[1] & ((tbl[src[2]] << 24) | (tbl[src[3]] << 8) | 0xFF00FF);\n" + J + "out += 2;\n")
A1 = J + "src += 4;\n" + J + "src += pitch - 4;\n"
A2 = J + "src += pitch - 4;\n"
A3 = J + "src += pitch;\n"
E1 = I + "src = src - pitch * 4 + 4;\n" + I + "out += 8;\n"
E1k = I + "src = src - pitch * 4 + 4;\n" + I + "out += 16;\n"
E3 = I + "src = src - pitch * 4 + 4;\n" + I + "out += 8;\n"
REPL = {"base": []}
for kind in ("for", "while"):
    t = kind[0]
    REPL[t + "idx"] = [(BODY, kloop(R_IDX, A1, E1, kind)), (DECL, D2)]
    REPL[t + "inc"] = [(BODY, kloop(R_INC, A2, E1, kind)), (DECL, D2)]
    REPL[t + "k"] = [(BODY, kloop(R_K, A1, E1k, kind)), (DECL, D2)]
    REPL[t + "na"] = [(BODY, kloop(R_NA, A1, E1, kind)), (DECL, D2)]
    REPL[t + "idx3"] = [(BODY, kloop(R_IDX, A3, E3, kind)), (DECL, D2)]
    REPL[t + "inc_u"] = [(BODY, "#pragma ppc_unroll_instructions_limit 128\n" + kloop(R_INC, A2, E1, kind)), (DECL, D2)]
SCORE = ["fn_8040A0E0"]
