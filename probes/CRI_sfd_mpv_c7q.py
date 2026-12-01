SCORE = ["fn_803F8F74"]
A = """    SfdMpvFrm *p = hn->work->frm;
    s32 i;
    for (i = 0; i < hn->work->x178; i++, p++) {
        if (p == fr) {"""
REPL = {}
REPL["w1"] = [(A, """    s32 i;
    SfdMpvWork *w;
    SfdMpvFrm *p;
    i = 0;
    w = hn->work;
    for (p = w->frm; i < w->x178; i++, p++) {
        if (p == fr) {""")]
REPL["w2"] = [(A, """    s32 i;
    SfdMpvFrm *p;
    i = 0;
    p = (SfdMpvFrm *)hn->work;
    for (p = ((SfdMpvWork *)p)->frm; i < hn->work->x178; i++, p++) {
        if (p == fr) {""")]
REPL["w3"] = [(A, """    s32 i;
    SfdMpvFrm *p;
    i = 0;
    p = hn->work->frm;
    for (; i < hn->work->x178; i++, p++) {
        if (p == fr) {""")]
REPL["w4"] = [(A, """    SfdMpvFrm *p;
    s32 i;
    i = 0;
    p = hn->work->frm;
    for (; i < hn->work->x178; i++, p++) {
        if (p == fr) {""")]
