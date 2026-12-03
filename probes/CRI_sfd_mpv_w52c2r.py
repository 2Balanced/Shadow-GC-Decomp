SCORE = ["fn_803F3BA0"]
REPL = {}
FN = "s32 fn_803F3BA0(SfdMpvHn *hn) {\n"
INL = "static inline void *SfdMpvGetMpv(SfdMpvWork *w) {\n    return w->mpv;\n}\n\nstatic inline SfdMpvWork *SfdMpvGetWork(SfdMpvHn *hn) {\n    return hn->work;\n}\n\n"
REPL["i1"] = [(FN, INL + FN), ("    mpv = w->mpv;\n    if (mpv == NULL) {\n        return 0;\n    }\n    lib->prm = w->prm;", "    mpv = SfdMpvGetMpv(w);\n    if (mpv == NULL) {\n        return 0;\n    }\n    lib->prm = w->prm;")]
REPL["i2"] = [(FN, INL + FN), ("    SfdMpvWork *w = hn->work;\n    mpv = w->mpv;\n    if (mpv == NULL) {\n        return 0;\n    }\n    lib->prm = w->prm;", "    SfdMpvWork *w = SfdMpvGetWork(hn);\n    mpv = w->mpv;\n    if (mpv == NULL) {\n        return 0;\n    }\n    lib->prm = w->prm;")]
REPL["i3"] = [("    if (fn_803D9FD8(mpv) != 0) {\n        return fn_803F1478(hn, 0xFF000F0C);\n    }\n    w->mpv = NULL;\n    return 0;\n}\n\ns32 fn_803F3B98", "    {\n        s32 r = fn_803D9FD8(mpv);\n        if (r != 0) {\n            return fn_803F1478(hn, 0xFF000F0C);\n        }\n    }\n    w->mpv = NULL;\n    return 0;\n}\n\ns32 fn_803F3B98")]
REPL["i4"] = [("    lib->buf = w->bufs.buf;\n    lib->count = w->bufs.count;\n    lib->size = w->bufs.size;\n    if (fn_803D9FD8(mpv)", "    {\n        SfdMpvBuf *b = &w->bufs;\n        lib->buf = b->buf;\n        lib->count = b->count;\n        lib->size = b->size;\n    }\n    if (fn_803D9FD8(mpv)")]
REPL["i5"] = [("    lib->buf = w->bufs.buf;\n    lib->count = w->bufs.count;\n    lib->size = w->bufs.size;\n    if (fn_803D9FD8(mpv)", "    {\n        SfdMpvBuf *b0 = &w->bufs;\n        SfdMpvBuf *b = b0++;\n        lib->buf = b->buf;\n        lib->count = b->count;\n        lib->size = b->size;\n    }\n    if (fn_803D9FD8(mpv)")]
OLDF = """s32 fn_803F3BA0(SfdMpvHn *hn) {
    void *mpv;
    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w = hn->work;
"""
REPL["j1"] = [(OLDF, """static inline s32 SfdMpvDestroy(SfdMpvHn *hn) {
    void *mpv;
    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w = hn->work;
"""), ("    w->mpv = NULL;\n    return 0;\n}\n\ns32 fn_803F3B98", "    w->mpv = NULL;\n    return 0;\n}\n\ns32 fn_803F3BA0(SfdMpvHn *hn) {\n    return SfdMpvDestroy(hn);\n}\n\ns32 fn_803F3B98")]
REPL["j2"] = [(OLDF, """static inline s32 SfdMpvDestroy(SfdMpvHn *hn, SfdMpvLib *lib) {
    void *mpv;
    SfdMpvWork *w = hn->work;
"""), ("    w->mpv = NULL;\n    return 0;\n}\n\ns32 fn_803F3B98", "    w->mpv = NULL;\n    return 0;\n}\n\ns32 fn_803F3BA0(SfdMpvHn *hn) {\n    return SfdMpvDestroy(hn, &lbl_805CB5E8);\n}\n\ns32 fn_803F3B98")]
REPL["j3"] = [(OLDF, """static inline s32 SfdMpvDestroy(SfdMpvHn *hn, SfdMpvWork *w) {
    void *mpv;
    SfdMpvLib *lib = &lbl_805CB5E8;
"""), ("    w->mpv = NULL;\n    return 0;\n}\n\ns32 fn_803F3B98", "    w->mpv = NULL;\n    return 0;\n}\n\ns32 fn_803F3BA0(SfdMpvHn *hn) {\n    return SfdMpvDestroy(hn, hn->work);\n}\n\ns32 fn_803F3B98")]
