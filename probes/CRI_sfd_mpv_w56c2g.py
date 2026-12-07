SCORE = ["fn_803F6DB8"]
CALL = "            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, sj, mpv);\n"
S2 = (CALL, "            s = sj;\n            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, s, mpv);\n")
TC = """        {
            SfdMpvTc *p = &hn->tm.tc94;
            tc = p++;
        }
"""
DECL = """    s32 err;
    SfdSj *sj;
    void *mpv;
    SfdSj *s;
    SfdMpvTc *tc;
    SfdMpvWork *w;
    SfdChunk cd;
"""
REPL = {
 "u0": [S2],
 "u1": [S2, (TC, "        tc = &hn->tm.tc94;\n")],
 "u2": [S2, (TC, "        p = &hn->tm.tc94;\n        tc = p++;\n"), (DECL, DECL.replace("    SfdMpvTc *tc;\n", "    SfdMpvTc *tc;\n    SfdMpvTc *p;\n"))],
 "u3": [S2, (TC, "        p = &hn->tm.tc94;\n        tc = p++;\n"), (DECL, DECL.replace("    s32 err;\n", "    SfdMpvTc *p;\n    s32 err;\n"))],
 "u4": [S2, (TC, "        p = &hn->tm.tc94;\n        tc = p++;\n"), (DECL, DECL.replace("    SfdChunk cd;\n", "    SfdChunk cd;\n    SfdMpvTc *p;\n"))],
 "u5": [S2, (DECL, DECL.replace("    SfdMpvTc *tc;\n", "").replace("    s32 err;\n", "    s32 err;\n    SfdMpvTc *tc;\n"))],
 "u6": [S2, (DECL, DECL.replace("    SfdMpvWork *w;\n", "").replace("    SfdChunk cd;\n", "    SfdChunk cd;\n    SfdMpvWork *w;\n"))],
}
D2 = "    s32 res;\n    s32 n;\n    *more = 0;\n"
REPL = {
 "u7": [S2, (DECL, DECL.replace("    SfdMpvTc *tc;\n", "")), (D2, "    s32 res;\n    s32 n;\n    SfdMpvTc *tc;\n    *more = 0;\n")],
 "u8": [S2, (DECL, "    SfdMpvWork *w;\n" + DECL.replace("    SfdMpvWork *w;\n", ""))],
 "u9": [S2, (DECL, DECL.replace("    SfdMpvWork *w;\n", "")), (D2, "    s32 res;\n    s32 n;\n    SfdMpvWork *w;\n    *more = 0;\n")],
 "u10": [S2, (DECL, DECL.replace("    SfdMpvTc *tc;\n", "").replace("    SfdMpvWork *w;\n", "    SfdMpvWork *w;\n    SfdMpvTc *tc;\n"))],
}
