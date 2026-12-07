"""Wave 54 (R2): fn_8044F9E4 (with d1's end sum), SkinNumGeometryArrays' locals: retail colours the
unrolled loop's remainder before the counter."""
SCORE = ["fn_8044F9E4"]
L0 = "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(instData + headerSize) + listsSize;\n"
L1 = "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(instData + headerSize + listsSize);\n"
NG0 = """static inline u32 SkinNumGeometryArrays(R2Geometry *geometry) {
    u32 flags = geometry->flags;
    u32 n = 1;

    if (flags & 0x10) {
        n++;
    }
    if (flags & 8) {
        n++;
    }
    if (flags & 0x84) {
        s32 count = geometry->numTexCoordSets;
        s32 i;

        for (i = 0; i < count; i++) {
            n++;
        }
    }
    return n;
}
"""
def ng(top, blk, flagsfirst=True):
    s = NG0.replace("    u32 flags = geometry->flags;\n    u32 n = 1;\n", top).replace("        s32 count = geometry->numTexCoordSets;\n        s32 i;\n\n", blk)
    return s
V = {
 "itop": ng("    u32 flags = geometry->flags;\n    u32 n = 1;\n    s32 i;\n", "        s32 count = geometry->numTexCoordSets;\n\n"),
 "itop0": ng("    s32 i;\n    u32 flags = geometry->flags;\n    u32 n = 1;\n", "        s32 count = geometry->numTexCoordSets;\n\n"),
 "ctop": ng("    u32 flags = geometry->flags;\n    u32 n = 1;\n    s32 count;\n    s32 i;\n", "        count = geometry->numTexCoordSets;\n\n"),
 "ctop2": ng("    u32 flags = geometry->flags;\n    u32 n = 1;\n    s32 i;\n    s32 count;\n", "        count = geometry->numTexCoordSets;\n\n"),
 "ctop3": ng("    s32 i;\n    s32 count;\n    u32 flags = geometry->flags;\n    u32 n = 1;\n", "        count = geometry->numTexCoordSets;\n\n"),
 "nflags": ng("    u32 n = 1;\n    u32 flags = geometry->flags;\n", "        s32 count = geometry->numTexCoordSets;\n        s32 i;\n\n"),
}
REPL = {"base": [(L0, L1)]}
for k, v in V.items():
    REPL[k] = [(L0, L1), (NG0, v)]
