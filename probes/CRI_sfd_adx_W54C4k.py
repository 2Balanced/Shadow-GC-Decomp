SCORE = ["fn_803EDD18"]
O = "    work->adxt = adxt;\n    hn->cb = &hn->cbtab;\n    work->sj = sj;\n"
O1 = "    work->adxt = adxt;\n    work->sj = sj;\n    hn->cb = &hn->cbtab;\n"
S = "    sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    if (sj == NULL) {\n"
RP = ("static inline SfdAdxWork *SfdAdxWorkSet(", "static inline SfdSj *SfdAdxRp(SfdSj *r) {\n    return r;\n}\n\nstatic inline SfdAdxWork *SfdAdxWorkSet(")
V = {
 "w1": "    sj = SfdAdxRp(fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04));\n    if (sj == NULL) {\n",
 "w2": "    if ((sj = SfdAdxRp(fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04))) == NULL) {\n",
 "w3": "    sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    if (SfdAdxRp(sj) == NULL) {\n",
 "w4": "    if ((sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04)) == NULL) {\n",
}
REPL = {"base": []}
for k, v in V.items():
    REPL[k] = [RP, (S, v)]
    REPL[k + "o"] = [RP, (S, v), (O, O1)]
