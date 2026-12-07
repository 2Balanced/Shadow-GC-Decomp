SCORE = ["fn_803EDD18"]
SJ = "    sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    if (sj == NULL) {\n"
FN = "s32 fn_803EDD18(SfdAdxHn *hn) {\n"
INL = {
 "x1": "static inline SfdSj *SfdAdxSjCreate(SfdAdxWork *work) {\n    SfdSj *s = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    if (s == NULL) {\n        return NULL;\n    }\n    return s;\n}\n\n",
 "x2": "static inline SfdSj *SfdAdxSjCreate(SfdAdxWork *work) {\n    SfdSj *r = NULL;\n    SfdSj *s = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    if (s != NULL) {\n        r = s;\n    }\n    return r;\n}\n\n",
 "x3": "static inline SfdSj *SfdAdxSjCreate(SfdAdxWork *work) {\n    SfdSj *s;\n    s = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    if (s == NULL) {\n        s = NULL;\n    }\n    return s;\n}\n\n",
}
REPL = {}
for k, v in INL.items():
    REPL[k] = [(FN, v + FN), (SJ, "    sj = SfdAdxSjCreate(work);\n    if (sj == NULL) {\n")]
REPL["y1"] = [("    SfdSj *sj;\n    s32 err;\n    if (fn_803FC0D8", "    SfdSj *sj;\n    s32 err;\n    sj = NULL;\n    if (fn_803FC0D8"),
              (SJ, "    if (adxt != NULL) {\n        sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    }\n    if (sj == NULL) {\n")]
