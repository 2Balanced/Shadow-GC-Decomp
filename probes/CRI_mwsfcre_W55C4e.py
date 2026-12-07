SCORE = ["fn_80404038"]
# Wave 55 (C4): fn_804039A0's result kept in a variable (multi-defined) as extra coalesced
# neighbours of the handle, on top of the allocator's q copy.
src = open("src/CRI/mwsfcre.c", encoding="utf-8").read().replace("\r\n", "\n")
def fn(name):
    i0 = src.index(name)
    return src[i0:src.index("\n}\n", i0) + 3]
M = fn("static inline void *mwsfcre_Malloc(MwPly *ply, Sint32 size) {")
MQ = M.replace("mwsfcre_Malloc(", "mwsfcre_MallocQ(").replace("        p = w->malloc(w->mobj, size);\n", "        void *q = w->malloc(w->mobj, size);\n        p = q;\n")
F0 = "Sint32 fn_80404038(MwPly *ply) {\n"
i0 = src.index(F0); BODY = src[i0:src.index("\n}\n", i0) + 3]
B = BODY.replace("mwsfcre_Malloc(", "mwsfcre_MallocQ(")
T = "    if (fn_804039A0(cprm) == 1) {\n"
REPL = {"base": []}
REPL["s1"] = [(BODY, MQ + "\n" + B.replace(T, "    if ((size = fn_804039A0(cprm)) == 1) {\n"))]
REPL["s2"] = [(BODY, MQ + "\n" + B.replace(T, "    size = fn_804039A0(cprm);\n    if (size == 1) {\n"))]
REPL["s3"] = [(BODY, MQ + "\n" + B.replace(T, "    {\n        Sint32 r = fn_804039A0(cprm);\n        size = r;\n    }\n    if (size == 1) {\n"))]
REPL["s4"] = [(BODY, MQ + "\n" + B.replace("    Sint32 size = fn_80403E44(ply->cprm.f08, ply->cprm.f0C);\n", "    Sint32 size;\n    {\n        Sint32 r = fn_80403E44(ply->cprm.f08, ply->cprm.f0C);\n        size = r;\n    }\n"))]
REPL["s5"] = [(BODY, MQ + "\n" + B.replace(T, "    p = (void *)fn_804039A0(cprm);\n    if ((Sint32)p == 1) {\n"))]
