"""Wave 45 (w1), RpUVAnim fn_80453E24: the presence mask's loop in an inline function that steps
its pointer parameter (an inlined callee that writes its parameter keeps its steps unfolded)."""
SCORE = ["fn_80453E24"]
OLD = """    for (i = 0; i < 8; i++) {
        if (slots[2 + i] != 0) {
            mask |= 1 << i;
            size += 0x20;
        }
    }
"""
ANCH = "/* Chunk 0x135 stream write:"
H = {
 "a": ("""static inline u32 UVAnimSlotMask(u32 *slot, u32 *mask) {
    u32 size = 4;
    u32 i;

    for (i = 0; i < 8; i++, slot++) {
        if (*slot != 0) {
            *mask |= 1 << i;
            size += 0x20;
        }
    }
    return size;
}

""", "    size = UVAnimSlotMask(slots + 2, &mask);\n"),
 "b": ("""static inline u32 UVAnimSlotMask(u32 *slot, u32 *mask) {
    u32 size = 4;
    u32 i;

    for (i = 0; i < 8; i++) {
        if (*slot != 0) {
            *mask |= 1 << i;
            size += 0x20;
        }
        slot++;
    }
    return size;
}

""", "    size = UVAnimSlotMask(slots + 2, &mask);\n"),
 "c": ("""static inline void UVAnimSlotMask(u32 *slot, u32 *mask, u32 *size) {
    u32 i;

    for (i = 0; i < 8; i++, slot++) {
        if (*slot != 0) {
            *mask |= 1 << i;
            *size += 0x20;
        }
    }
}

""", "    UVAnimSlotMask(slots + 2, &mask, &size);\n"),
 "d": ("""static inline void UVAnimSlotMask(u32 *slot, u32 *mask, u32 *size) {
    u32 i;

    for (i = 0; i < 8; i++) {
        if (*slot++ != 0) {
            *mask |= 1 << i;
            *size += 0x20;
        }
    }
}

""", "    UVAnimSlotMask(slots + 2, &mask, &size);\n"),
}
REPL = {}
for k, (h, call) in H.items():
    r = [(ANCH, h + ANCH), (OLD, call)]
    REPL[k] = r
REPL["inplace"] = [(OLD, """    {
        u32 *slot = slots + 2;
        for (i = 0; i < 8; i++, slot++) {
            if (*slot != 0) {
                mask |= 1 << i;
                size += 0x20;
            }
        }
    }
""")]
