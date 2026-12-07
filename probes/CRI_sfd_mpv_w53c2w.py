import itertools
SCORE = ["fn_803F4084"]
SIG = "static inline s32 SfdMpvSetBufLib(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {\n"
CALL = "        SfdMpvSetBufLib(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);\n"
P = {"buf": ("u8 *buf", "lbl_805CB5F4"), "count": ("s32 count", "lbl_805CB5F0"), "size": ("s32 size", "lbl_805CB5EC")}
FN = "s32 fn_803F4084(SfdMpvHn *hn) {\n"
INL = """static inline SfdMpvWork *SfdMpvWorkE1(SfdMpvHn *hn) {
    if (0) {
        return NULL;
    }
    return &hn->mpvwork;
}

"""
REPL = {}
for perm in itertools.permutations(["buf", "count", "size"]):
    sig = "static inline s32 SfdMpvSetBufLib(SfdMpvHn *hn, %s) {\n" % ", ".join(P[x][0] for x in perm)
    call = "        SfdMpvSetBufLib(hn, %s);\n" % ", ".join(P[x][1] for x in perm)
    nm = "".join(x[0] for x in perm)
    REPL[nm] = [(SIG, sig), (CALL, call)]
    REPL[nm + "w"] = [(SIG, sig), (CALL, call), (FN, INL + FN), ("    w = &hn->mpvwork;\n    hn->work = w;\n", "    w = SfdMpvWorkE1(hn);\n    hn->work = w;\n")]
