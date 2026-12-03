src = open('src/CRI/mpv_idct.c', newline='').read().replace('\r\n', '\n')
a = src.index("void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {")
b = src.index("\n}\n", a) + 3
F = src[a:b]
HEAD_END = F.index("    pos->offC =")
BODY = F[HEAD_END:]
BODY2 = BODY.replace("    src = ref->v + offC;\n    mc->src = src;\n    mc->src2 = src + (sC + hc);", "    src = ref->v + offC;\n    mc->src = src;\n    mc->src2 = src + (hc + sC);")
assert BODY2 != BODY
SIG = "void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {\n"
INIT = ("    mc = &h->sub078.mc;\n    row = h->mbRow;\n    sC = ref->strideC;\n    col = h->mbCol;\n    set = h->params[3];\n"
        "    sY = ref->strideY;\n    tY = lbl_805CA920[set];\n")
DECL = {"sC": "    s32 sC;\n", "sY": "    s32 sY;\n", "offC": "    s32 offC;\n", "offY": "    s32 offY;\n",
        "mc": "    MpvMcArgs *mc;\n", "funcC": "    void (*funcC)(MpvMcArgs *mc);\n", "funcY": "    void (*funcY)(MpvMcArgs *mc);\n",
        "hy": "    s32 hy;\n", "hc": "    s32 hc;\n"}
OTHER = "    s32 row;\n    s32 col;\n    s32 set;\n    void *(*tY)[2];\n    void *(*tC)[2];\n    s32 x;\n    s32 y;\n    s32 cx;\n    s32 cy;\n    u8 *src;\n"
orders = {
 "o1": ["sC", "sY", "offC", "offY", "mc", "funcC", "funcY", "hy", "hc"],
 "o2": ["hc", "hy", "funcY", "funcC", "mc", "offY", "offC", "sY", "sC"],
}
REPL = {}
for k, o in orders.items():
    for pk, pre in (("a", True), ("b", False)):
        d = "".join(DECL[x] for x in o)
        d = (OTHER + d) if pre else (d + OTHER)
        REPL[k + pk] = [(F, SIG + d + "\n" + INIT + BODY2)]
SCORE = ["fn_803DF3A0"]
