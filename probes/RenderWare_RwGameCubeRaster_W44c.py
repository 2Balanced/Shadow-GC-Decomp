"""Wave 44 (w5): fn_8049572C: the 32-bit case's source address as a local of its own, declared
between the row offset and the tile count (retail: offset r5, row offset r6, address r7)."""
import itertools
SCORE = ["fn_8049572C"]
C32 = """        RwInt32 srcRow;
        RwInt32 offset;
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
                *(u16 *)(dst + at) = *(u16 *)(line + offset);
                *(u16 *)(dst + (at + 0x20)) = *(u16 *)(line + offset + 2);
                offset += 4;
            }
            srcRow += stride;
        }
"""
REST = ["        RwInt32 tilesPerRow;\n", "        RwInt32 y;\n", "        u8 *line;\n", "        RwInt32 rowBase;\n", "        RwInt32 lineOffset;\n",
        "        RwInt32 x;\n", "        RwInt32 tileOffset;\n", "        RwInt32 at;\n"]
H = {"s": "        RwInt32 srcRow;\n", "o": "        RwInt32 offset;\n", "f": "        u16 *from;\n"}
def c32(head, init, pos=None):
    b = "".join(H[c] for c in head) + "".join(REST)
    body = """        tilesPerRow = ((width + 3) & ~3) >> 2;
        for (y = 0, srcRow = 0; y < height; y++) {
""" + init + """            tileOffset = 0;
            for (x = 0; x < width; x++) {
                if ((x & 3) == 0) tileOffset = (rowBase + (x >> 2)) << 4;
                at = (tileOffset << 2) + ((lineOffset + (x & 3)) << 1);
                from = (u16 *)(line + offset);
                *(u16 *)(dst + at) = from[0];
                *(u16 *)(dst + (at + 0x20)) = from[1];
                offset += 4;
            }
            srcRow += stride;
        }
"""
    return b + body
I = {"a": "            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n",
     "b": "            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            line = src + srcRow;\n            lineOffset = (y & 3) << 2;\n",
     "c": "            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n            offset = 0;\n"}
REPL = {}
for head in itertools.permutations("sof"):
    for ik, iv in I.items():
        REPL["".join(head) + "_" + ik] = [(C32, c32(head, iv))]
