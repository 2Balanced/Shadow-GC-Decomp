# Wave 57 (C6): fn_8040A0E0. Retail walks one source pointer through the four rows of a block with
# a fresh register per row (r6 -> r31 -> r7 -> r4 -> r26), adding pitch - 4 computed inside the
# block loop and copied (mr r7,r31; mr r4,r31) for rows 2 and 3, recomputed for row 4. Shapes: the
# rows as a k-loop (compiler-unrolled), the step as an expression, inline per-row helpers.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LOOP0 = F[F.index("        for (x = 0; x < bw; x++) {\n"):F.index("        src += pitch * 3 + (pitch - width);\n")]

ROWK = """                a = (tbl[src[0]] << 24) | (tbl[src[1]] << 8);
                b = (tbl[src[2]] << 24) | (tbl[src[3]] << 8);
                out[k * 2] = out[k * 2] & (a | 0xFF00FF);
                out[k * 2 + 1] = out[k * 2 + 1] & (b | 0xFF00FF);
"""


def kloop(adv, pre="", post="            src = src - pitch * 4 + 4;\n            out += 16;\n"):
    return ("        for (x = 0; x < bw; x++) {\n" + pre +
            "            for (k = 0; k < 4; k++) {\n" + ROWK + adv + "            }\n" + post +
            "        }\n")


DECL = ("    Sint32 x, skip, step;\n", "    Sint32 x, skip, step;\n    Sint32 k;\n")
PR = [("", ""), ("L", "#pragma ppc_unroll_instructions_limit 128\n"), ("U", "#pragma opt_unroll_count 4\n#pragma ppc_unroll_instructions_limit 128\n")]
ADV = {
    "e": "                src += 4;\n                src += pitch - 4;\n",
    "e1": "                src += 4;\n                src = src + pitch - 4;\n",
    "s": "                step = pitch - 4;\n                src += 4;\n                src += step;\n",
}
REPL = {"base": []}
for an, adv in ADV.items():
    for pn, pr in PR:
        REPL["k" + an + pn] = [(F, pr + F.replace(LOOP0, kloop(adv)).replace(*DECL))]
SCORE = ["fn_8040A0E0"]
