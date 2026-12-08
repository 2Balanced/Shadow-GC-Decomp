"""Wave 58 (R3): fn_8047AC10: the bytes load without a copy (the -32 then goes ahead of the dead
adde in pass 0) plus other ways to give the position's high word (v51) the two neighbours the
getter's copy gave it."""
SCORE = ["fn_8047AC10"]
A = """            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;

            bytes = DVDFileBufferSize(file);
            if (end < bytes + offset) {
                bytes = end - offset;
            }
"""
DIRECT = """            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;

            bytes = file->bufferSize;
            if (end < bytes + offset) {
                bytes = end - offset;
            }
"""
G = "static inline s32 DVDFileBufferSize(RtFile *file) { return file->bufferSize; }\n"
GV = G + "static inline s32 DVDFileBufferValid(RtFile *file) { return file->bufferValid; }\n"
GA = G + "static inline s32 DVDFileAsync(RtFile *file) { return file->field_0x18; }\n"
BV = "        } else if (file->bufferValid == 1) {\n"
AS = "        } else if (file->field_0x18) {\n            OSReport(\"Error: Unaligned"
V = {
    "tern": [(A, """            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;

            bytes = end < DVDFileBufferSize(file) + offset ? end - offset : DVDFileBufferSize(file);
""")],
    "direct_bv": [(A, DIRECT), (G, GV), (BV, "        } else if (DVDFileBufferValid(file) == 1) {\n")],
    "direct_as": [(A, DIRECT), (G, GA), (AS, "        } else if (DVDFileAsync(file)) {\n            OSReport(\"Error: Unaligned")],
    "direct_bv_as": [(A, DIRECT), (G, GV + "static inline s32 DVDFileAsync(RtFile *file) { return file->field_0x18; }\n"),
                     (BV, "        } else if (DVDFileBufferValid(file) == 1) {\n"),
                     (AS, "        } else if (DVDFileAsync(file)) {\n            OSReport(\"Error: Unaligned")],
    "getter_bv": [(G, GV), (BV, "        } else if (DVDFileBufferValid(file) == 1) {\n")],
}
REPL = V
