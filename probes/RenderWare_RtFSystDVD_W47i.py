"""Wave 47 (r3): fn_8047AC10: neighbours for the position's high word from inline functions that return
a pointer (the file, or a field's address), so the loaded value itself stays the count."""
SCORE = ["fn_8047AC10"]
ANCH = "u32 fn_8047AC10(RtFile *file, void *buffer, u32 size) {"
HLP = """static inline s32 *DVDFileBufferSizePtr(RtFile *file) { return &file->bufferSize; }
static inline RtFile *DVDFileSelf(RtFile *file) { return file; }
static inline s64 *DVDFileLengthPtr(RtFile *file) { return &file->length; }
static inline s64 *DVDFilePositionPtr(RtFile *file) { return &file->position; }

"""
C0 = "            s32 count = file->bufferSize;\n"
E0 = "            s32 end = (file->length + 31) & ~31;\n"
O0 = "            s32 offset = file->position - fileMisalign;\n"
M = {
 "cptr": (C0, "            s32 count = *DVDFileBufferSizePtr(file);\n"),
 "cself": (C0, "            s32 count = DVDFileSelf(file)->bufferSize;\n"),
 "eptr": (E0, "            s32 end = (*DVDFileLengthPtr(file) + 31) & ~31;\n"),
 "eself": (E0, "            s32 end = (DVDFileSelf(file)->length + 31) & ~31;\n"),
 "optr": (O0, "            s32 offset = *DVDFilePositionPtr(file) - fileMisalign;\n"),
 "oself": (O0, "            s32 offset = DVDFileSelf(file)->position - fileMisalign;\n"),
}
import itertools
REPL = {}
for n in (1, 2, 3):
    for combo in itertools.combinations(M, n):
        olds = [M[k][0] for k in combo]
        if len(set(olds)) < len(olds): continue
        REPL["+".join(combo)] = [(ANCH, HLP + ANCH)] + [M[k] for k in combo]
