SCORE = ["fn_80404038"]
# Wave 55 (C4): more kept copies for the handle: the work getters of the free loop and of the
# allocator kept in block variables of their own.
src = open("src/CRI/mwsfcre.c", encoding="utf-8").read().replace("\r\n", "\n")
def fn(name):
    i0 = src.index(name)
    return src[i0:src.index("\n}\n", i0) + 3]
M = fn("static inline void *mwsfcre_Malloc(MwPly *ply, Sint32 size) {")
FA = fn("static inline void mwsfcre_FreeAll(MwPly *ply) {")
MQ = M.replace("mwsfcre_Malloc(", "mwsfcre_MallocQ(").replace("        p = w->malloc(w->mobj, size);\n", "        void *q = w->malloc(w->mobj, size);\n        p = q;\n")
MQW = MQ.replace("        MwsfdWork *w = fn_80406EB0();\n        void *q", "        MwsfdWork *w0 = fn_80406EB0();\n        MwsfdWork *w = w0;\n        void *q")
FW = FA.replace("mwsfcre_FreeAll(", "mwsfcre_FreeAllQ(").replace("                MwsfdWork *w = fn_80406EB0();\n", "                MwsfdWork *w0 = fn_80406EB0();\n                MwsfdWork *w = w0;\n")
FW2 = FA.replace("mwsfcre_FreeAll(", "mwsfcre_FreeAllQ(").replace("            p = ply->alloc[idx];\n", "            p = ply->alloc[idx];\n").replace("        p = ply->alloc[idx];\n", "        void *q = ply->alloc[idx];\n        p = q;\n")
F0 = "Sint32 fn_80404038(MwPly *ply) {\n"
i0 = src.index(F0); BODY = src[i0:src.index("\n}\n", i0) + 3]
def body(m, f):
    b = BODY
    if m: b = b.replace("mwsfcre_Malloc(", "mwsfcre_MallocQ(")
    if f: b = b.replace("mwsfcre_FreeAll(", "mwsfcre_FreeAllQ(")
    return b
REPL = {"base": []}
REPL["qf"] = [(BODY, MQ + "\n" + FW + "\n" + body(1, 1))]
REPL["qwf"] = [(BODY, MQW + "\n" + FW + "\n" + body(1, 1))]
REPL["qw"] = [(BODY, MQW + "\n" + body(1, 0))]
REPL["qf2"] = [(BODY, MQ + "\n" + FW2 + "\n" + body(1, 1))]
