# Wave 42: RwStreamOpen (fn_80481368): the types of the inlined initialiser's parameters and of
# RwStreamOpen's own (a copy of another type counts as a local of its own).
INL = "static inline RwStream *StreamInitialize(RwStream *stream, RwBool rwOwned, s32 type, s32 accessType,"
OPEN = "RwStream *fn_80481368(s32 type, s32 accessType, const void *data) {"
ENUMS = ("typedef enum R6StreamType { R6STREAMNA, R6STREAMFILE, R6STREAMFILENAME, R6STREAMMEMORY, R6STREAMCUSTOM } R6StreamType;\n"
         "typedef enum R6StreamAccess { R6STREAMACCESSNA, R6STREAMREAD, R6STREAMWRITE, R6STREAMAPPEND } R6StreamAccess;\n\n")
ANCH = "/* _rwStreamInitialize, which retail only has inlined into RwStreamOpen. */"
TYPES = {"s": "s32", "u": "u32", "e": None}
REPL = {}
for it in "sue":
    for ia in "sue":
        for ot in "sue":
            for oa in "sue":
                def ty(k, kind):
                    if k != "e":
                        return TYPES[k]
                    return "R6StreamType" if kind == "t" else "R6StreamAccess"
                inl = "static inline RwStream *StreamInitialize(RwStream *stream, RwBool rwOwned, %s type, %s accessType," % (ty(it, "t"), ty(ia, "a"))
                opn = "RwStream *fn_80481368(%s type, %s accessType, const void *data) {" % (ty(ot, "t"), ty(oa, "a"))
                rep = [(ANCH, ENUMS + ANCH), (INL, inl), (OPEN, opn)]
                REPL["i%s%s_o%s%s" % (it, ia, ot, oa)] = rep
SCORE = ["fn_80481368"]
