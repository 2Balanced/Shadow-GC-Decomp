L1 = "    mc->src2 = src + (sC + hc);\n"
L2 = "    mc->src2 = src + (hc + sC);\n"
L3 = "    mc->src2 = sY + (hy + src);\n"
FN = "void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {\n"
INL = "static inline u8 *McAdd(u8 *p, s32 d) { return p + d; }\n"
REPL = {
 "cast": [(L1, "    mc->src2 = (u8 *)((s32)src + (sC + hc));\n"), (L2, "    mc->src2 = (u8 *)((s32)src + (sC + hc));\n"), (L3, "    mc->src2 = (u8 *)(sY + (hy + (s32)src));\n")],
 "inl": [(FN, INL + FN), (L1, "    mc->src2 = McAdd(src, sC + hc);\n"), (L2, "    mc->src2 = McAdd(src, sC + hc);\n"), (L3, "    mc->src2 = McAdd(src, hy) + sY;\n")],
 "cso": [(FN, "#pragma opt_common_subs off\n" + FN), ("    funcY(mc);\n}\n", "    funcY(mc);\n}\n#pragma opt_common_subs reset\n")],
 "idx": [(L1, "    mc->src2 = &src[sC + hc];\n"), (L2, "    mc->src2 = &src[sC + hc];\n"), (L3, "    mc->src2 = &(&src[hy])[sY];\n")],
 "same": [(L2, L1)],
 "same3": [(L2, L1), (L3, "    mc->src2 = src + hy + sY;\n")],
}
SCORE = ["fn_803DF3A0"]
