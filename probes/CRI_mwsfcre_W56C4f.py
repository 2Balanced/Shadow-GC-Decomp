SCORE = ["MWSFCRE_DestroySfd", "fn_80404038"]
exec(open("probes/CRI_mwsfcre_W56C4c.py").read().split("REPL = {")[0].replace('SCORE = [', 'SCORE0 = ['))
OLDF = """static inline void mwsfcre_FreeAll(MwPly *ply) {
    Sint32 i;
    Sint32 idx;
    void *p;
    for (i = 0; i < 32; i++) {
        idx = 31 - i;
        p = ply->alloc[idx];
        if (p != NULL) {
            if (ply->wkBuf == NULL) {
                MwsfdWork *w = fn_80406EB0();
                w->free(w->mobj, p);
            }
            ply->nAlloc--;
            ply->alloc[idx] = NULL;
        }
    }
}"""
FREE = """static inline void mwsfcre_Free(MwPly *ply, void *p) {
    if (ply->wkBuf == NULL) {
        MwsfdWork *w = fn_80406EB0();
        w->free(w->mobj, p);
    }
}
"""
FREEW = """static inline void mwsfcre_Free(MwPly *ply, void *p) {
    p = (void *)p;
    if (ply->wkBuf == NULL) {
        MwsfdWork *w = fn_80406EB0();
        w->free(w->mobj, p);
    }
}
"""
F1 = FREE + OLDF.replace("""            if (ply->wkBuf == NULL) {
                MwsfdWork *w = fn_80406EB0();
                w->free(w->mobj, p);
            }
""", "            mwsfcre_Free(ply, p);\n")
F6 = FREEW + OLDF.replace("""            if (ply->wkBuf == NULL) {
                MwsfdWork *w = fn_80406EB0();
                w->free(w->mobj, p);
            }
""", "            mwsfcre_Free(ply, p);\n")
IDX = """static inline void mwsfcre_FreeIdx(MwPly *ply, Sint32 idx) {
    void *p = ply->alloc[idx];
    if (p != NULL) {
        if (ply->wkBuf == NULL) {
            MwsfdWork *w = fn_80406EB0();
            w->free(w->mobj, p);
        }
        ply->nAlloc--;
        ply->alloc[idx] = NULL;
    }
}

static inline void mwsfcre_FreeAll(MwPly *ply) {
    Sint32 i;
    for (i = 0; i < 32; i++) {
        mwsfcre_FreeIdx(ply, 31 - i);
    }
}"""
IDX2 = IDX.replace("""static inline void mwsfcre_FreeIdx(MwPly *ply, Sint32 idx) {
    void *p""", """static inline void mwsfcre_FreeIdx(MwPly *ply, Sint32 idx) {
    void *p;
    idx = (Sint32)idx;
    p""")
F4 = """static inline void mwsfcre_FreeAll(MwPly *ply) {
    Sint32 i;
    for (i = 0; i < 32; i++) {
        Sint32 idx = 31 - i;
        void *p = ply->alloc[idx];
        if (p != NULL) {
            if (ply->wkBuf == NULL) {
                MwsfdWork *w = fn_80406EB0();
                w->free(w->mobj, p);
            }
            ply->nAlloc--;
            ply->alloc[idx] = NULL;
        }
    }
}"""
F7 = OLDF.replace("    for (i = 0; i < 32; i++) {", "    i = 0;\n    while (i < 32) {").replace("""            ply->alloc[idx] = NULL;
        }
    }""", """            ply->alloc[idx] = NULL;
        }
        i++;
    }""")
FS = {"f0": None, "f1": F1, "f6": F6, "fidx": IDX, "fidx2": IDX2, "f4": F4, "f7": F7}
MS = {"m0": [], "w2s0": [(OLDM, WK2 + M(BUMPI, SYS0))], "w1s0": [(OLDM, WK1 + M(BUMPI, SYS0))]}
REPL = {}
for mn, mr in MS.items():
    for fn_, f in FS.items():
        REPL[mn + "_" + fn_] = mr + ([(OLDF, f)] if f else [])
