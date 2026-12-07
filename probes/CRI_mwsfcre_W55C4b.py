SCORE = ["fn_80404038"]
# Wave 55 (C4): kept call-result copies as extra neighbours of the handle (it must still have 29
# when pass 2 reaches it, so that the pool base is pushed first).
src = open("src/CRI/mwsfcre.c", encoding="utf-8").read().replace("\r\n", "\n")
i0 = src.index("static inline void *mwsfcre_Malloc(MwPly *ply, Sint32 size) {")
i1 = src.index("\n}\n", i0) + 3
M = src[i0:i1]
MQ = M.replace("mwsfcre_Malloc(", "mwsfcre_MallocQ(").replace("        p = w->malloc(w->mobj, size);\n", "        void *q = w->malloc(w->mobj, size);\n        p = q;\n")
MR = M.replace("mwsfcre_Malloc(", "mwsfcre_MallocQ(").replace("        MwsfdWork *w = fn_80406EB0();\n", "        MwsfdWork *w = mwsfcre_RP(fn_80406EB0());\n")
MQR = MQ.replace("        MwsfdWork *w = fn_80406EB0();\n", "        MwsfdWork *w = mwsfcre_RP(fn_80406EB0());\n")
RI = "static inline Sint32 mwsfcre_R(Sint32 r) {\n    return r;\n}\n\nstatic inline void *mwsfcre_RP(void *r) {\n    return r;\n}\n\n"
F0 = "Sint32 fn_80404038(MwPly *ply) {\n"
S1 = ("    Sint32 size = fn_80403E44(ply->cprm.f08, ply->cprm.f0C);\n", "    Sint32 size = mwsfcre_R(fn_80403E44(ply->cprm.f08, ply->cprm.f0C));\n")
S2 = ("    if (fn_804039A0(cprm) == 1) {\n", "    if (mwsfcre_R(fn_804039A0(cprm)) == 1) {\n")
CQ = [("    void *p = mwsfcre_Malloc(ply, size);\n", "    void *p = mwsfcre_MallocQ(ply, size);\n"), ("        p = mwsfcre_Malloc(ply, 0x20000);\n", "        p = mwsfcre_MallocQ(ply, 0x20000);\n")]
REPL = {"base": []}
for mk, mm in {"q": MQ, "r": MR, "qr": MQR}.items():
    for sk, ss in {"": [], "1": [S1], "2": [S2], "12": [S1, S2]}.items():
        REPL[mk + sk] = [(F0, RI + mm + "\n" + F0)] + CQ + ss
for sk, ss in {"1": [S1], "2": [S2], "12": [S1, S2]}.items():
    REPL["n" + sk] = [(F0, RI + F0)] + ss
