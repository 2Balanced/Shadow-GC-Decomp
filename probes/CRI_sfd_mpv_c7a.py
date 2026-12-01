SCORE = ["fn_803F9064"]
A = """    SfdMpvFrm *fr = hn->work->frm;
    SfdMpvUsr *u = hn->usr;
    s32 i;
    for (i = 0; i < 16; i++, u++) {
        if ((u8 *)&u->out == pic) {
            return &fr[i];
        }
    }
    return NULL;"""
V = {
"a": """    s32 i;
    SfdMpvFrm *fr = hn->work->frm;
    SfdMpvUsr *u = hn->usr;
    for (i = 0; i < 16; i++, u++) {
        if ((u8 *)&u->out == pic) {
            return &fr[i];
        }
    }
    return NULL;""",
"b": """    SfdMpvUsr *u = hn->usr;
    s32 i;
    for (i = 0; i < 16; i++, u++) {
        if ((u8 *)&u->out == pic) {
            return &hn->work->frm[i];
        }
    }
    return NULL;""",
"c": """    s32 i;
    for (i = 0; i < 16; i++) {
        if ((u8 *)&hn->usr[i].out == pic) {
            return &hn->work->frm[i];
        }
    }
    return NULL;""",
"d": """    SfdMpvFrm *fr = hn->work->frm;
    s32 i;
    for (i = 0; i < 16; i++) {
        if ((u8 *)&hn->usr[i].out == pic) {
            return &fr[i];
        }
    }
    return NULL;""",
"e": """    SfdMpvUsr *u;
    SfdMpvFrm *fr;
    s32 i;
    fr = hn->work->frm;
    u = hn->usr;
    for (i = 0; i < 16; i++, u++) {
        if ((u8 *)&u->out == pic) {
            return &fr[i];
        }
    }
    return NULL;""",
"f": """    SfdMpvFrm *fr = hn->work->frm;
    s32 i;
    for (i = 0; i < 16; i++) {
        if (pic == (u8 *)&hn->usr[i].out) {
            return fr + i;
        }
    }
    return NULL;""",
}
REPL = {k: [(A, v)] for k, v in V.items()}
