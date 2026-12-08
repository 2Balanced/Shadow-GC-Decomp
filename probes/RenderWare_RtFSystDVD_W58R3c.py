"""Wave 58 (R3): fn_8047AC10 on the copy-free bytes load (the -32 goes ahead of the dead adde in
pass 0): helpers that may give the position's high word (v51) back its neighbours."""
import itertools
SCORE = ["fn_8047AC10"]
ANCH = "u32 fn_8047AC10(RtFile *file, void *buffer, u32 size) {"
HLP = """static inline s32 DVDFileOffset(RtFile *file, s32 misalign) { return file->position - misalign; }
static inline s64 DVDFilePosition(RtFile *file) { return file->position; }
static inline s64 DVDFileLength(RtFile *file) { return file->length; }
static inline RwBool DVDFileAligned(s32 a, s32 b, s32 n) { return a == 0 && b == 0 && n >= 32; }
static inline s32 DVDFileRoundUp(s64 n) { return (n + 31) & ~31; }
static inline RtFile *DVDFileSelf(RtFile *file) { return file; }
static inline s64 *DVDFilePositionPtr(RtFile *file) { return &file->position; }
static inline s64 *DVDFileLengthPtr(RtFile *file) { return &file->length; }

"""
B0 = "            bytes = DVDFileBufferSize(file);\n"
BD = "            bytes = file->bufferSize;\n"
E0 = "            s32 end = (file->length + 31) & ~31;\n"
O0 = "            s32 offset = file->position - fileMisalign;\n"
T0 = "        if (file->position < 0 || !(file->position < file->length)) {\n"
A0 = "        if (bufferMisalign == 0 && fileMisalign == 0 && remaining >= 32) {\n"
M = {
 "off": (O0, "            s32 offset = DVDFileOffset(file, fileMisalign);\n"),
 "offpos": (O0, "            s32 offset = DVDFilePosition(file) - fileMisalign;\n"),
 "optr": (O0, "            s32 offset = *DVDFilePositionPtr(file) - fileMisalign;\n"),
 "oself": (O0, "            s32 offset = DVDFileSelf(file)->position - fileMisalign;\n"),
 "endlen": (E0, "            s32 end = (DVDFileLength(file) + 31) & ~31;\n"),
 "round": (E0, "            s32 end = DVDFileRoundUp(file->length);\n"),
 "eptr": (E0, "            s32 end = (*DVDFileLengthPtr(file) + 31) & ~31;\n"),
 "eself": (E0, "            s32 end = (DVDFileSelf(file)->length + 31) & ~31;\n"),
 "al": (A0, "        if (DVDFileAligned(bufferMisalign, fileMisalign, remaining)) {\n"),
 "tpos": (T0, "        if (DVDFilePosition(file) < 0 || !(DVDFilePosition(file) < file->length)) {\n"),
 "tpos1": (T0, "        if (DVDFilePosition(file) < 0 || !(file->position < file->length)) {\n"),
 "tlen": (T0, "        if (file->position < 0 || !(file->position < DVDFileLength(file))) {\n"),
}
REPL = {}
for n in (1, 2):
    for combo in itertools.combinations(M, n):
        olds = [M[k][0] for k in combo]
        if len(set(olds)) < len(olds): continue
        REPL["+".join(combo)] = [(ANCH, HLP + ANCH), (B0, BD)] + [M[k] for k in combo]
