SCORE = ["fn_80404038"]
# Wave 55 (C4): kept copies into the allocator's merged result p (each expansion one more
# neighbour of the handle): the call result (q, wave 50) and the bump pointer through block vars.
src = open("src/CRI/mwsfcre.c", encoding="utf-8").read().replace("\r\n", "\n")
def fn(name):
    i0 = src.index(name)
    return src[i0:src.index("\n}\n", i0) + 3]
M = fn("static inline void *mwsfcre_Malloc(MwPly *ply, Sint32 size) {")
MQ = M.replace("mwsfcre_Malloc(", "mwsfcre_MallocQ(").replace("        p = w->malloc(w->mobj, size);\n", "        void *q = w->malloc(w->mobj, size);\n        p = q;\n")
K1 = ("            p = ply->wkPtr;\n", "            char *r = ply->wkPtr;\n            p = r;\n")
K2 = ("                p = NULL;\n", "                void *z = NULL;\n                p = z;\n")
F0 = "Sint32 fn_80404038(MwPly *ply) {\n"
i0 = src.index(F0); BODY = src[i0:src.index("\n}\n", i0) + 3]
B = BODY.replace("mwsfcre_Malloc(", "mwsfcre_MallocQ(")
REPL = {"base": []}
REPL["k1"] = [(BODY, MQ.replace(*K1) + "\n" + B)]
REPL["k2"] = [(BODY, MQ.replace(*K2) + "\n" + B)]
REPL["k12"] = [(BODY, MQ.replace(*K1).replace(*K2) + "\n" + B)]
