import itertools
SCORE = ["fn_80404038", "fn_8040543C", "fn_8040629C", "mwPlyCreateSofdec", "MWSFCRE_DestroySfd"]
exec(open("probes/CRI_mwsfcre_W56C4f.py").read().split("FS = {")[0].replace('SCORE = [', 'SCORE0 = ['))
DECL = {"i": "    Sint32 i;\n", "idx": "    Sint32 idx;\n", "p": "    void *p;\n"}
HEAD = "static inline void mwsfcre_FreeAll(MwPly *ply) {\n    Sint32 i;\n    Sint32 idx;\n    void *p;\n"
FS = {}
for order in itertools.permutations(["i", "idx", "p"]):
    h = "static inline void mwsfcre_FreeAll(MwPly *ply) {\n" + "".join(DECL[x] for x in order)
    FS["f6" + "".join(x[0:2] for x in order)] = F6.replace(HEAD, h)
FS["fidx"] = IDX
FS["fidxw"] = IDX.replace("""    void *p = ply->alloc[idx];
    if (p != NULL) {""", """    void *p = ply->alloc[idx];
    if (p != NULL) {
        p = (void *)p;""")
FS["f6b"] = FREEW + OLDF.replace("""            if (ply->wkBuf == NULL) {
                MwsfdWork *w = fn_80406EB0();
                w->free(w->mobj, p);
            }
            ply->nAlloc--;
            ply->alloc[idx] = NULL;""", """            mwsfcre_Free(ply, p);
            ply->alloc[idx] = NULL;
            ply->nAlloc--;""")
MS = {"m0": [], "w2s0": [(OLDM, WK2 + M(BUMPI, SYS0))]}
REPL = {}
for mn, mr in MS.items():
    for fn_, f in FS.items():
        REPL[mn + "_" + fn_] = mr + [(OLDF, f)]
