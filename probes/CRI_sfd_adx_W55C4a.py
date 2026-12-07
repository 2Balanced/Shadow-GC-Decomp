SCORE = ["fn_803EDD18"]
# Wave 55 (C4): ways to keep the SJ a value of its own (retail `mr. r4,r3`): a second reaching
# definition, the SJ used on the error path, the creation call inside an inline.
S = "    sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    if (sj == NULL) {\n        return fn_803F1478(NULL, 0xFF000C05);\n    }\n"
O = "    work->adxt = adxt;\n    hn->cb = &hn->cbtab;\n    work->sj = sj;\n"
O1 = "    work->adxt = adxt;\n    work->sj = sj;\n    hn->cb = &hn->cbtab;\n"
D = "    SfdSj *sj;\n"
A = "static inline SfdAdxWork *SfdAdxWorkSet("
INL = "static inline SfdSj *SfdAdxSjCreate(SfdAdxWork *w) {\n    return fn_803CA96C(w->cprm.sjbuf, w->cprm.sjsize, w->cprm.x04);\n}\n\n"
INL2 = "static inline SfdSj *SfdAdxSjCreate(SfdAdxWork *w) {\n    SfdSj *s = fn_803CA96C(w->cprm.sjbuf, w->cprm.sjsize, w->cprm.x04);\n    return s;\n}\n\n"
REPL = {"base": []}
V = {
    "errsj": S.replace("fn_803F1478(NULL, 0xFF000C05)", "fn_803F1478(sj, 0xFF000C05)"),
    "errsjc": S.replace("fn_803F1478(NULL, 0xFF000C05)", "fn_803F1478((void *)sj, 0xFF000C05)"),
    "init": S,  # with sj = NULL at declaration
    "goto": "    sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    if (sj != NULL) {\n        goto ok;\n    }\n    return fn_803F1478(NULL, 0xFF000C05);\nok:\n",
    "inl": "    sj = SfdAdxSjCreate(work);\n    if (sj == NULL) {\n        return fn_803F1478(NULL, 0xFF000C05);\n    }\n",
    "inl2": "    sj = SfdAdxSjCreate(work);\n    if (sj == NULL) {\n        return fn_803F1478(NULL, 0xFF000C05);\n    }\n",
    "ternary": "    sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    sj = (sj != NULL) ? sj : NULL;\n    if (sj == NULL) {\n        return fn_803F1478(NULL, 0xFF000C05);\n    }\n",
}
for k, v in V.items():
    r = [(S, v)]
    if k == "init":
        r.append((D, "    SfdSj *sj = NULL;\n"))
    if k == "inl":
        r.append((A, INL + A))
    if k == "inl2":
        r.append((A, INL2 + A))
    REPL[k] = r
    REPL[k + "o"] = r + [(O, O1)]
