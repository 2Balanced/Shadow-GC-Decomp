SCORE = ["fn_80404038", "fn_8040543C", "fn_8040629C", "mwPlyCreateSofdec"]
exec(open("probes/CRI_mwsfcre_W56C4c.py").read().split("REPL = {")[0].replace('SCORE = [', 'SCORE0 = ['))
WK3 = """static inline void *mwsfcre_WkAlloc(MwPly *ply, Sint32 size) {
    void *p;
    if (ply->wkUsed + size <= ply->wkSize) {
        p = ply->wkPtr;
        ply->wkPtr += size;
        ply->wkUsed += size;
        return p;
    }
    return NULL;
}
"""
WK4 = """static inline void *mwsfcre_WkAlloc(MwPly *ply, Sint32 size) {
    void *p = NULL;
    if (ply->wkUsed + size <= ply->wkSize) {
        p = ply->wkPtr;
        ply->wkPtr += size;
        ply->wkUsed += size;
    }
    return p;
}
"""
WK5 = """static inline void *mwsfcre_WkAlloc(MwPly *ply, Sint32 size) {
    char *p;
    if (ply->wkUsed + size > ply->wkSize) {
        return NULL;
    }
    p = ply->wkPtr;
    ply->wkPtr = p + size;
    ply->wkUsed += size;
    return p;
}
"""
WK6 = """static inline void *mwsfcre_WkAlloc(MwPly *ply, Sint32 size) {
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
SYSR = """static inline void *mwsfcre_SysAlloc(Sint32 size) {
    MwsfdWork *w = fn_80406EB0();
    void *p = w->malloc(w->mobj, size);
    if (p == NULL) {
        return NULL;
    }
    return p;
}
"""
REPL = {"base": []}
for bn, pre_b in (("w1", WK1), ("w2", WK2), ("w3", WK3), ("w4", WK4), ("w5", WK5)):
    for sn, sysv, pre_s in (("s0", SYS0, ""), ("sq", SYSQ0, ""), ("si", SYSI, SYS)):
        REPL[bn + "_" + sn] = [(OLDM, pre_b + pre_s + M(BUMPI, sysv))]
# ternary dispatch
REPL["tern"] = [(OLDM, WK1 + SYS + """static inline void *mwsfcre_Malloc(MwPly *ply, Sint32 size) {
    void *p;
    if (ply->nAlloc >= 32) {
        fn_804030F8("E2053001 MWSFD_Malloc: cnt over.");
        return NULL;
    }
    if (size < 0) {
        return NULL;
    }
    p = (ply->wkBuf != NULL) ? mwsfcre_WkAlloc(ply, size) : mwsfcre_SysAlloc(size);
    if (p != NULL) {
        ply->alloc[ply->nAlloc] = p;
        ply->nAlloc++;
    }
    return p;
}""")]
