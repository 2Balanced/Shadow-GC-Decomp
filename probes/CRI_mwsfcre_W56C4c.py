SCORE = ["fn_80404038", "fn_8040543C", "fn_8040629C", "mwPlyCreateSofdec", "MWSFCRE_DestroySfd", "MWSFCRE_ResetSfdHn", "MWSFCRE_SetSupplySj", "mwPlyCalcWorkCprmSfd", "fn_804066B8"]
OLDM = """static inline void *mwsfcre_Malloc(MwPly *ply, Sint32 size) {
    void *p;
    if (ply->nAlloc >= 32) {
        fn_804030F8("E2053001 MWSFD_Malloc: cnt over.");
        return NULL;
    }
    if (size < 0) {
        return NULL;
    }
    if (ply->wkBuf != NULL) {
        if (ply->wkUsed + size > ply->wkSize) {
            p = NULL;
        } else {
            p = ply->wkPtr;
            ply->wkPtr += size;
            ply->wkUsed += size;
        }
    } else {
        MwsfdWork *w = fn_80406EB0();
        p = w->malloc(w->mobj, size);
    }
    if (p != NULL) {
        ply->alloc[ply->nAlloc] = p;
        ply->nAlloc++;
    }
    return p;
}"""
WK1 = """static inline void *mwsfcre_WkAlloc(MwPly *ply, Sint32 size) {
    void *p;
    if (ply->wkUsed + size > ply->wkSize) {
        return NULL;
    }
    p = ply->wkPtr;
    ply->wkPtr += size;
    ply->wkUsed += size;
    return p;
}
"""
WK2 = """static inline void *mwsfcre_WkAlloc(MwPly *ply, Sint32 size) {
    void *p;
    if (ply->wkUsed + size > ply->wkSize) {
        p = NULL;
    } else {
        p = ply->wkPtr;
        ply->wkPtr += size;
        ply->wkUsed += size;
    }
    return p;
}
"""
SYS = """static inline void *mwsfcre_SysAlloc(Sint32 size) {
    MwsfdWork *w = fn_80406EB0();
    return w->malloc(w->mobj, size);
}
"""
SYSQ = """static inline void *mwsfcre_SysAlloc(Sint32 size) {
    MwsfdWork *w = fn_80406EB0();
    void *q = w->malloc(w->mobj, size);
    return q;
}
"""
def M(bump, sysv):
    return """static inline void *mwsfcre_Malloc(MwPly *ply, Sint32 size) {
    void *p;
    if (ply->nAlloc >= 32) {
        fn_804030F8("E2053001 MWSFD_Malloc: cnt over.");
        return NULL;
    }
    if (size < 0) {
        return NULL;
    }
    if (ply->wkBuf != NULL) {
%s
    } else {
%s
    }
    if (p != NULL) {
        ply->alloc[ply->nAlloc] = p;
        ply->nAlloc++;
    }
    return p;
}""" % (bump, sysv)
BUMP0 = """        if (ply->wkUsed + size > ply->wkSize) {
            p = NULL;
        } else {
            p = ply->wkPtr;
            ply->wkPtr += size;
            ply->wkUsed += size;
        }"""
BUMPI = "        p = mwsfcre_WkAlloc(ply, size);"
SYS0 = """        MwsfdWork *w = fn_80406EB0();
        p = w->malloc(w->mobj, size);"""
SYSQ0 = """        MwsfdWork *w = fn_80406EB0();
        void *q = w->malloc(w->mobj, size);
        p = q;"""
SYSI = "        p = mwsfcre_SysAlloc(size);"
REPL = {"base": []}
for bn, bump, pre_b in (("b0", BUMP0, ""), ("bw1", BUMPI, WK1), ("bw2", BUMPI, WK2)):
    for sn, sysv, pre_s in (("s0", SYS0, ""), ("sq", SYSQ0, ""), ("si", SYSI, SYS), ("siq", SYSI, SYSQ)):
        REPL[bn + "_" + sn] = [(OLDM, pre_b + pre_s + M(bump, sysv))]
