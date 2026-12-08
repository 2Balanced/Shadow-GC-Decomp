"""Wave 58 (R3): fn_8047AC10 on the copy-free bytes load: mask spellings (the high AND and its
li decide what fills cycles 3-4 of the first pass, and so where the offset's dead subfe goes)."""
SCORE = ["fn_8047AC10"]
A = """            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;

            bytes = DVDFileBufferSize(file);
"""
V = {
    "u": "(file->length + 31) & ~31u",
    "ul": "(file->length + 31) & ~31UL",
    "hex": "(file->length + 31) & 0xFFFFFFE0",
    "m32": "(file->length + 31) & -32",
    "ll": "(file->length + 31) & ~31LL",
    "ull": "(file->length + 31) & ~31ULL",
    "cast_s32": "(s32)(file->length + 31) & ~31",
    "u64": "(u64)(file->length + 31) & ~31",
    "plus31u": "(file->length + 31u) & ~31",
    "plus31ll": "(file->length + 31LL) & ~31",
    "div": "(file->length + 31) / 32 * 32",
    "shift": "(file->length + 31) >> 5 << 5",
}
REPL = {k: [(A, A.replace("(file->length + 31) & ~31", v).replace("DVDFileBufferSize(file)", "file->bufferSize"))] for k, v in V.items()}
