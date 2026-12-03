exec(open("probes/CRI_sfd_mpv_w51c1h.py").read().split("V = {}")[0])
V = {}
V["bptr"] = BASE.replace("""    lib->buf = w->bufs.buf;
    lib->count = w->bufs.count;
    lib->size = w->bufs.size;""", """    {
        SfdMpvBuf *b = &w->bufs;
        lib->buf = b->buf;
        lib->count = b->count;
        lib->size = b->size;
    }""")
V["pptr"] = BASE.replace("""    lib->prm = w->prm;""", """    {
        SfdMpvPrm *p = &lib->prm;
        *p = w->prm;
    }""")
V["pptr2"] = BASE.replace("""    lib->prm = w->prm;""", """    {
        SfdMpvPrm *p = &w->prm;
        lib->prm = *p;
    }""")
V["hcpy"] = BASE.replace("""    if (fn_803D9FD8(mpv) != 0) {
        return fn_803F1478(hn, 0xFF000F0C);
    }""", """    {
        SfdMpvHn *h = hn;
        if (fn_803D9FD8(mpv) != 0) {
            return fn_803F1478(h, 0xFF000F0C);
        }
    }""")
V["mpvn"] = BASE.replace("""    w->mpv = NULL;
    return 0;""", """    w->mpv = mpv = NULL;
    return 0;""")
V["r"] = BASE.replace("""    if (fn_803D9FD8(mpv) != 0) {
        return fn_803F1478(hn, 0xFF000F0C);
    }
    w->mpv = NULL;
    return 0;""", """    if (fn_803D9FD8(mpv) != 0) {
        return fn_803F1478(hn, 0xFF000F0C);
    } else {
        w->mpv = NULL;
        return 0;
    }""")
REPL = {k: [(OLD, v)] for k, v in V.items()}
