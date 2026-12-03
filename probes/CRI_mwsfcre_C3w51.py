import os
SCORE = ["fn_80404038"]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "mwsfcre.c"), newline="").read().replace("\r\n", "\n")
SIG = "Sint32 fn_80404038(MwPly *ply) {"
i = src.index(SIG); j = src.index("\n}\n", i) + 3
OLDF = src[i:j]
A1 = """    if (fn_804039A0(cprm) == 1) {
        p = mwsfcre_Malloc(ply, 0x20000);
        if (p == NULL) {
            fn_804030F8("E2053004: not enough work: ainfsj_buf");
            mwsfcre_FreeAll(ply);
            return -1;
        }
        ply->f180 = p;
        ply->f184 = 0x20000;
    } else {
        ply->f180 = NULL;
        ply->f184 = 0;
    }
    return 0;
"""
AINL = """static inline Sint32 mwsfcre_AllocAinfSj(MwPly *ply) {
    void *p;
    if (fn_804039A0(&ply->cprm) == 1) {
        p = mwsfcre_Malloc(ply, 0x20000);
        if (p == NULL) {
            fn_804030F8("E2053004: not enough work: ainfsj_buf");
            mwsfcre_FreeAll(ply);
            return -1;
        }
        ply->f180 = p;
        ply->f184 = 0x20000;
    } else {
        ply->f180 = NULL;
        ply->f184 = 0;
    }
    return 0;
}

"""
assert A1 in OLDF
REPL = {}
REPL["ainl"] = [(OLDF, AINL + OLDF.replace(A1, "    return mwsfcre_AllocAinfSj(ply);\n"))]
S1 = OLDF[OLDF.index("    MwsfdCrePrm *cprm"):OLDF.index(A1)]
SINL = "static inline Sint32 mwsfcre_AllocSfxWk(MwPly *ply) {\n" + S1.replace("    MwsfdCrePrm *cprm = &ply->cprm;\n", "") + "    return 0;\n}\n\n"
REPL["sinl"] = [(OLDF, SINL + AINL + SIG + "\n    if (mwsfcre_AllocSfxWk(ply) != 0) {\n        return -1;\n    }\n    return mwsfcre_AllocAinfSj(ply);\n}\n")]
REPL["sinl2"] = [(OLDF, SINL + AINL + SIG + "\n    if (mwsfcre_AllocSfxWk(ply) == -1) {\n        return -1;\n    }\n    if (mwsfcre_AllocAinfSj(ply) == -1) {\n        return -1;\n    }\n    return 0;\n}\n")]
REPL["sinl3"] = [(OLDF, SINL + SIG + S1.replace("    MwsfdCrePrm *cprm = &ply->cprm;\n", "").replace(S1, "") + "\n    MwsfdCrePrm *cprm = &ply->cprm;\n    void *p;\n    if (mwsfcre_AllocSfxWk(ply) != 0) {\n        return -1;\n    }\n" + A1 + "}\n")]
