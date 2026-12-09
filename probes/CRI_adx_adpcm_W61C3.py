"""Wave 61 (C3): both stereo decoders.  schedsim on the entry block: retail's final rows put the
table's addi after nblk's srawi (lha add, then addi, then li), which pass 1 gives only when the
pass-0 output already has the srawi first, i.e. when the address is generated after
`nblk = nsmpl / 2` (here it is generated at tbl's declaration, first, and is live across nblk's
srawi: the address then interferes with nsmpl's sign-sum temporary, one neighbour more than
colsim asks for).  These assign the declared pointer after nblk (and later)."""
import os
SCORE = ["fn_803C4ADC", "fn_803C4D3C"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
H1 = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
H2 = H1.replace("fn_803C4ADC", "fn_803C4D3C")
def fn(h):
    a = SRC.index(h)
    return SRC[a:SRC.index("\n}\n", a) + 3]
F1, F2 = fn(H1), fn(H2)
NB = "    nblk = nsmpl / 2;\n"
HI = "    s2R = histR[1];\n"
def late(f, where):
    f = f.replace("    const s32 *tbl = lbl_80515A00;\n", "    const s32 *tbl;\n")
    if where == "nblk":
        return f.replace(NB, NB + "    tbl = lbl_80515A00;\n", 1)
    if where == "hist":
        return f.replace(HI, HI + "    tbl = lbl_80515A00;\n", 1)
    if where == "first":
        return f.replace(NB, "    tbl = lbl_80515A00;\n" + NB, 1)
    if where == "for":
        return f.replace("    for (i = 0; i < nblk; i++) {\n", "    for (tbl = lbl_80515A00, i = 0; i < nblk; i++) {\n", 1)
REPL = {"base": [(F1, F1)]}
for w in ("nblk", "hist", "first", "for"):
    REPL["a_" + w] = [(F1, late(F1, w))]
    REPL["b_" + w] = [(F2, late(F2, w))]
    REPL["ab_" + w] = [(F1, late(F1, w)), (F2, late(F2, w))]
# RESULTS (wave 61): base 28 + 39. a_nblk / a_hist / a_for 25 (fn_803C4ADC; every block then schedules in retail's
# order, registers only; KEPT as a_nblk), a_first 28; fn_803C4D3C 39 in every b_* (its entry needs the address
# after the /10 constant's, which only the direct-index form gives).
