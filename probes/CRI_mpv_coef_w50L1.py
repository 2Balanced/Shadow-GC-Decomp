# Wave 50 (agent L1): fn_803E0D08's first dequantisation, shapes traced with tools/schedtrace.py.
# "m1" (the level masked with 0x7FFFFFFF) is the one in the source: its dead clrlwi makes the block
# scheduled again after allocation and gives retail's order (0 rows).  Others: no pass-1 reschedule
# (m2 m3 m5 e1 e3 s0a), or other code (m6 e2), or an uncoalesced mr (s0b-s0d: `s8 *s0` copied into scan).
OLD = "    v = ((((blk->level & 0x7FFFFFFF) << 1) + 1) * blk->qscale * blk->qmat[blk->pos]) >> 4;\n"
def M(a): return "    v = (((%s) + 1) * blk->qscale * blk->qmat[blk->pos]) >> 4;\n" % a
REPL = {
    "base45": [(OLD, M("blk->level << 1"))],
    "m2": [(OLD, M("(s32)((u32)blk->level << 1)"))],
    "m3": [(OLD, M("(blk->level << 1) & ~1"))],
    "m5": [(OLD, M("(u32)(blk->level << 1) >> 0"))],
    "m6": [(OLD, M("((blk->level << 2) >> 1) & ~1"))],
}
SCORE = ["fn_803E0D08"]
