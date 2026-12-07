SCORE = ["fn_803EE504"]
import re
src = open("src/CRI/sfd_adx.c", encoding="utf-8").read().replace("\r\n", "\n")
i0 = src.index("s32 fn_803EE504(SfdAdxHn *hn) {\n    s32 err;")
i1 = src.index("    return err;\n}\n", i0) + len("    return err;\n}\n")
F = src[i0:i1]
mid0 = F.index("    work = hn->work;\n")
mid1 = F.index("    SfdAdxSetInfo(hn);\n")
MID = F[mid0:mid1]
TAIL = "    SfdAdxSetInfo(hn);\n    SfdAdxSetFreq(hn);\n    SfdAdxPutTime(hn);\n"
DECL = "    s32 st;\n    void *tst;\n    s32 st2;\n    void *adxt;\n    SfdAdxWork *work;\n"
HEAD = "s32 fn_803EE504(SfdAdxHn *hn) {\n    s32 err;\n    s32 len;\n"
REST = F[len(HEAD) + len(DECL):mid0]
def mk(decl, tail_in, lenp, mx):
    inl = "static inline void SfdAdxStat(SfdAdxHn *hn, s32 len) {\n" + decl + MID + (TAIL if tail_in else "") + "}\n\n"
    if lenp == "ptr":
        inl = inl.replace("s32 len) {", "s32 *len) {").replace("len == 0", "*len == 0")
    call = "    SfdAdxStat(hn, %s);\n" % ("&len" if lenp == "ptr" else "len")
    f = HEAD + REST + call + ("" if tail_in else TAIL) + "    return err;\n}\n"
    pre = "#pragma inline_max_size(4096)\n" if mx else ""
    return [(F, pre + inl + f)]
REPL = {"base": []}
for t in (0, 1):
    for lp in ("val", "ptr"):
        for mx in (0, 1):
            REPL["t%d%s%s" % (t, lp, "m" if mx else "")] = mk(DECL, t, lp, mx)
import itertools
DL = ["    s32 st;\n", "    void *tst;\n", "    s32 st2;\n", "    void *adxt;\n", "    SfdAdxWork *work;\n"]
REPL = {"base": []}
for p in itertools.permutations(range(5)):
    REPL["p" + "".join(map(str, p))] = mk("".join(DL[i] for i in p), 0, "val", 0)
