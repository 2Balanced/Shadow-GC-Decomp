OLD = "    blk->pos = blk->first = *scan;\n    MPV_DEQUANT_P()\n"
TAIL = """    v = (v - 1) | 1;
    if (blk->sign) {
        v = -v;
    }
    blk->out[blk->pos] = (float)v * ctx->scale[blk->pos];
"""
FIRST = "    blk->pos = blk->first = *scan;\n"
STD = "    v = (((blk->level << 1) + 1) * blk->qscale * blk->qmat[blk->pos]) >> 4;\n"
FN = "s32 fn_803E0D08(MpvCoefCtx *ctx, MpvCoefBlk *blk) {\n"
def r(x, first=FIRST, tail=TAIL, extra=None, prag=None):
    l = [(OLD, first + x + tail)]
    if extra: l.append(extra)
    if prag:
        l.append((FN, "".join("#pragma %s\n" % p for p in prag) + FN))
    return l
DL = (FN + "    double *clr;\n", FN + "    double *clr;\n    s32 m;\n")
REPL = {
    "lv1": r("    v = (((blk->level << 1) + 1) * blk->qscale * blk->qmat[((MpvCoefBlk *)blk)->pos]) >> 4;\n"),
    "lv2": r("    v = (((blk->level << 1) + 1) * blk->qscale * blk->qmat[*(s32 *)((u8 *)blk + 0x14)]) >> 4;\n"),
    "lv3": r("    v = (((blk->level << 1) + 1) * blk->qscale * blk->qmat[(&blk->first)[1]]) >> 4;\n"),
    "m1": r("    m = ((blk->level << 1) + 1) * blk->qscale;\n    v = (m * blk->qmat[blk->pos]) >> 4;\n", extra=DL),
    "m2": r("    m = ((blk->level << 1) + 1) * blk->qscale;\n    v = (blk->qmat[blk->pos] * m) >> 4;\n", extra=DL),
    "m3": r("    m = (blk->level << 1) + 1;\n    m *= blk->qscale;\n    v = (m * blk->qmat[blk->pos]) >> 4;\n", extra=DL),
    "s1": r(STD, prag=["scheduling off"]),
    "s2": r(STD, prag=["scheduling 750"]),
    "s3": r(STD, prag=["scheduling 603e"]),
    "s4": r(STD, prag=["scheduling 604"]),
    "s5": r(STD, prag=["schedule_z on"]),
    "s6": r(STD, prag=["scheduling 601"]),
    "s7": r(STD, prag=["scheduling 7400"]),
}
SCORE = ["fn_803E0D08"]
REPL = {
    "f1": r(STD, first="    blk->first = blk->pos = *scan;\n"),
    "f2": r(STD, first="    blk->pos = *scan;\n    blk->first = blk->pos;\n"),
    "f3": r(STD, first="    lvl = *scan;\n    blk->pos = blk->first = lvl;\n"),
    "f4": r(STD.replace("blk->qmat[blk->pos]", "blk->qmat[blk->first]"), first="    blk->pos = blk->first = *scan;\n"),
    "f5": r("    v = (blk->qscale * ((blk->level << 1) + 1) * blk->qmat[blk->pos]) >> 4;\n"),
    "f6": r("    v = ((((blk->level << 1) + 1) * blk->qscale) * blk->qmat[blk->pos]) >> 4;\n", tail=TAIL.replace("    if (blk->sign) {\n        v = -v;\n    }\n", "    if (blk->sign != 0) {\n        v = -v;\n    }\n")),
    "f7": r("    e = blk->sign;\n" + STD, tail=TAIL.replace("if (blk->sign)", "if (e)")),
}
DB = (FN + "    double *clr;\n", FN + "    double *clr;\n    MpvCoefBlk *b;\n")
REPL = {
    "b1": r("    b = blk;\n    v = (((b->level << 1) + 1) * b->qscale * b->qmat[b->pos]) >> 4;\n", extra=DB),
    "b2": r("    v = (((blk->level << 1) + 1) * blk->qscale * blk->qmat[b->pos]) >> 4;\n", first="    b = blk;\n" + FIRST, extra=DB),
    "b3": r("    v = (((blk->level << 1) + 1) * blk->qscale * b->qmat[b->pos]) >> 4;\n", first="    b = blk;\n" + FIRST, extra=DB),
    "b4": r(STD, first="    b = blk;\n    b->pos = b->first = *scan;\n", extra=DB),
    "b5": r(STD, first="    blk->pos = blk->first = *scan;\n", extra=DB, prag=["opt_pointer_analysis on"]),
}
