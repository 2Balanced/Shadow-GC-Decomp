"""Wave 57 (R3): fn_8047AC10: the rounded end's high word kept alive through a 64-bit consumer
(a carry-writing op the graph builder keeps), so the dead adde interferes with the -32."""
SCORE = ["fn_8047AC10"]
A = """            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;

            bytes = DVDFileBufferSize(file);
            if (end < bytes + offset) {
                bytes = end - offset;
            }
"""
V = {
    "s64end_sub64": """            s64 end = (file->length + 31) & ~31;
            s64 offset = file->position - fileMisalign;

            bytes = DVDFileBufferSize(file);
            if ((s32)end < bytes + (s32)offset) {
                bytes = end - offset;
            }
""",
    "s64end_sub32": """            s64 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;

            bytes = DVDFileBufferSize(file);
            if ((s32)end < bytes + offset) {
                bytes = end - offset;
            }
""",
    "s64end_cmp64": """            s64 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;

            bytes = DVDFileBufferSize(file);
            if (end < bytes + offset) {
                bytes = end - offset;
            }
""",
    "s64end_u32off": """            s64 end = (file->length + 31) & ~31;
            u32 offset = file->position - fileMisalign;

            bytes = DVDFileBufferSize(file);
            if ((s32)end < bytes + (s32)offset) {
                bytes = end - offset;
            }
""",
    "s64both_avail": """            s64 end = (file->length + 31) & ~31;
            s64 offset = file->position - fileMisalign;

            bytes = DVDFileBufferSize(file);
            if ((s32)end < bytes + (s32)offset) {
                bytes = (s32)(end - offset);
            }
""",
    "s64end_trunc_local": """            s64 end64 = (file->length + 31) & ~31;
            s32 end = end64;
            s32 offset = file->position - fileMisalign;

            bytes = DVDFileBufferSize(file);
            if (end < bytes + offset) {
                bytes = end64 - offset;
            }
""",
}
REPL = {k: [(A, v)] for k, v in V.items()}
