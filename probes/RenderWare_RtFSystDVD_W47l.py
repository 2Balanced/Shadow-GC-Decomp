"""Wave 47 (r3): fn_8047AC10 on W47j s32_bytes: the refill's three assignments in every order, with
their declarations split, and with the end and offset declared at loop or function scope."""
import itertools
SCORE = ["fn_8047AC10"]
ANCH = "u32 fn_8047AC10(RtFile *file, void *buffer, u32 size) {"
G = "static inline s32 DVDFileBufferSize(RtFile *file) { return file->bufferSize; }\n\n"
OLD = """            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;
            s32 count = file->bufferSize;

            if (end < count + offset) {
                count = end - offset;
            }
            if (fn_8047A978(file, file->buffer, count, offset, file->field_0x18) > 0) {
"""
TAIL = """
            if (end < bytes + offset) {
                bytes = end - offset;
            }
            if (fn_8047A978(file, file->buffer, bytes, offset, file->field_0x18) > 0) {
"""
A = {"e": "            end = (file->length + 31) & ~31;\n", "o": "            offset = file->position - fileMisalign;\n", "b": "            bytes = DVDFileBufferSize(file);\n"}
REPL = {}
for perm in itertools.permutations("eob"):
    body = "".join(A[c] for c in perm)
    for dk, d in (("eo", "            s32 end;\n            s32 offset;\n\n"), ("oe", "            s32 offset;\n            s32 end;\n\n")):
        REPL["%s_%s" % ("".join(perm), dk)] = [(ANCH, G + ANCH), (OLD, d + body + TAIL)]
