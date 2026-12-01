import itertools
SCORE = ["fn_803F4084", "fn_803F83FC"]
D = "static inline s32 SfdMpvSetBuf(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {"
C1 = "    return SfdMpvSetBuf(hn, buf, count, size);"
C2 = "        SfdMpvSetBuf(hn, lib->buf, lib->count, lib->size);"
P = {"buf": "u8 *buf", "count": "s32 count", "size": "s32 size"}
A2 = {"buf": "lib->buf", "count": "lib->count", "size": "lib->size"}
REPL = {}
for p in itertools.permutations(["buf", "count", "size"]):
    REPL["o_" + "_".join(p)] = [(D, "static inline s32 SfdMpvSetBuf(SfdMpvHn *hn, %s) {" % ", ".join(P[k] for k in p)),
        (C1, "    return SfdMpvSetBuf(hn, %s);" % ", ".join(p)),
        (C2, "        SfdMpvSetBuf(hn, %s);" % ", ".join(A2[k] for k in p))]
