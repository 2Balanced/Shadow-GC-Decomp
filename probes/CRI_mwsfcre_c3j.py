NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
a = src.index("static inline Sint32 mwsfcre_SetFrmBufs(")
b = src.index(NL + "}" + NL, a) + 3
OLD = src[a:b]
MALLOC_IDX = """        for (i = 0; i < nfrm; i++) {
            bufs[i] = mwsfcre_Malloc(ply, size);
            if (bufs[i] == NULL) {
                ret = -1;
            }
        }"""
MALLOC_PTR = """        for (i = 0; i < nfrm; i++) {
            *p = mwsfcre_Malloc(ply, size);
            if (*p == NULL) {
                ret = -1;
            }
            p++;
        }"""
V = {}
V["p1"] = OLD.replace("MwPly *ply, MwsfdCrePrm *cprm, void **bufs", "MwPly *ply, void **bufs, MwsfdCrePrm *cprm")
V["p2"] = OLD.replace(MALLOC_IDX, "        void **p = bufs;" + NL + MALLOC_PTR)
V["p3"] = OLD.replace(MALLOC_IDX, "        p = bufs;" + NL + MALLOC_PTR).replace("    Sint32 i;" + NL, "    Sint32 i;" + NL + "    void **p;" + NL)
V["p4"] = OLD.replace(MALLOC_IDX, "        p = bufs;" + NL + MALLOC_PTR).replace("    Sint32 ret = 0;" + NL, "    void **p;" + NL + "    Sint32 ret = 0;" + NL)
V["p5"] = OLD.replace(MALLOC_IDX, MALLOC_PTR.replace("for (i = 0;", "for (p = bufs, i = 0;")).replace("    Sint32 i;" + NL, "    Sint32 i;" + NL + "    void **p;" + NL)
V["p6"] = OLD.replace(MALLOC_IDX, MALLOC_PTR.replace("for (i = 0;", "for (p = bufs, i = 0;")).replace("    Sint32 ret = 0;" + NL, "    void **p;" + NL + "    Sint32 ret = 0;" + NL)
V["p7"] = OLD.replace(MALLOC_IDX, """        for (i = 0; i < nfrm; i++) {
            void *q = mwsfcre_Malloc(ply, size);
            bufs[i] = q;
            if (bufs[i] == NULL) {
                ret = -1;
            }
        }""")
REPL = {k: [(OLD, v)] for k, v in V.items()}
SCORE = ["fn_8040543C"]
