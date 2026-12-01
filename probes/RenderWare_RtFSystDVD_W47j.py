"""Wave 47 (r3): fn_8047AC10: the count getter (W47 'size') with the count in the function-scope
`bytes`, and getter return types."""
SCORE = ["fn_8047AC10"]
ANCH = "u32 fn_8047AC10(RtFile *file, void *buffer, u32 size) {"
OLD = """            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;
            s32 count = file->bufferSize;

            if (end < count + offset) {
                count = end - offset;
            }
            if (fn_8047A978(file, file->buffer, count, offset, file->field_0x18) > 0) {
"""
REPL = {}
for gt in ("s32", "u32", "int"):
    g = "static inline %s DVDFileBufferSize(RtFile *file) { return file->bufferSize; }\n\n" % gt
    REPL[gt + "_bytes"] = [(ANCH, g + ANCH), (OLD, OLD.replace("            s32 count = file->bufferSize;\n", "").replace("count", "bytes").replace("\n\n            if", "\n\n            bytes = DVDFileBufferSize(file);\n            if"))]
    REPL[gt + "_bytes_plain"] = [(OLD, OLD.replace("            s32 count = file->bufferSize;\n", "").replace("count", "bytes").replace("\n\n            if", "\n\n            bytes = file->bufferSize;\n            if"))]
    REPL[gt + "_cast"] = [(ANCH, g + ANCH), (OLD, OLD.replace("s32 count = file->bufferSize;", "s32 count = (s32)DVDFileBufferSize(file);"))]
