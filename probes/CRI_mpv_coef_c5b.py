OLD = "    blk->pos = blk->first = *scan;\n    MPV_DEQUANT_P()\n"
TAIL = """    v = (v - 1) | 1;
    if (blk->sign) {
        v = -v;
    }
    blk->out[blk->pos] = (float)v * ctx->scale[blk->pos];
"""
FIRST = "    blk->pos = blk->first = *scan;\n"
def r(x, first=FIRST):
    return [(OLD, first + x + TAIL)]
REPL = {
    "a": r("    v = (blk->level << 1) + 1;\n    v *= blk->qscale;\n    v *= blk->qmat[blk->pos];\n    v >>= 4;\n"),
    "b": r("    v = (blk->level << 1) + 1;\n    v = (v * blk->qscale * blk->qmat[blk->pos]) >> 4;\n"),
    "c": r("    v = (((blk->level << 1) + 1) * blk->qscale * blk->qmat[blk->pos]) >> 4;\n", "    blk->first = *scan;\n    blk->pos = blk->first;\n"),
    "d": r("    v = (((blk->level << 1) + 1) * blk->qscale * blk->qmat[blk->pos]) >> 4;\n", "    blk->pos = blk->first = scan[0];\n"),
    "e": r("    v = (((blk->level << 1) + 1) * blk->qscale * blk->qmat[blk->pos]) >> 4;\n", "    blk->first = *scan;\n    blk->pos = *scan;\n"),
    "f": r("    v = (((blk->level << 1) + 1) * blk->qscale * blk->qmat[blk->pos]) >> 4;\n", "    v = *scan;\n    blk->first = v;\n    blk->pos = v;\n"),
    "g": r("    v = (((blk->level << 1) + 1) * blk->qscale * blk->qmat[blk->pos]) >> 4;\n", "    blk->pos = blk->first = *(ctx->scan + blk->run);\n"),
}
SCORE = ["fn_803E0D08"]
