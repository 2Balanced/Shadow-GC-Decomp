SCORE = ["fn_803F3B80", "fn_803F9064", "fn_803F8F74", "fn_803F8C30"]
B80 = """s32 fn_803F3B80(SfdMpvHn *hn) {
    if (hn->work == NULL) {
        return 0;
    }
    return 0;
}"""
F74 = """    SfdMpvFrm *p = hn->work->frm;
    s32 i;
    for (i = 0; i < hn->work->x178; i++, p++) {
        if (p == fr) {
            return &hn->usr[i].ref;
        }
    }"""
F64 = """    s32 i;
    for (i = 0; i < 16; i++) {
        if ((u8 *)&hn->usr[i].out == pic) {
            return &hn->work->frm[i];
        }
    }"""
C30 = """    SfdMpvWork *w;
    SfdMpvFrm *fr;
    SfdMpvFrm *best;
    s32 n;
    s32 i;
    fn_803F1358(lock);
    w = hn->work;
    best = NULL;
    n = 0;"""
REPL = {
    "b80_r": [(B80, """s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;
}""")],
    "b80_else": [(B80, """s32 fn_803F3B80(SfdMpvHn *hn) {
    if (hn->work == NULL) {
        return 0;
    } else {
        return 0;
    }
}""")],
    "b80_w": [(B80, """s32 fn_803F3B80(SfdMpvHn *hn) {
    SfdMpvWork *w = hn->work;
    if (w != NULL) {
        return 0;
    }
    return 0;
}""")],
    "f74_i": [(F74, """    s32 i = 0;
    SfdMpvFrm *p = hn->work->frm;
    for (; i < hn->work->x178; i++, p++) {
        if (p == fr) {
            return &hn->usr[i].ref;
        }
    }""")],
    "f74_w": [(F74, """    SfdMpvWork *w = hn->work;
    SfdMpvFrm *p;
    s32 i;
    for (i = 0, p = w->frm; i < w->x178; i++, p++) {
        if (p == fr) {
            return &hn->usr[i].ref;
        }
    }""")],
    "f74_idx": [(F74, """    s32 i;
    for (i = 0; i < hn->work->x178; i++) {
        if (&hn->work->frm[i] == fr) {
            return &hn->usr[i].ref;
        }
    }""")],
    "f64_p": [(F64, """    SfdMpvFrm *fr = hn->work->frm;
    SfdMpvUsr *u = hn->usr;
    s32 i;
    for (i = 0; i < 16; i++, u++) {
        if ((u8 *)&u->out == pic) {
            return &fr[i];
        }
    }""")],
    "f64_p2": [(F64, """    SfdMpvUsr *u = hn->usr;
    SfdMpvFrm *fr = hn->work->frm;
    s32 i;
    for (i = 0; i < 16; i++, u++) {
        if ((u8 *)&u->out == pic) {
            return &fr[i];
        }
    }""")],
    "c30_nw": [(C30, """    s32 n;
    SfdMpvWork *w;
    SfdMpvFrm *fr;
    SfdMpvFrm *best;
    s32 i;
    fn_803F1358(lock);
    w = hn->work;
    best = NULL;
    n = 0;""")],
    "c30_order": [(C30, """    SfdMpvWork *w;
    SfdMpvFrm *fr;
    SfdMpvFrm *best;
    s32 n;
    s32 i;
    fn_803F1358(lock);
    w = hn->work;
    n = 0;
    best = NULL;""")],
}
