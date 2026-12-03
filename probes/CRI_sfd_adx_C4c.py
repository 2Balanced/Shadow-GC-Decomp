SCORE = ["fn_803EDD18"]
OLD = """    sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);
    if (sj == NULL) {"""
D = """    SfdSj *sj;
    s32 err;
    if (fn_803FC0D8(hn, 6) == 0) {"""
REPL = {
 "cond": [(OLD, """    if ((sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04)) == NULL) {""")],
 "vp": [(D, D.replace("SfdSj *sj;", "void *sj;")), ("    work->sj = sj;", "    work->sj = (SfdSj *)sj;")],
 "s32": [(D, D.replace("SfdSj *sj;", "s32 sj;")), ("    work->sj = sj;", "    work->sj = (SfdSj *)sj;"), (OLD, OLD.replace("sj = fn", "sj = (s32)fn").replace("sj == NULL", "sj == 0"))],
 "not": [(OLD, OLD.replace("sj == NULL", "!sj"))],
 "decl_first": [(D, """    SfdSj *sj;
    SfdAdxWork *work;
    s32 err;
    if (fn_803FC0D8(hn, 6) == 0) {"""), ("    SfdAdxWork *work;\n    void *adxt;\n    SfdSj *sj;\n", "    SfdSj *sj;\n    SfdAdxWork *work;\n    void *adxt;\n")],
 "wsj": [(OLD, """    work->sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);
    sj = work->sj;
    if (sj == NULL) {""")],
}
FN = "s32 fn_803EDD18(SfdAdxHn *hn) {"
REPL = {
 "inl1": [(FN, """static inline SfdSj *SfdAdxCreateSj(SfdAdxWork *work) {
    return fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);
}

""" + FN), (OLD, "    sj = SfdAdxCreateSj(work);\n    if (sj == NULL) {")],
 "inl2": [(FN, """static inline SfdSj *SfdAdxCreateSj(SfdAdxWork *work) {
    SfdSj *s = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);
    return s;
}

""" + FN), (OLD, "    sj = SfdAdxCreateSj(work);\n    if (sj == NULL) {")],
 "inl3": [(FN, """static inline SfdSj *SfdAdxCreateSj(void *buf, s32 size, s32 x) {
    return fn_803CA96C(buf, size, x);
}

""" + FN), (OLD, "    sj = SfdAdxCreateSj(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    if (sj == NULL) {")],
 "inl4": [(FN, """static inline SfdSj *SfdAdxCreateSj(SfdAdxWork *work) {
    SfdSj *s;
    s = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);
    if (s == NULL) {
        return NULL;
    }
    return s;
}

""" + FN), (OLD, "    sj = SfdAdxCreateSj(work);\n    if (sj == NULL) {")],
}
