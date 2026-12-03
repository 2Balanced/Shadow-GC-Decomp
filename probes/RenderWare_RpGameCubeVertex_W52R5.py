"""Wave 52 (R5): fn_80465CDC - the index as an inline's parameter that the inline writes to."""
SCORE = ["fn_80465CDC"]
OLDF = """static inline void RenumberIndices(u16 *dst, const u16 *src, const s32 *remap, u32 numIndices) {
    u32 j;
    for (j = 0; j < numIndices; j++) {
        u16 index = *src;
        u32 below = 0;
        u16 k;
        if (remap[index] != -1) {
            index = remap[index];
        }
        for (k = 0; k < index; k++) {
            if (remap[k] != -1) {
                below++;
            }
        }
        src++;
        *dst = index - below;
        dst++;
    }
}
"""
ONE = """static inline u16 RenumberIndex(const s32 *remap, u16 index) {
    u32 below = 0;
    u16 k;
    if (remap[index] != -1) {
        index = remap[index];
    }
    for (k = 0; k < index; k++) {
        if (remap[k] != -1) {
            below++;
        }
    }
    return index - below;
}

"""
REMAP = """static inline u16 RemapIndex(const s32 *remap, u16 index) {
    if (remap[index] != -1) {
        index = remap[index];
    }
    return index;
}

"""
B = {
 "one": ONE + OLDF.replace("""        u16 index = *src;
        u32 below = 0;
        u16 k;
        if (remap[index] != -1) {
            index = remap[index];
        }
        for (k = 0; k < index; k++) {
            if (remap[k] != -1) {
                below++;
            }
        }
        src++;
        *dst = index - below;
""", """        *dst = RenumberIndex(remap, *src);
        src++;
"""),
 "onepp": ONE + OLDF.replace("""        u16 index = *src;
        u32 below = 0;
        u16 k;
        if (remap[index] != -1) {
            index = remap[index];
        }
        for (k = 0; k < index; k++) {
            if (remap[k] != -1) {
                below++;
            }
        }
        src++;
        *dst = index - below;
        dst++;
""", """        *dst++ = RenumberIndex(remap, *src++);
"""),
 "remap": REMAP + OLDF.replace("""        u16 index = *src;
        u32 below = 0;
        u16 k;
        if (remap[index] != -1) {
            index = remap[index];
        }
""", """        u16 index = RemapIndex(remap, *src);
        u32 below = 0;
        u16 k;
"""),
}
REPL = {k: [(OLDF, v)] for k, v in B.items()}
