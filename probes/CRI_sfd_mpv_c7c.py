SCORE = ["fn_803F8F74"]
A = """    SfdMpvFrm *p = hn->work->frm;
    s32 i;
    for (i = 0; i < hn->work->x178; i++, p++) {"""
REPL = {}
REPL["a"] = [(A, """    s32 i;
    SfdMpvFrm *p = hn->work->frm;
    for (i = 0; i < hn->work->x178; i++, p++) {""")]
REPL["b"] = [(A, """    s32 i;
    SfdMpvFrm *p;
    p = hn->work->frm;
    for (i = 0; i < hn->work->x178; i++, p++) {""")]
REPL["c"] = [(A, """    SfdMpvFrm *p;
    s32 i;
    p = hn->work->frm;
    for (i = 0; i < hn->work->x178; i++, p++) {""")]
F = A + """
        if (p == fr) {"""
REPL["d"] = [(F, """    s32 i;
    for (i = 0; i < hn->work->x178; i++) {
        if (&hn->work->frm[i] == fr) {""")]
REPL["e"] = [(F, """    SfdMpvWork *w = hn->work;
    s32 i;
    for (i = 0; i < w->x178; i++) {
        if (&w->frm[i] == fr) {""")]
REPL["f"] = [(F, """    s32 i;
    SfdMpvWork *w = hn->work;
    for (i = 0; i < w->x178; i++) {
        if (&w->frm[i] == fr) {""")]
REPL["g"] = [(F, """    s32 i;
    SfdMpvFrm *p = hn->work->frm;
    for (i = 0; i < hn->work->x178; i++) {
        if (&p[i] == fr) {""")]
REPL["h"] = [(A, """    SfdMpvFrm *p;
    s32 i;
    for (i = 0, p = hn->work->frm; i < hn->work->x178; i++, p++) {""")]
REPL["h2"] = [(A, """    s32 i;
    SfdMpvFrm *p;
    for (i = 0, p = hn->work->frm; i < hn->work->x178; i++, p++) {""")]
REPL["h3"] = [(A, """    s32 i;
    SfdMpvFrm *p;
    i = 0;
    p = hn->work->frm;
    for (; i < hn->work->x178; i++, p++) {""")]
G = """    SfdMpvFrm *p = hn->work->frm;
    s32 i;
    for (i = 0; i < hn->work->x178; i++, p++) {
        if (p == fr) {
            return &hn->usr[i].ref;
        }
    }
    return NULL;"""
REPL["k1"] = [(G, """    SfdMpvFrm *p = hn->work->frm;
    s32 i;
    for (i = 0; i < hn->work->x178; i++, p++) {
        if (p == fr) {
            break;
        }
    }
    if (i < hn->work->x178) {
        return &hn->usr[i].ref;
    }
    return NULL;""")]
REPL["k2"] = [(G, """    s32 i;
    SfdMpvUsr *u;
    SfdMpvFrm *p = hn->work->frm;
    for (i = 0; i < hn->work->x178; i++, p++) {
        if (p == fr) {
            u = &hn->usr[i];
            return &u->ref;
        }
    }
    return NULL;""")]
REPL["k3"] = [(G, """    s32 i = 0;
    SfdMpvFrm *p = hn->work->frm;
    while (i < hn->work->x178) {
        if (p == fr) {
            return &hn->usr[i].ref;
        }
        i++;
        p++;
    }
    return NULL;""")]
