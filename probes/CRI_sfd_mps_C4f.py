SCORE = ["fn_803F1CB0"]
T0 = """    info = SfdMpsFrmInfo(hn);
    if (info != NULL) {
        w = SfdMpsWorkOf(hn);
"""
REPL = {}
REPL["s3"] = [(T0, """    w = SfdMpsWorkOf(hn);
    info = SfdMpsFrmInfo(hn);
    if (info != NULL) {
""")]
FI = """static inline SfdMpsInfo *SfdMpsFrmInfo(SfdMpsHn *hn) {
    if (hn->frm == NULL) {
        return NULL;
    }
    if (hn->work->x20 > 0) {
        return NULL;
    }
    return &hn->frm->info;
}
"""
FI2 = FI + """
static inline SfdMpsInfo *SfdMpsFrmInfo2(SfdMpsHn *hn) {
    SfdMpsInfo *r;
    if (hn->frm == NULL) {
        r = NULL;
    } else if (hn->work->x20 > 0) {
        r = NULL;
    } else {
        r = &hn->frm->info;
    }
    return r;
}
"""
REPL["s4"] = [(FI, FI2), (T0, T0.replace("SfdMpsFrmInfo(hn)", "SfdMpsFrmInfo2(hn)"))]
FI3 = FI + """
static inline SfdMpsInfo *SfdMpsFrmInfo3(SfdMpsHn *hn, SfdMpsWork *w) {
    if (hn->frm == NULL) {
        return NULL;
    }
    if (hn->work->x20 > 0) {
        return NULL;
    }
    return &hn->frm->info;
}
"""
REPL["s5"] = [(T0, """    info = SfdMpsFrmInfo(hn);
    if (info != NULL) {
        w = hn->work;
""")]
REPL["s6"] = [(T0, """    if ((info = SfdMpsFrmInfo(hn)) != NULL) {
        w = SfdMpsWorkOf(hn);
""")]
