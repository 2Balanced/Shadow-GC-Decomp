OLD = "    blk->pos = blk->first = *scan;\n    MPV_DEQUANT_P()\n"
TAIL = """    v = (v - 1) | 1;
    if (blk->sign) {
        v = -v;
    }
    blk->out[blk->pos] = (float)v * ctx->scale[blk->pos];
"""
FIRST = "    blk->pos = blk->first = *scan;\n"
REPL = {
    "a": [(OLD, FIRST + "    v = ((blk->level << 1) + 1) * blk->qscale;\n    v = (v * blk->qmat[blk->pos]) >> 4;\n" + TAIL)],
    "b": [(OLD, FIRST + "    v = (blk->qmat[blk->pos] * (((blk->level << 1) + 1) * blk->qscale)) >> 4;\n" + TAIL)],
    "c": [(OLD, FIRST + "    v = (((blk->level << 1) + 1) * blk->qscale * blk->qmat[blk->pos]) >> 4;\n" + TAIL.replace("    if (blk->sign) {", "    if (blk->sign != 0) {"))],
    "d": [(OLD, FIRST + "    lvl = ((blk->level << 1) + 1) * blk->qscale;\n    v = (lvl * blk->qmat[blk->pos]) >> 4;\n" + TAIL)],
    "e": [(OLD, FIRST + "    v = (((blk->level << 1) + 1) * blk->qscale * *(blk->qmat + blk->pos)) >> 4;\n" + TAIL)],
    "f": [(OLD, FIRST + "    v = ((blk->level * 2 + 1) * blk->qscale * blk->qmat[blk->pos]) >> 4;\n" + TAIL)],
    "g": [(OLD, FIRST + "    e = blk->pos;\n    v = (((blk->level << 1) + 1) * blk->qscale * blk->qmat[e]) >> 4;\n" + TAIL)],
}
SCORE = ["fn_803E0D08"]
