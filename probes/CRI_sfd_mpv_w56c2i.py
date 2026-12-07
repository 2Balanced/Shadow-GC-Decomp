SCORE = ["fn_803F6DB8"]
CALL = "            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, sj, mpv);\n"
TC = """        {
            SfdMpvTc *p = &hn->tm.tc94;
            tc = p++;
        }
"""
DECL = """    SfdMpvTc *tc;
    SfdMpvWork *w;
    SfdChunk cd;
"""
U2 = [(TC, "        p = &hn->tm.tc94;\n        tc = p++;\n"), (DECL, DECL.replace("    SfdMpvTc *tc;\n", "    SfdMpvTc *tc;\n    SfdMpvTc *p;\n"))]
SK0 = open("build/t/skipdec_orig.txt").read()
H = "static inline s32 SfdMpvSkipDec(SfdMpvHn *hn, SfdSj *sj, void *mpv) {\n"
H1 = "static inline s32 SfdMpvSkipDec(SfdMpvHn *hn, SfdSj *sj) {\n"
A = "    w = hn->work;\n"
k1 = SK0.replace(H, H1).replace(A, A + "    {\n    void *mpv = w->mpv;\n").replace("    return 0;\n}\n", "    }\n    return 0;\n}\n")
k2 = SK0.replace(H, H1).replace("    { SfdMpvTc *p = &hn->tm.tcC0; src = p++; }\n", "    {\n    void *mpv;\n    { SfdMpvTc *p = &hn->tm.tcC0; src = p++; }\n").replace(A, A + "    mpv = w->mpv;\n").replace("    return 0;\n}\n", "    }\n    return 0;\n}\n")
REPL = {
 "u2": [(CALL, "            s = sj;\n            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, s, mpv);\n")] + U2,
 "k1": [(CALL, "            s = sj;\n            err = SfdMpvSkipDec(hn, s);\n"), (SK0, k1)] + U2,
 "k2": [(CALL, "            s = sj;\n            err = SfdMpvSkipDec(hn, s);\n"), (SK0, k2)] + U2,
}
