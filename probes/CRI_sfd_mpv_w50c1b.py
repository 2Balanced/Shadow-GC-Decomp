SCORE = ["fn_803F4084"]
REPL = {}
W0 = [("""    SfdMpvWork *w;
    void *mpv;
    s32 err;
    if (fn_803FC0D8(hn, 5) == 0) {
        return 0;
    }
    w = &hn->mpvwork;
    hn->work = w;
    if ((err = fn_803F3CF4(hn, w)) != 0) {""", """    void *mpv;
    s32 err;
    if (fn_803FC0D8(hn, 5) == 0) {
        return 0;
    }
    hn->work = &hn->mpvwork;
    if ((err = fn_803F3CF4(hn, &hn->mpvwork)) != 0) {"""), ("    w->mpv = mpv;\n    if (fn_803F9BE0() != 0) {\n        SfdMpvSetBufLib", "    hn->mpvwork.mpv = mpv;\n    if (fn_803F9BE0() != 0) {\n        SfdMpvSetBufLib")]
REPL["now"] = W0
REPL["now_lib"] = W0 + [("    SfdMpvLib *lib = &lbl_805CB5E8;\n    void *mpv;", "    void *mpv;\n    SfdMpvLib *lib = &lbl_805CB5E8;")]
REPL["wlast"] = [("    SfdMpvWork *w;\n    void *mpv;\n    s32 err;\n    if (fn_803FC0D8(hn, 5)", "    void *mpv;\n    s32 err;\n    SfdMpvWork *w;\n    if (fn_803FC0D8(hn, 5)")]
REPL["libin"] = [("    SfdMpvLib *lib = &lbl_805CB5E8;\n    SfdMpvWork *w;", "    SfdMpvWork *w;"), ("        SfdMpvSetBufLib(hn, lib->buf, lib->count, lib->size);", "        SfdMpvSetBufLib(hn, lbl_805CB5E8.buf, lbl_805CB5E8.count, lbl_805CB5E8.size);")]
REPL["now_libin"] = W0 + REPL["libin"]
REPL["now_set"] = [W0[0], ("    w->mpv = mpv;\n    if (fn_803F9BE0() != 0) {\n        SfdMpvSetBufLib(hn,", "    hn->mpvwork.mpv = mpv;\n    if (fn_803F9BE0() != 0) {\n        SfdMpvSetBuf(hn,")]
REPL["base"] = [("s32 fn_803F4084(SfdMpvHn *hn) {", "s32 fn_803F4084(SfdMpvHn *hn) {")]
