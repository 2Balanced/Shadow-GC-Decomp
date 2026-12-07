SCORE = ["fn_803EDD18"]
S = "    sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    if (sj == NULL) {\n"
A = "static inline SfdAdxWork *SfdAdxWorkSet("
INL = {
 "u": "static inline SfdSj *SfdAdxSjOf(u32 r) {\n    return (SfdSj *)r;\n}\n\n",
 "s": "static inline SfdSj *SfdAdxSjOf(s32 r) {\n    return (SfdSj *)r;\n}\n\n",
 "v": "static inline SfdSj *SfdAdxSjOf(void *r) {\n    return (SfdSj *)r;\n}\n\n",
 "uw": "static inline SfdSj *SfdAdxSjOf(u32 r) {\n    SfdSj *s = (SfdSj *)r;\n    return s;\n}\n\n",
}
REPL = {"base": []}
for k, inl in INL.items():
    cast = {"u": "(u32)", "s": "(s32)", "v": "(void *)", "uw": "(u32)"}[k]
    REPL[k] = [(A, inl + A), (S, "    sj = SfdAdxSjOf(%sfn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04));\n    if (sj == NULL) {\n" % cast)]
    REPL[k + "2"] = [(A, inl + A), (S, "    if ((sj = SfdAdxSjOf(%sfn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04))) == NULL) {\n" % cast)]
REPL["i1"] = [(S, "    {\n        u32 r = (u32)fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n        sj = (SfdSj *)r;\n    }\n    if (sj == NULL) {\n")]
