SCORE = ["fn_803F6DB8"]
H0 = "static inline s32 SfdMpvSkipDec(SfdMpvHn *hn, SfdSj *sj) {\n"
H1 = "static inline s32 SfdMpvSkipDec(SfdMpvHn *hn, SfdSj *sj, void *mpv) {\n"
L0 = "    SfdMpvWork *w;\n    void *mpv;\n    s32 used;\n"
L1 = "    SfdMpvWork *w;\n    s32 used;\n"
A0 = "    w = hn->work;\n    mpv = w->mpv;\n    if (src->x24 < hn->tm.tc118.x24) {\n"
A1 = "    w = hn->work;\n    if (src->x24 < hn->tm.tc118.x24) {\n"
C0 = "            err = SfdMpvSkipDec(hn, sj);\n"
FD = "s32 fn_803F6DB8(SfdMpvHn *hn, s32 len, s32 code, s32 flag, s32 *more) {\n"
DECLS = ["s32 err;", "SfdSj *sj;", "SfdSj *s;", "SfdMpvTc *tc;", "SfdMpvWork *w;", "SfdChunk cd;", "SfdChunk ck;", "s32 res;", "s32 n;"]
DB = "".join("    %s\n" % d for d in DECLS)
CALLS = {
 "c1": "            err = SfdMpvSkipDec(hn, sj, hn->work->mpv);\n",
 "c2": "            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, sj, mpv);\n",
 "c3": "            err = SfdMpvSkipDec(hn, sj, mpv = hn->work->mpv);\n",
}
REPL = {}
for ck, cv in CALLS.items():
    poss = [None] if ck == "c1" else range(len(DECLS) + 1)
    for pos in poss:
        r = [(H0, H1), (L0, L1), (A0, A1), (C0, cv)]
        if pos is not None:
            d = DECLS[:pos] + ["void *mpv;"] + DECLS[pos:]
            r.append((FD + DB, FD + "".join("    %s\n" % x for x in d)))
        REPL[ck + ("" if pos is None else "_%d" % pos)] = r
SD = ["SfdMpvTc *src;", "SfdMpvTc *dst;", "SfdMpvWork *w;", "s32 used;", "s32 res;", "s32 err;"]
SDB = H1 + "".join("    %s\n" % d for d in SD)
base = REPL["c2_2"]
REPL = {}
for pos in range(6):
    d = [x for x in SD if x != "SfdMpvWork *w;"]
    d = d[:pos] + ["SfdMpvWork *w;"] + d[pos:]
    REPL["w%d" % pos] = base + [(SDB, H1 + "".join("    %s\n" % x for x in d))]
for pos in [1, 2, 3, 4]:
    REPL["sjw_%d" % pos] = REPL_SAVE = None
del REPL["sjw_1"], REPL["sjw_2"], REPL["sjw_3"], REPL["sjw_4"]
import itertools as _it
REPL = {}
PN = {"hn": "SfdMpvHn *hn", "sj": "SfdSj *sj", "mpv": "void *mpv"}
for perm in _it.permutations(["hn", "sj", "mpv"]):
    h = "static inline s32 SfdMpvSkipDec(" + ", ".join(PN[x] for x in perm) + ") {\n"
    c = "            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(" + ", ".join(perm) + ");\n"
    REPL["p_" + "_".join(perm)] = [(H0, h), (L0, L1), (A0, A1), (C0, c), base[-1]]
REPL = {}
CB0 = """        if (fn_803F4D04(hn, &cd) != 0) {
            err = SfdMpvSkipDec(hn, sj);
"""
REPL["blk1"] = [(H0, H1), (L0, L1), (A0, A1), (CB0, """        if (fn_803F4D04(hn, &cd) != 0) {
            void *mpv = hn->work->mpv;
            err = SfdMpvSkipDec(hn, sj, mpv);
""")]
REPL["blk2"] = [(H0, H1), (L0, L1), (A0, A1), (CB0, """        if (fn_803F4D04(hn, &cd) != 0) {
            void *mpv;
            mpv = hn->work->mpv;
            err = SfdMpvSkipDec(hn, sj, mpv);
""")]
REPL["blk3"] = [(H0, H1), (L0, L1), (A0, A1), (CB0, """        if (fn_803F4D04(hn, &cd) != 0) {
            SfdMpvWork *w2 = hn->work;
            void *mpv = w2->mpv;
            err = SfdMpvSkipDec(hn, sj, mpv);
""")]
for pos in [1, 2, 3, 4]:
    d = DECLS[:pos] + ["void *mpv;"] + DECLS[pos:]
    REPL["sjfirst_%d" % pos] = [(H0, H1), (L0, L1), (A0, A1), (C0, "            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, s = sj, mpv);\n"), (FD + DB, FD + "".join("    %s\n" % x for x in d))]
d = DECLS[:2] + ["void *mpv;"] + DECLS[2:]
REPL = {"keep": [(H0, H1), (L0, L1), (A0, A1), (C0, "            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, sj, mpv);\n"), (FD + DB, FD + "".join("    %s\n" % x for x in d))]}
