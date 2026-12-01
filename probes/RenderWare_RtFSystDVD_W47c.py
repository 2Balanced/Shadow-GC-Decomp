"""Wave 47 (r3): fn_8047AC10: more zero-code neighbours for the position's high word."""
import itertools
SCORE = ["fn_8047AC10"]
ANCH = "u32 fn_8047AC10(RtFile *file, void *buffer, u32 size) {"
HLP = """static inline s32 DVDFileOffset(RtFile *file, s32 misalign) { return file->position - misalign; }
static inline s64 DVDFilePosition(RtFile *file) { return file->position; }
static inline s64 DVDFileLength(RtFile *file) { return file->length; }
static inline RwBool DVDFileAligned(s32 a, s32 b, s32 n) { return a == 0 && b == 0 && n >= 32; }
static inline s32 DVDFileRoundUp(s64 n) { return (n + 31) & ~31; }

"""
M = {
 "off": ("            s32 offset = file->position - fileMisalign;\n", "            s32 offset = DVDFileOffset(file, fileMisalign);\n"),
 "offpos": ("            s32 offset = file->position - fileMisalign;\n", "            s32 offset = DVDFilePosition(file) - fileMisalign;\n"),
 "endlen": ("            s32 end = (file->length + 31) & ~31;\n", "            s32 end = (DVDFileLength(file) + 31) & ~31;\n"),
 "round": ("            s32 end = (file->length + 31) & ~31;\n", "            s32 end = DVDFileRoundUp(file->length);\n"),
 "al": ("        if (bufferMisalign == 0 && fileMisalign == 0 && remaining >= 32) {\n", "        if (DVDFileAligned(bufferMisalign, fileMisalign, remaining)) {\n"),
 "tpos": ("        if (file->position < 0 || !(file->position < file->length)) {\n", "        if (DVDFilePosition(file) < 0 || !(DVDFilePosition(file) < file->length)) {\n"),
 "tpos1": ("        if (file->position < 0 || !(file->position < file->length)) {\n", "        if (DVDFilePosition(file) < 0 || !(file->position < file->length)) {\n"),
 "tlen": ("        if (file->position < 0 || !(file->position < file->length)) {\n", "        if (file->position < 0 || !(file->position < DVDFileLength(file))) {\n"),
}
REPL = {}
keys = list(M)
for n in (1, 2):
    for combo in itertools.combinations(keys, n):
        if sum(k in ("off", "offpos") for k in combo) > 1 or sum(k in ("endlen", "round") for k in combo) > 1 or sum(k.startswith("t") for k in combo) > 1: continue
        REPL["+".join(combo)] = [(ANCH, HLP + ANCH)] + [M[k] for k in combo]
