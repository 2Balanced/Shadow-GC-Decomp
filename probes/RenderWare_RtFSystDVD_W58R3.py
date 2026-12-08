"""Wave 58 (R3): fn_8047AC10: the -32 ahead of the dead adde in the first scheduling pass
(no dead copy of the buffer size for its load to free in cycle 0)."""
SCORE = ["fn_8047AC10"]
A = """            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;

            bytes = DVDFileBufferSize(file);
            if (end < bytes + offset) {
                bytes = end - offset;
            }
"""
V = {
    "direct": """            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;

            bytes = file->bufferSize;
            if (end < bytes + offset) {
                bytes = end - offset;
            }
""",
    "direct_first": """            s32 end;
            s32 offset;

            bytes = file->bufferSize;
            end = (file->length + 31) & ~31;
            offset = file->position - fileMisalign;
            if (end < bytes + offset) {
                bytes = end - offset;
            }
""",
    "getter_first": """            s32 end;
            s32 offset;

            bytes = DVDFileBufferSize(file);
            end = (file->length + 31) & ~31;
            offset = file->position - fileMisalign;
            if (end < bytes + offset) {
                bytes = end - offset;
            }
""",
    "getter_mid": """            s32 end = (file->length + 31) & ~31;
            s32 offset;

            bytes = DVDFileBufferSize(file);
            offset = file->position - fileMisalign;
            if (end < bytes + offset) {
                bytes = end - offset;
            }
""",
}
REPL = {k: [(A, v)] for k, v in V.items()}
