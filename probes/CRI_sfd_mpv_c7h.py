SCORE = ["fn_803F4084"]
A = """    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w;
    void *mpv;
    s32 err;
    if (fn_803FC0D8(hn, 5) == 0) {"""
REPL = {}
REPL["a"] = [(A, """    SfdMpvWork *w;
    SfdMpvLib *lib = &lbl_805CB5E8;
    void *mpv;
    s32 err;
    if (fn_803FC0D8(hn, 5) == 0) {""")]
REPL["b"] = [(A, """    SfdMpvWork *w;
    SfdMpvLib *lib;
    void *mpv;
    s32 err;
    lib = &lbl_805CB5E8;
    if (fn_803FC0D8(hn, 5) == 0) {""")]
REPL["c"] = [(A, """    s32 err;
    SfdMpvWork *w;
    SfdMpvLib *lib = &lbl_805CB5E8;
    void *mpv;
    if (fn_803FC0D8(hn, 5) == 0) {""")]
REPL["d"] = [(A, """    SfdMpvWork *w;
    void *mpv;
    s32 err;
    if (fn_803FC0D8(hn, 5) == 0) {"""), ("        SfdMpvSetBuf(hn, lib->buf, lib->count, lib->size);", "        SfdMpvSetBuf(hn, lbl_805CB5E8.buf, lbl_805CB5E8.count, lbl_805CB5E8.size);")]
REPL["e"] = [(A, """    SfdMpvLib *lib;
    SfdMpvWork *w;
    void *mpv;
    s32 err;
    if (fn_803FC0D8(hn, 5) == 0) {"""), ("    if (fn_803F9BE0() != 0) {\n        SfdMpvSetBuf(hn, lib->buf", "    lib = &lbl_805CB5E8;\n    if (fn_803F9BE0() != 0) {\n        SfdMpvSetBuf(hn, lib->buf")]
