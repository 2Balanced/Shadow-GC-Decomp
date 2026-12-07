SCORE = ["fn_80404038"]
# Wave 55 (C4): longer copy chains for the allocator's call result.
src = open("src/CRI/mwsfcre.c", encoding="utf-8").read().replace("\r\n", "\n")
def fn(name):
    i0 = src.index(name)
    return src[i0:src.index("\n}\n", i0) + 3]
M = fn("static inline void *mwsfcre_Malloc(MwPly *ply, Sint32 size) {")
C = "        p = w->malloc(w->mobj, size);\n"
V = {
 "q2": "        void *q = w->malloc(w->mobj, size);\n        void *q2 = q;\n        p = q2;\n",
 "qb": "        void *q;\n        {\n            void *q2 = w->malloc(w->mobj, size);\n            q = q2;\n        }\n        p = q;\n",
 "qr": "        void *q = mwsfcre_RP(w->malloc(w->mobj, size));\n        p = q;\n",
 "qc": "        void *q = (void *)(char *)w->malloc(w->mobj, size);\n        p = q;\n",
}
RI = "static inline void *mwsfcre_RP(void *r) {\n    return r;\n}\n\n"
F0 = "Sint32 fn_80404038(MwPly *ply) {\n"
i0 = src.index(F0); BODY = src[i0:src.index("\n}\n", i0) + 3]
B = BODY.replace("mwsfcre_Malloc(", "mwsfcre_MallocQ(")
REPL = {"base": []}
for k, v in V.items():
    REPL[k] = [(BODY, RI + M.replace("mwsfcre_Malloc(", "mwsfcre_MallocQ(").replace(C, v) + "\n" + B)]
