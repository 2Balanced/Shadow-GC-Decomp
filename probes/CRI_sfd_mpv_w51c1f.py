SCORE = ["fn_803F4084"]
OLD = """    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w;
    void *mpv;
    s32 err;
    if (fn_803FC0D8(hn, 5) == 0) {
        return 0;
    }
    w = &hn->mpvwork;
    hn->work = w;
"""
V = {
"a": """    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w = &hn->mpvwork;
    void *mpv;
    s32 err;
    if (fn_803FC0D8(hn, 5) == 0) {
        return 0;
    }
    hn->work = w;
""",
"b": """    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork * const w = &hn->mpvwork;
    void *mpv;
    s32 err;
    if (fn_803FC0D8(hn, 5) == 0) {
        return 0;
    }
    hn->work = w;
""",
"c": """    SfdMpvWork *w = &hn->mpvwork;
    SfdMpvLib *lib = &lbl_805CB5E8;
    void *mpv;
    s32 err;
    if (fn_803FC0D8(hn, 5) == 0) {
        return 0;
    }
    hn->work = w;
""",
"d": """    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w;
    void *mpv;
    s32 err;
    w = &hn->mpvwork;
    if (fn_803FC0D8(hn, 5) == 0) {
        return 0;
    }
    hn->work = w;
""",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
