SCORE = ["fn_803F4084"]
REPL = {}
H0 = """    w = &hn->mpvwork;
    hn->work = w;
    if ((err = fn_803F3CF4(hn, w)) != 0) {"""
REPL["chain"] = [(H0, """    hn->work = w = &hn->mpvwork;
    if ((err = fn_803F3CF4(hn, w)) != 0) {""")]
REPL["reload"] = [(H0, """    hn->work = &hn->mpvwork;
    w = hn->work;
    if ((err = fn_803F3CF4(hn, w)) != 0) {""")]
REPL["winit"] = [("    SfdMpvWork *w;\n    void *mpv;\n    s32 err;\n    if (fn_803FC0D8(hn, 5) == 0) {\n        return 0;\n    }\n    w = &hn->mpvwork;\n", "    SfdMpvWork *w = &hn->mpvwork;\n    void *mpv;\n    s32 err;\n    if (fn_803FC0D8(hn, 5) == 0) {\n        return 0;\n    }\n")]
REPL["locs"] = [("        SfdMpvSetBufLib(hn, lib->buf, lib->count, lib->size);", "        u8 *buf = lib->buf;\n        s32 count = lib->count;\n        s32 size = lib->size;\n        SfdMpvSetBufLib(hn, buf, count, size);")]
REPL["setbuf"] = [("        SfdMpvSetBufLib(hn, lib->buf, lib->count, lib->size);", "        SfdMpvSetBuf(hn, lib->buf, lib->count, lib->size);")]
REPL["cst"] = [("    SfdMpvLib *lib = &lbl_805CB5E8;\n", "    SfdMpvLib *const lib = &lbl_805CB5E8;\n")]
REPL["libw"] = [("    SfdMpvLib *lib = &lbl_805CB5E8;\n    SfdMpvWork *w;\n", "    SfdMpvWork *w;\n    SfdMpvLib *lib = &lbl_805CB5E8;\n")]
H1 = """    SfdMpvWork *w;
    void *mpv;
    s32 err;
    if (fn_803FC0D8(hn, 5) == 0) {
        return 0;
    }
    w = &hn->mpvwork;
    hn->work = w;
    if ((err = fn_803F3CF4(hn, w)) != 0) {"""
NW = """    void *mpv;
    s32 err;
    if (fn_803FC0D8(hn, 5) == 0) {
        return 0;
    }
    hn->work = &hn->mpvwork;
    if ((err = fn_803F3CF4(hn, &hn->mpvwork)) != 0) {"""
END = "    w->mpv = mpv;\n    if (fn_803F9BE0() != 0) {\n        SfdMpvSetBufLib"
REPL["cs1"] = [(H1, NW), (END, END.replace("    w->mpv = mpv;", "    (&hn->mpvwork)->mpv = mpv;"))]
REPL["cs2"] = [(H1, NW.replace("    void *mpv;\n", "    void *mpv;\n    SfdMpvWork *w;\n")), (END, END.replace("    w->mpv = mpv;", "    w = &hn->mpvwork;\n    w->mpv = mpv;"))]
REPL["cs3"] = [(H1, NW), (END, END.replace("    w->mpv = mpv;", "    *(void **)&hn->mpvwork = mpv;"))]
REPL["cs4"] = [(H1, NW), (END, END.replace("    w->mpv = mpv;", "    hn->work->mpv = mpv;"))]
