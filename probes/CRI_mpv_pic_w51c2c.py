OLD = "    flag[4] = ((MpvBlockFunc)h->idctFunc)(h, blk);\n"
def R(s): return [(OLD, s)]
REPL = {
    "p1": R("    flag[4] = (u8)(((MpvBlockFunc)h->idctFunc)(h, blk) & 0xFF);\n"),
    "p2": R("    flag[4] = (u8)((s32 (*)(MpvHandle *, void *))h->idctFunc)(h, blk);\n"),
    "p3": R("    flag[4] = ((s32 (*)(MpvHandle *, void *))h->idctFunc)(h, blk) & 0xFF;\n"),
    "p4": R("    flag[4] = (s8)((MpvBlockFunc)h->idctFunc)(h, blk);\n"),
    "p5": R("    flag[4] = ((s16 (*)(MpvHandle *, void *))h->idctFunc)(h, blk);\n"),
    "p6": R("    flag[4] = (u8)(s32)((MpvBlockFunc)h->idctFunc)(h, blk);\n"),
    "p7": R("    flag[4] = ((MpvBlockFunc)h->idctFunc)(h, blk) & 0x7FFFFFFF;\n"),
    "p8": R("    flag[4] = ((s32 (*)(MpvHandle *, void *))h->idctFunc)(h, blk) != 0;\n"),
}
SCORE = ["fn_803D548C"]
TD = "typedef u8 (*MpvBlockFunc)(MpvHandle *h, void *blk);"
REPL["q1"] = [(TD, "typedef s32 (*MpvBlockFunc)(MpvHandle *h, void *blk);")]
REPL["q2"] = [(TD, "typedef int (*MpvBlockFunc)(MpvHandle *h, void *blk);")]
SCORE = ["fn_803D548C", "fn_803D53D8"]
