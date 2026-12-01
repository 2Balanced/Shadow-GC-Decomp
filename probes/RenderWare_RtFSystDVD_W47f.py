"""Wave 47 (r3): fn_8047AC10 on off+round: the offset kept apart from the argument register (retail's
`mr r6,r4`) through its type, a cast at the call, or the callee's parameter type."""
import itertools
SCORE = ["fn_8047AC10", "fn_8047A978"]
ANCH = "u32 fn_8047AC10(RtFile *file, void *buffer, u32 size) {"
HLP = """static inline s32 DVDFileOffset(RtFile *file, s32 misalign) { return file->position - misalign; }
static inline s32 DVDFileRoundUp(s64 n) { return (n + 31) & ~31; }

"""
BASE = [(ANCH, HLP + ANCH),
        ("            s32 offset = file->position - fileMisalign;\n", "            OFFT offset = DVDFileOffset(file, fileMisalign);\n"),
        ("            s32 end = (file->length + 31) & ~31;\n", "            s32 end = DVDFileRoundUp(file->length);\n")]
CALL = "            if (fn_8047A978(file, file->buffer, count, offset, file->field_0x18) > 0) {\n"
CALLS = {"plain": CALL, "u32c": CALL.replace(", offset,", ", (u32)offset,"), "s32c": CALL.replace(", offset,", ", (s32)offset,")}
DEF = "s32 fn_8047A978(RtFile *file, void *buffer, s32 size, s32 offset, s32 async) {"
REPL = {}
for t in ("s32", "u32", "int", "RwInt32", "s64"):
    for ck, c in CALLS.items():
        for dk in ("s32", "u32"):
            r = [(a, b.replace("OFFT", t)) for a, b in BASE] + [(CALL, c)]
            if dk == "u32":
                r.append((DEF, DEF.replace("s32 offset", "u32 offset")))
            REPL["%s_%s_%s" % (t, ck, dk)] = r
