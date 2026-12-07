import itertools
SCORE = ["fn_803F4084"]
SIG = "static inline s32 SfdMpvSetBufLib(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {\n"
CALL = "        SfdMpvSetBufLib(hn, lib->buf, lib->count, lib->size);\n"
P = {"buf": ("u8 *buf", "lib->buf"), "count": ("s32 count", "lib->count"), "size": ("s32 size", "lib->size")}
LOC = "    SfdMpvBuf *b = &hn->work->bufs;\n    s32 i;\n"
REPL = {}
for perm in itertools.permutations(["buf", "count", "size"]):
    sig = "static inline s32 SfdMpvSetBufLib(SfdMpvHn *hn, %s) {\n" % ", ".join(P[x][0] for x in perm)
    call = "        SfdMpvSetBufLib(hn, %s);\n" % ", ".join(P[x][1] for x in perm)
    for li, loc in enumerate([LOC, "    s32 i;\n    SfdMpvBuf *b = &hn->work->bufs;\n"]):
        REPL["".join(x[0] for x in perm) + str(li)] = [(SIG, sig), (CALL, call), (SIG.replace(SIG, sig) + LOC, sig + loc)]
