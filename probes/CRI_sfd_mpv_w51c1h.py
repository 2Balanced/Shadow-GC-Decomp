SCORE = ["fn_803F3BA0"]
BASE = """s32 fn_803F3BA0(SfdMpvHn *hn) {
    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w = hn->work;
    void *mpv;
    mpv = w->mpv;
    if (mpv == NULL) {
        return 0;
    }
    lib->prm = w->prm;
    memcpy(lib->wk, w->wk, sizeof(lib->wk));
    memcpy(lib->bufs, w->buf, sizeof(lib->bufs));
    lib->buf = w->bufs.buf;
    lib->count = w->bufs.count;
    lib->size = w->bufs.size;
    if (fn_803D9FD8(mpv) != 0) {
        return fn_803F1478(hn, 0xFF000F0C);
    }
    w->mpv = NULL;
    return 0;
}
"""
OLD = BASE.replace("""    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w = hn->work;
    void *mpv;
""", """    void *mpv;
    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w = hn->work;
""")
V = {}
V["base"] = BASE
V["err"] = BASE.replace("""    if (fn_803D9FD8(mpv) != 0) {
        return fn_803F1478(hn, 0xFF000F0C);
    }""", """    if (fn_803D9FD8(mpv) != 0) {
        s32 err = fn_803F1478(hn, 0xFF000F0C);
        return err;
    }""")
V["err2"] = BASE.replace("    void *mpv;\n", "    void *mpv;\n    s32 err;\n").replace("""    if (fn_803D9FD8(mpv) != 0) {
        return fn_803F1478(hn, 0xFF000F0C);
    }""", """    err = fn_803D9FD8(mpv);
    if (err != 0) {
        return fn_803F1478(hn, 0xFF000F0C);
    }""")
V["mpvasg"] = BASE.replace("""    mpv = w->mpv;
    if (mpv == NULL) {""", """    if ((mpv = w->mpv) == NULL) {""")
V["wnull"] = BASE.replace("""    w->mpv = NULL;
    return 0;""", """    mpv = NULL;
    w->mpv = mpv;
    return 0;""")
V["cnt"] = BASE.replace("""    lib->buf = w->bufs.buf;
    lib->count = w->bufs.count;
    lib->size = w->bufs.size;""", """    lib->buf = w->bufs.buf;
    lib->count = w->bufs.count;
    lib->size = w->bufs.size;
    ;""")
V["sz"] = BASE.replace("sizeof(lib->wk)", "8").replace("sizeof(lib->bufs)", "64")
V["ret0"] = BASE.replace("""    w->mpv = NULL;
    return 0;
}""", """    w->mpv = NULL;
    return 0;
}""").replace("""    if (mpv == NULL) {
        return 0;
    }""", """    if (mpv == NULL) {
        return 0;
    } else {
    }""")
V["hncopy"] = BASE.replace("""    if (fn_803D9FD8(mpv) != 0) {
        return fn_803F1478(hn, 0xFF000F0C);""", """    if (fn_803D9FD8(mpv) != 0) {
        return fn_803F1478((SfdMpvHn *)hn, 0xFF000F0C);""")
V["errc"] = BASE.replace("""        return fn_803F1478(hn, 0xFF000F0C);""", """        s32 code = 0xFF000F0C;
        return fn_803F1478(hn, code);""")
V["wkbuf"] = BASE.replace("""    memcpy(lib->wk, w->wk, sizeof(lib->wk));
    memcpy(lib->bufs, w->buf, sizeof(lib->bufs));""", """    memcpy(&lib->wk, &w->wk, sizeof(lib->wk));
    memcpy(&lib->bufs, &w->buf, sizeof(lib->bufs));""")
V["cast"] = BASE.replace("""    memcpy(lib->wk, w->wk, sizeof(lib->wk));
    memcpy(lib->bufs, w->buf, sizeof(lib->bufs));""", """    memcpy((void *)lib->wk, (void *)w->wk, sizeof(lib->wk));
    memcpy((void *)lib->bufs, (void *)w->buf, sizeof(lib->bufs));""")
REPL = {k: [(OLD, v)] for k, v in V.items()}
