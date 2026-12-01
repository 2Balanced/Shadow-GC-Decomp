"""Wave 47 (r3): fn_8047AC10: the refill's end and offset through inline helpers (6 rows): spellings
of the two helpers and the refill's declaration orders."""
import itertools
SCORE = ["fn_8047AC10"]
ANCH = "u32 fn_8047AC10(RtFile *file, void *buffer, u32 size) {"
OLD = """            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;
            s32 count = file->bufferSize;
"""
OFF = {
 "a": "static inline s32 DVDFileOffset(RtFile *file, s32 misalign) { return file->position - misalign; }\n",
 "b": "static inline s32 DVDFileOffset(RtFile *file, u32 misalign) { return file->position - misalign; }\n",
 "c": "static inline s32 DVDFileOffset(RtFile *file, s32 misalign) { s32 offset = file->position - misalign; return offset; }\n",
 "d": "static inline s32 DVDFileOffset(s64 position, s32 misalign) { return position - misalign; }\n",
 "e": "static inline s64 DVDFileOffset(RtFile *file, s32 misalign) { return file->position - misalign; }\n",
}
RND = {
 "a": "static inline s32 DVDFileRoundUp(s64 n) { return (n + 31) & ~31; }\n",
 "b": "static inline s32 DVDFileRoundUp(s32 n) { return (n + 31) & ~31; }\n",
 "c": "static inline s32 DVDFileRoundUp(RtFile *file) { return (file->length + 31) & ~31; }\n",
 "d": "static inline s64 DVDFileRoundUp(s64 n) { return (n + 31) & ~31; }\n",
}
E = {"a": "            s32 end = DVDFileRoundUp(file->length);\n", "b": "            s32 end = DVDFileRoundUp(file->length);\n",
     "c": "            s32 end = DVDFileRoundUp(file);\n", "d": "            s32 end = DVDFileRoundUp(file->length);\n"}
O = {"d": "            s32 offset = DVDFileOffset(file->position, fileMisalign);\n"}
C = "            s32 count = file->bufferSize;\n"
REPL = {}
for ok, o in OFF.items():
    for rk, r in RND.items():
        e = E[rk]
        off = O.get(ok, "            s32 offset = DVDFileOffset(file, fileMisalign);\n")
        for perm in itertools.permutations([e, off, C]):
            nm = "o%s_r%s_%s" % (ok, rk, "".join("eoc"[[e, off, C].index(p)] for p in perm))
            REPL[nm] = [(ANCH, o + r + "\n" + ANCH), (OLD, "".join(perm))]
