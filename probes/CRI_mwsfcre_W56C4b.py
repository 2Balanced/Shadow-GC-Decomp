SCORE = ["fn_80404038"]
src = open("src/CRI/mwsfcre.c", encoding="utf-8").read().replace("\r\n", "\n")
def fn(name):
    i0 = src.index(name)
    return src[i0:src.index("\n}\n", i0) + 3]
MH = "static inline void *mwsfcre_Malloc(MwPly *ply, Sint32 size) {\n    void *p;\n"
FH = "static inline void mwsfcre_FreeAll(MwPly *ply) {\n    Sint32 i;\n    Sint32 idx;\n    void *p;\n"
C = "        p = w->malloc(w->mobj, size);\n"
Q = "        void *q = w->malloc(w->mobj, size);\n        p = q;\n"
REPL = {"base": []}
opts = {
 "ms": (MH, MH + "    size = (Sint32)size;\n"),
 "mp": (MH, MH + "    ply = (MwPly *)ply;\n"),
 "fp": (FH, FH + "    ply = (MwPly *)ply;\n"),
 "q": (C, Q),
}
import itertools
keys = list(opts)
for r in range(1, len(keys) + 1):
    for combo in itertools.combinations(keys, r):
        REPL["_".join(combo)] = [opts[k] for k in combo]
