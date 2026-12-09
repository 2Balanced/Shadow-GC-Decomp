"""Wave 61 (C3): fn_803C4ADC from W61C3 a_nblk (25 rows): the fourth prediction's products.
colsim: retail numbers the k1 product below the k0 one (the k0 product is coloured first, r21).
`k1 * s1R + k0 * v1R` builds as the plain form (wave 60), so the front end orders the add's
operands itself; these change the operands' order inside each product, which a canonical sort
may compare."""
import os
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
H1 = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
a = SRC.index(H1)
F1 = SRC[a:SRC.index("\n}\n", a) + 3]
NB = "    nblk = nsmpl / 2;\n"
G = F1.replace("    const s32 *tbl = lbl_80515A00;\n", "    const s32 *tbl;\n").replace(NB, NB + "    tbl = lbl_80515A00;\n", 1)
P4 = "(k0 * v1R + k1 * s1R)"
REPL = {"base": [(F1, G)]}
for nm, e in (("q1", "(v1R * k0 + k1 * s1R)"), ("q2", "(k0 * v1R + s1R * k1)"), ("q3", "(v1R * k0 + s1R * k1)"),
              ("q4", "(s1R * k1 + v1R * k0)"), ("q5", "(k1 * s1R + v1R * k0)"), ("q6", "(s1R * k1 + k0 * v1R)")):
    REPL[nm] = [(F1, G.replace(P4, e))]
# RESULTS (wave 61): all 25, identical builds: the products are ordered by the front end, not by the spelling.
# colsim: one neighbour more on the k0 product (v121) also gives retail's two registers.
