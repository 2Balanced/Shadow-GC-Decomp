"""Wave 44 (w5): fn_8049572C, 32-bit case: the source pixel indexed by x (retail's `li r5,0` stands
where the 4-bit case has the counter the compiler derives from x >> 1, so r5 is a derived counter
too, not a variable of the source)."""
import itertools
SCORE = ["fn_8049572C"]
OLD = """        RwInt32 offset;
        RwInt32 srcRow;
        u16 *from;
        RwInt32 tilesPerRow;
        RwInt32 y;
        u8 *line;
        RwInt32 rowBase;
        RwInt32 lineOffset;
        RwInt32 x;
        RwInt32 tileOffset;
        RwInt32 at;
        tilesPerRow = ((width + 3) & ~3) >> 2;
        for (y = 0, srcRow = 0; y < height; y++) {
            offset = 0;
            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
            tileOffset = 0;
            for (x = 0; x < width; x++) {
                if ((x & 3) == 0) tileOffset = (rowBase + (x >> 2)) << 4;
                at = (tileOffset << 2) + ((lineOffset + (x & 3)) << 1);
                from = (u16 *)(line + offset);
                *(u16 *)(dst + at) = from[0];
                *(u16 *)(dst + (at + 0x20)) = from[1];
                offset += 4;
            }
"""
REST = "        RwInt32 tilesPerRow;\n        RwInt32 y;\n        u8 *line;\n        RwInt32 rowBase;\n        RwInt32 lineOffset;\n        RwInt32 x;\n        RwInt32 tileOffset;\n        RwInt32 at;\n"
def new(head, init, use):
    return head + REST + """        tilesPerRow = ((width + 3) & ~3) >> 2;
        for (y = 0, srcRow = 0; y < height; y++) {
""" + init + """            tileOffset = 0;
            for (x = 0; x < width; x++) {
                if ((x & 3) == 0) tileOffset = (rowBase + (x >> 2)) << 4;
                at = (tileOffset << 2) + ((lineOffset + (x & 3)) << 1);
""" + use + "            }\n"
I = {"rln": "            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n",
     "rnl": "            rowBase = tilesPerRow * (y >> 2);\n            line = src + srcRow;\n            lineOffset = (y & 3) << 2;\n",
     "lrn": "            lineOffset = (y & 3) << 2;\n            rowBase = tilesPerRow * (y >> 2);\n            line = src + srcRow;\n"}
U = {"from4": "                from = (u16 *)(line + x * 4);\n                *(u16 *)(dst + at) = from[0];\n                *(u16 *)(dst + (at + 0x20)) = from[1];\n",
     "fromsh": "                from = (u16 *)(line + (x << 2));\n                *(u16 *)(dst + at) = from[0];\n                *(u16 *)(dst + (at + 0x20)) = from[1];\n",
     "from2": "                from = &((u16 *)line)[x * 2];\n                *(u16 *)(dst + at) = from[0];\n                *(u16 *)(dst + (at + 0x20)) = from[1];\n",
     "direct": "                *(u16 *)(dst + at) = *(u16 *)(line + x * 4);\n                *(u16 *)(dst + (at + 0x20)) = *(u16 *)(line + x * 4 + 2);\n",
     "direct2": "                *(u16 *)(dst + at) = ((u16 *)line)[x * 2];\n                *(u16 *)(dst + (at + 0x20)) = ((u16 *)line)[x * 2 + 1];\n"}
H = {"sf": "        RwInt32 srcRow;\n        u16 *from;\n", "fs": "        u16 *from;\n        RwInt32 srcRow;\n"}
REPL = {}
for ik, iv in I.items():
    for uk, uv in U.items():
        for hk, hv in H.items():
            if "direct" in uk:
                if hk == "fs":
                    continue
                hv = "        RwInt32 srcRow;\n"
            REPL["%s_%s_%s" % (ik, uk, hk)] = [(OLD, new(hv, iv, uv))]
