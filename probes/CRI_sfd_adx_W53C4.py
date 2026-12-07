SCORE = ["fn_803EDD18"]
NL = chr(10)
S = ["    work->adxt = adxt;\n", "    hn->cb = &hn->cbtab;\n", "    work->sj = sj;\n", "    hn->cbtab.x00 = ((SfdAdxt *)adxt)->x0c;\n"]
OLD = "".join(S)
P0321 = (OLD, S[0] + S[3] + S[2] + S[1])
P0213 = (OLD, S[0] + S[2] + S[1] + S[3])
SJ = "    sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    if (sj == NULL) {\n"
FN = "s32 fn_803EDD18(SfdAdxHn *hn) {\n"
I1 = "static inline SfdSj *SfdAdxSjCreate(SfdAdxWork *work) {\n    SfdSj *s = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    return s;\n}\n\n"
I2 = "static inline SfdSj *SfdAdxSjCreate(SfdAdxWork *work) {\n    return fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n}\n\n"
V = {
 "a": [(SJ, "    if ((sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04)) == NULL) {\n")],
 "b": [(SJ, "    sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    if (!sj) {\n")],
 "c": [(FN, I1 + FN), (SJ, "    sj = SfdAdxSjCreate(work);\n    if (sj == NULL) {\n")],
 "d": [(FN, I2 + FN), (SJ, "    sj = SfdAdxSjCreate(work);\n    if (sj == NULL) {\n")],
 "e": [(SJ, "    {\n        SfdSj *s = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n        sj = s;\n    }\n    if (sj == NULL) {\n")],
 "f": [(SJ, "    sj = (SfdSj *)fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);\n    if ((void *)sj == NULL) {\n")],
}
REPL = {}
for k, v in V.items():
    REPL[k] = v
    REPL[k + "_0321"] = v + [P0321]
    REPL[k + "_0213"] = v + [P0213]
REPL["base0213"] = [P0213]
