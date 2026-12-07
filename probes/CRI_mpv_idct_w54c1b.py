L1 = "    mc->src2 = src + (sC + hc);\n"
L2 = "    mc->src2 = src + (hc + sC);\n"
L3 = "    mc->src2 = sY + (hy + src);\n"
FN = "void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {\n"
C1 = "    mc->src2 = (u8 *)((s32)src + (sC + hc));\n"
C2 = "    mc->src2 = (u8 *)((s32)src + (hc + sC));\n"
T = {
 "a": L3,
 "b": "    mc->src2 = (u8 *)(sY + (hy + (s32)src));\n",
 "c": "    mc->src2 = (u8 *)((s32)(src + hy) + sY);\n",
 "d": "    mc->src2 = src + hy + sY;\n",
 "e": "    mc->src2 = (u8 *)(sY + (s32)(src + hy));\n",
 "f": "    mc->src2 = (u8 *)((s32)src + (hy + sY));\n",
}
REPL = {}
for k, t in T.items():
    REPL["c" + k] = [(L1, C1), (L2, C2), (L3, t)]
    REPL["s" + k] = [(L1, C1), (L2, C1), (L3, t), (FN, "#pragma opt_common_subs off\n" + FN), ("    funcY(mc);\n}\n", "    funcY(mc);\n}\n#pragma opt_common_subs reset\n")]
SCORE = ["fn_803DF3A0"]
