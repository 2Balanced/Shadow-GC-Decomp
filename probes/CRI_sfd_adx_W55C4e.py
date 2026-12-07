SCORE = ["fn_803EDD18"]
# Wave 55 (C4): the callback table reached through a pointer (retail keeps &hn->cbtab in r10).
OLD = ("    work->adxt = adxt;\n    hn->cb = &hn->cbtab;\n    work->sj = sj;\n"
       "    hn->cbtab.x00 = ((SfdAdxt *)adxt)->x0c;\n    hn->cbtab.fn[0] = fn_803EEB38;\n"
       "    hn->cbtab.fn[1] = fn_803EEB10;\n    hn->cbtab.fn[2] = fn_803EEAE8;\n"
       "    hn->cbtab.fn[3] = fn_803EEAC0;\n    hn->cbtab.fn[4] = fn_803EEA04;\n")
SETS = ("    cb->x00 = ((SfdAdxt *)adxt)->x0c;\n    cb->fn[0] = fn_803EEB38;\n    cb->fn[1] = fn_803EEB10;\n"
        "    cb->fn[2] = fn_803EEAE8;\n    cb->fn[3] = fn_803EEAC0;\n    cb->fn[4] = fn_803EEA04;\n")
SETS_H = SETS.replace("cb->", "hn->cb->")
INL = ("static inline void SfdAdxCbSet(SfdAdxHn *hn, void *adxt) {\n    SfdAdxCb *cb = &hn->cbtab;\n"
       "    hn->cb = cb;\n" + SETS + "}\n\n")
INL2 = ("static inline void SfdAdxCbSet(SfdAdxCb *cb, void *adxt) {\n" + SETS + "}\n\n")
A = "static inline SfdAdxWork *SfdAdxWorkSet("
D = "    SfdSj *sj;\n    s32 err;\n"
DC = "    SfdSj *sj;\n    s32 err;\n    SfdAdxCb *cb;\n"
ST = "    work->adxt = adxt;\n    work->sj = sj;\n"
REPL = {"base": []}
REPL["loc1"] = [(D, DC), (OLD, ST + "    cb = &hn->cbtab;\n    hn->cb = cb;\n" + SETS)]
REPL["loc2"] = [(D, DC), (OLD, ST + "    hn->cb = cb = &hn->cbtab;\n" + SETS)]
REPL["loc3"] = [(D, DC), (OLD, ST + "    cb = &hn->cbtab;\n" + SETS + "    hn->cb = cb;\n")]
REPL["loc4"] = [(D, DC), (OLD, "    cb = &hn->cbtab;\n" + ST + "    hn->cb = cb;\n" + SETS)]
REPL["blk"] = [(OLD, ST + "    {\n        SfdAdxCb *cb = &hn->cbtab;\n        hn->cb = cb;\n" + SETS.replace("    cb", "        cb") + "    }\n")]
REPL["hcb"] = [(OLD, ST + "    hn->cb = &hn->cbtab;\n" + SETS_H)]
REPL["inl"] = [(A, INL + A), (OLD, ST + "    SfdAdxCbSet(hn, adxt);\n")]
REPL["inl2"] = [(A, INL2 + A), (OLD, ST + "    hn->cb = &hn->cbtab;\n    SfdAdxCbSet(&hn->cbtab, adxt);\n")]
REPL["inl3"] = [(A, INL2 + A), (OLD, ST + "    hn->cb = &hn->cbtab;\n    SfdAdxCbSet(hn->cb, adxt);\n")]
