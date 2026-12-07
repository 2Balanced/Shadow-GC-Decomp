SCORE = ["fn_803F6DB8"]
H = "static inline s32 SfdMpvSkipDec(SfdMpvHn *hn, SfdSj *sj, void *mpv) {\n"
CALL = "            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, sj, mpv);\n"
RES = "    res = fn_803D7A90(mpv, sj);\n"
IFC = "    if (src->x24 < hn->tm.tc118.x24) {\n"
WL = "    w = hn->work;\n"
REPL = {
 "a": [(CALL, "            err = SfdMpvSkipDec(hn, sj, hn->work->mpv);\n")],
 "b": [(H, "static inline s32 SfdMpvSkipDec(SfdMpvHn *hn, SfdSj *sj) {\n"),
       (CALL, "            err = SfdMpvSkipDec(hn, sj);\n"), (RES, "    res = fn_803D7A90(w->mpv, sj);\n")],
 "c": [(H, "static inline s32 SfdMpvSkipDec(SfdMpvHn *hn, SfdSj *sj) {\n    void *mpv;\n"),
       (CALL, "            err = SfdMpvSkipDec(hn, sj);\n"), (IFC, "    if ((mpv = w->mpv, src->x24 < hn->tm.tc118.x24)) {\n")],
 "d": [(H, "static inline void *SfdMpvGetMpv(SfdMpvWork *w) { return w->mpv; }\nstatic inline s32 SfdMpvSkipDec(SfdMpvHn *hn, SfdSj *sj) {\n"),
       (CALL, "            err = SfdMpvSkipDec(hn, sj);\n"), (RES, "    res = fn_803D7A90(SfdMpvGetMpv(w), sj);\n")],
 "e": [(H, "static inline s32 SfdMpvSkipDec(SfdMpvHn *hn, SfdSj *sj) {\n    void *mpv;\n"),
       (CALL, "            err = SfdMpvSkipDec(hn, sj);\n"), (WL, "    w = hn->work;\n    mpv = w->mpv;\n")],
 "f": [(H, "static inline s32 SfdMpvSkipDec(SfdMpvHn *hn, SfdSj *sj) {\n    void *mpv;\n"),
       (CALL, "            err = SfdMpvSkipDec(hn, sj);\n"), (IFC, "    mpv = w->mpv;\n" + IFC)],
 "g": [(CALL, "            err = SfdMpvSkipDec(hn, sj, ((SfdMpvWork *)hn->work)->mpv);\n")],
}
H2 = "static inline s32 SfdMpvSkipDec(SfdMpvHn *hn, void *mpv, SfdSj *sj) {\n"
REPL = {
 "h": [(H, H2), (CALL, "            err = SfdMpvSkipDec(hn, hn->work->mpv, sj);\n")],
 "i": [(H, H2), (CALL, "            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, mpv, sj);\n")],
 "j": [(H, "static inline s32 SfdMpvSkipDec(void *mpv, SfdMpvHn *hn, SfdSj *sj) {\n"), (CALL, "            err = SfdMpvSkipDec(hn->work->mpv, hn, sj);\n")],
 "k": [(H, "static inline s32 SfdMpvSkipDec(SfdSj *sj, SfdMpvHn *hn, void *mpv) {\n"), (CALL, "            err = SfdMpvSkipDec(sj, hn, hn->work->mpv);\n")],
}
