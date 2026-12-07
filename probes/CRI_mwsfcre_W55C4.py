SCORE = ["fn_80404038"]
# Wave 55 (C4): the handle as a back-end temporary (colsim wants it numbered above the pool base).
A = "Sint32 fn_80404038(MwPly *ply) {\n    MwsfdCrePrm *cprm = &ply->cprm;\n"
REPL = {"base": []}
REPL["c1"] = [(A, "Sint32 fn_80404038(MwPly *hn) {\n    MwPly *ply = hn ? hn : hn;\n    MwsfdCrePrm *cprm = &ply->cprm;\n")]
REPL["c2"] = [(A, "Sint32 fn_80404038(MwPly *hn) {\n    MwPly *ply = (hn != NULL) ? hn : NULL;\n    MwsfdCrePrm *cprm = &ply->cprm;\n")]
REPL["c3"] = [(A, "Sint32 fn_80404038(MwPly *ply) {\n    MwsfdCrePrm *cprm;\n    ply = ply ? ply : ply;\n    cprm = &ply->cprm;\n")]
REPL["c4"] = [(A, "static inline MwPly *mwsfcre_Hn(MwPly *hn) {\n    return hn ? hn : hn;\n}\n\nSint32 fn_80404038(MwPly *hn) {\n    MwPly *ply = mwsfcre_Hn(hn);\n    MwsfdCrePrm *cprm = &ply->cprm;\n")]
REPL["c5"] = [(A, "Sint32 fn_80404038(MwPly *hn) {\n    MwPly *ply = (MwPly *)((Sint32)hn + 0);\n    MwsfdCrePrm *cprm = &ply->cprm;\n")]
REPL["c6"] = [(A, "Sint32 fn_80404038(MwPly *hn) {\n    MwPly *ply = &hn[0];\n    MwsfdCrePrm *cprm = &ply->cprm;\n")]
