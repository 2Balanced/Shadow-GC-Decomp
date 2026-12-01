"""Wave 47 (r3): fn_8047AC10: the refill's offset in a variable with more than one definition (the
copy's `bytes`, or a function-scope offset), so the subtraction stays a node of its own."""
SCORE = ["fn_8047AC10"]
ANCH = "u32 fn_8047AC10(RtFile *file, void *buffer, u32 size) {"
HLP = """static inline s32 DVDFileOffset(RtFile *file, s32 misalign) { return file->position - misalign; }
static inline s32 DVDFileRoundUp(s64 n) { return (n + 31) & ~31; }

"""
OLD = """            s32 end = (file->length + 31) & ~31;
            s32 offset = file->position - fileMisalign;
            s32 count = file->bufferSize;

            if (end < count + offset) {
                count = end - offset;
            }
            if (fn_8047A978(file, file->buffer, count, offset, file->field_0x18) > 0) {
"""
REPL = {}
for ek, e in (("e0", "(file->length + 31) & ~31"), ("e1", "DVDFileRoundUp(file->length)")):
    for ok, o in (("o0", "file->position - fileMisalign"), ("o1", "DVDFileOffset(file, fileMisalign)")):
        for vk in ("bytes",):
            new = OLD.replace("            s32 offset = file->position - fileMisalign;\n", "").replace("offset", vk)
            new = new.replace("            s32 end = (file->length + 31) & ~31;\n", "            s32 end = %s;\n" % e)
            for pk, pos in (("a", 0), ("b", 1), ("c", 2)):
                lines = new.split("\n")
                lines.insert(pos, "            %s = %s;" % (vk, o))
                REPL["%s_%s_%s" % (ek, ok, pk)] = [(ANCH, HLP + ANCH), (OLD, "\n".join(lines))]
