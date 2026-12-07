SCORE = ["fn_803F6DB8"]
CALL = "            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, sj, mpv);\n"
H = "static inline s32 SfdMpvSkipDec(SfdMpvHn *hn, SfdSj *sj, void *mpv) {\n"
WL = "    w = hn->work;\n    if (src->x24 < hn->tm.tc118.x24) {\n"
WD = "    SfdMpvWork *w;\n    s32 used;\n"
REPL = {
 "t1": [(CALL, "            s = sj;\n            w = hn->work;\n            mpv = w->mpv;\n            err = SfdMpvSkipDec(hn, s, mpv);\n")],
 "t2": [(CALL, "            s = sj;\n            w = hn->work;\n            mpv = w->mpv;\n            err = SfdMpvSkipDec(hn, s, w, mpv);\n"),
        (H, "static inline s32 SfdMpvSkipDec(SfdMpvHn *hn, SfdSj *sj, SfdMpvWork *w, void *mpv) {\n"), (WL, "    if (src->x24 < hn->tm.tc118.x24) {\n"), (WD, "    s32 used;\n")],
 "t3": [(CALL, "            s = sj;\n            w = hn->work;\n            mpv = w->mpv;\n            err = SfdMpvSkipDec(hn, s, mpv);\n"),
        (WL, "    w = hn->work;\n    if (src->x24 < hn->tm.tc118.x24) {\n")],
 "t4": [(CALL, "            s = sj;\n            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, s, mpv);\n            w = w;\n")],
 "t5": [(CALL, "            s = sj;\n            err = SfdMpvSkipDec(hn, s, mpv = hn->work->mpv);\n")],
 "t6": [(CALL, "            s = sj;\n            err = SfdMpvSkipDec(hn, s, hn->work->mpv);\n")],
}
