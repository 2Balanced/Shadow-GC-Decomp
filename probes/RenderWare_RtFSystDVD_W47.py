"""Wave 47 (r3): fn_8047AC10: the position's high word (node v51, degree 30, pushed at 27) needs to be
coloured ahead of the test's zero to take r0 as retail; inline getters and wrappers in the loop
test and the refill add coalesced neighbours (no code) to raise its degree."""
import itertools
SCORE = ["fn_8047AC10"]
ANCH = "u32 fn_8047AC10(RtFile *file, void *buffer, u32 size) {"
HLP = """static inline s32 DVDFileBufferSize(RtFile *file) { return file->bufferSize; }
static inline s32 DVDFileEnd(RtFile *file) { return (file->length + 31) & ~31; }
static inline s32 DVDFileValid(RtFile *file) { return file->bufferValid; }
static inline s32 DVDFileAsync(RtFile *file) { return file->field_0x18; }
static inline s32 DVDFileReadAt(RtFile *file, void *dst, s32 count, s32 offset) { return fn_8047A978(file, dst, count, offset, file->field_0x18); }
static inline u8 *DVDFileBuffer(RtFile *file) { return file->buffer; }

"""
M = {
 "size": ("            s32 count = file->bufferSize;\n", "            s32 count = DVDFileBufferSize(file);\n"),
 "end": ("            s32 end = (file->length + 31) & ~31;\n", "            s32 end = DVDFileEnd(file);\n"),
 "valid": ("        } else if (file->bufferValid == 1) {\n", "        } else if (DVDFileValid(file) == 1) {\n"),
 "async": ("        } else if (file->field_0x18) {\n", "        } else if (DVDFileAsync(file)) {\n"),
 "read": ("            if (fn_8047A978(file, file->buffer, count, offset, file->field_0x18) > 0) {\n", "            if (DVDFileReadAt(file, file->buffer, count, offset) > 0) {\n"),
 "buf": ("            if (fn_8047A978(file, file->buffer, count, offset, file->field_0x18) > 0) {\n", "            if (fn_8047A978(file, DVDFileBuffer(file), count, offset, file->field_0x18) > 0) {\n"),
}
REPL = {}
keys = list(M)
for n in (1, 2, 3):
    for combo in itertools.combinations(keys, n):
        if "read" in combo and "buf" in combo: continue
        REPL["+".join(combo)] = [(ANCH, HLP + ANCH)] + [M[k] for k in combo]
