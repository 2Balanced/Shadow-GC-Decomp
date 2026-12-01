"""Wave 47 (r3): fn_8047AC10: the refill's count through an inline getter (fixes the loop test's
registers, adds `mr r5,r9`): getter spellings and the refill's declaration orders."""
import itertools
SCORE = ["fn_8047AC10"]
ANCH = "u32 fn_8047AC10(RtFile *file, void *buffer, u32 size) {"
OLD = """            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;
            s32 count = file->bufferSize;
"""
GET = {
 "s32": "static inline s32 DVDFileBufferSize(RtFile *file) { return file->bufferSize; }\n\n",
 "int": "static inline int DVDFileBufferSize(RtFile *file) { return file->bufferSize; }\n\n",
 "u32": "static inline u32 DVDFileBufferSize(RtFile *file) { return file->bufferSize; }\n\n",
 "loc": "static inline s32 DVDFileBufferSize(RtFile *file) { s32 n = file->bufferSize; return n; }\n\n",
}
E = "            s32 end = (file->length + 31) & ~31;\n"
O = "            s32 offset = file->position - fileMisalign;\n"
C = "            s32 count = DVDFileBufferSize(file);\n"
REPL = {}
for gk, g in GET.items():
    for perm in itertools.permutations([E, O, C]):
        nm = gk + "_" + "".join("eoc"[[E, O, C].index(p)] for p in perm)
        REPL[nm] = [(ANCH, g + ANCH), (OLD, "".join(perm))]
    # split: declared first, assigned in order
    REPL[gk + "_split"] = [(ANCH, g + ANCH), (OLD, "            s32 end;\n            s32 offset;\n            s32 count;\n\n            end = (file->length + 31) & ~31;\n            offset = file->position - fileMisalign;\n            count = DVDFileBufferSize(file);\n")]
    REPL[gk + "_split2"] = [(ANCH, g + ANCH), (OLD, "            s32 count;\n            s32 end = (file->length + 31) & ~31;\n            s32 offset = file->position - fileMisalign;\n\n            count = DVDFileBufferSize(file);\n")]
