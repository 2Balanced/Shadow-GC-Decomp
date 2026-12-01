OLD = """    mc->stride = sC;
    mc->coef = coef;
    src = ref->u + offC;
    mc->src = src;
    mc->src2 = src + (sC + hc);
    funcC(mc);
    mc->coef = coef + 0x20;
    src = ref->v + offC;
    mc->src = src;
    mc->src2 = src + (sC + hc);
    funcC(mc);
"""
FN = "void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {\n"
INL = """static void MpvMcBlock(MpvMcArgs *mc, void (*func)(MpvMcArgs *mc), s16 *coef, u8 *src, s32 stride, s32 half) {
    mc->coef = coef;
    mc->src = src;
    mc->src2 = src + (stride + half);
    func(mc);
}

"""
REPL = {
    "i1": [(OLD, "    mc->stride = sC;\n    MpvMcBlock(mc, funcC, coef, ref->u + offC, sC, hc);\n    MpvMcBlock(mc, funcC, coef + 0x20, ref->v + offC, sC, hc);\n"), (FN, INL + FN)],
    "i2": [(OLD, OLD.replace("    mc->src2 = src + (sC + hc);\n    funcC(mc);\n    mc->coef = coef + 0x20;", "    mc->src2 = src + (sC + hc);\n    funcC(mc);\n    mc->coef = coef + 0x20;").replace("    src = ref->v + offC;\n    mc->src = src;\n    mc->src2 = src + (sC + hc);", "    src = ref->v + offC;\n    mc->src = src;\n    mc->src2 = src + (hc + sC);"))],
    "i3": [(OLD, OLD.replace("(sC + hc)", "(mc->stride + hc)"))],
}
SCORE = ["fn_803DF3A0"]
