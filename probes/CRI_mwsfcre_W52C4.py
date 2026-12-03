SCORE = ["fn_80404038"]
OLD = open("src/CRI/mwsfcre.c", encoding="utf-8").read().replace("\r\n", "\n")
ANCH = "Sint32 fn_80404038(MwPly *ply) {\n"
_s = OLD.index(ANCH)
_e = OLD.index("\n}\n", _s) + 3
F0 = OLD[_s:_e]
REPL = {}
REPL["base"] = []
B1 = F0.replace(ANCH, "static inline Sint32 mwsfcre_AllocSfxWk(MwPly *ply) {\n")
REPL["w1"] = [(F0, B1 + "\n" + ANCH + "    return mwsfcre_AllocSfxWk(ply);\n}\n")]
B2 = F0.replace(ANCH, "static inline Sint32 mwsfcre_AllocSfxWk(void *hn) {\n    MwPly *ply = hn;\n")
REPL["w2"] = [(F0, B2 + "\n" + ANCH + "    return mwsfcre_AllocSfxWk(ply);\n}\n")]
B3 = F0.replace(ANCH, "static inline Sint32 mwsfcre_AllocSfxWk(MwPly *ply) {\n    ply = (MwPly *)ply;\n")
REPL["w3"] = [(F0, B3 + "\n" + ANCH + "    return mwsfcre_AllocSfxWk(ply);\n}\n")]
INL = "static inline MwPly *mwsfcre_PlyOf(MwPly *hn) {\n    MwPly *p = hn;\n    return p;\n}\n\n"
F1 = F0.replace(ANCH, "Sint32 fn_80404038(MwPly *hn) {\n    MwPly *ply = mwsfcre_PlyOf(hn);\n")
REPL["q1"] = [(F0, INL + F1)]
F2 = F0.replace(ANCH, "Sint32 fn_80404038(MwPly *hn) {\n    MwPly *ply;\n").replace("    MwsfdCrePrm *cprm = &ply->cprm;\n    Sint32 size = fn_80403E44(ply->cprm.f08, ply->cprm.f0C);\n    void *p = mwsfcre_Malloc(ply, size);\n", "    MwsfdCrePrm *cprm;\n    Sint32 size;\n    void *p;\n    ply = mwsfcre_PlyOf(hn);\n    cprm = &ply->cprm;\n    size = fn_80403E44(ply->cprm.f08, ply->cprm.f0C);\n    p = mwsfcre_Malloc(ply, size);\n")
REPL["q2"] = [(F0, INL + F2)]
F3 = F2.replace("    MwPly *ply;\n    MwsfdCrePrm *cprm;\n    Sint32 size;\n    void *p;\n", "    MwsfdCrePrm *cprm;\n    Sint32 size;\n    void *p;\n    MwPly *ply;\n")
REPL["q3"] = [(F0, INL + F3)]
