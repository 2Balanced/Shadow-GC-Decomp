"""Wave 44 (w5): fn_8049572C: the 16-bit case indexed by x like the 4-bit case (the compiler
derives the walking pointer and the tile counter; retail's unused r23 would be the row pointer,
its `mr` merged away), and the 32-bit case's source address as a local (retail: offset r5, row
offset r6, address r7 - a declared variable's place between them)."""
import itertools
SCORE = ["fn_8049572C"]
C16 = """        RwInt32 tilesPerRow;
        RwInt32 y;
        RwInt32 rowBase;
        RwInt32 lineOffset;
        RwInt32 x;
        RwInt32 srcRow;
        u8 *line;
        RwInt32 tile;
        tilesPerRow = ((width + 3) & ~3) >> 2;
        for (y = 0, srcRow = 0; y < height; y++) {
            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
            x = 0;
            tile = 0;
            for (; x < width; x += 4) {
                memcpy(dst + ((((rowBase + tile) << 4) + lineOffset) << 1), line, 8);
                line += 8;
                tile++;
            }
            srcRow += stride;
        }
"""
D = {"t": "        RwInt32 tilesPerRow;\n", "y": "        RwInt32 y;\n", "r": "        RwInt32 rowBase;\n", "o": "        RwInt32 lineOffset;\n",
     "x": "        RwInt32 x;\n", "s": "        RwInt32 srcRow;\n", "l": "        u8 *line;\n", "k": "        RwInt32 tile;\n"}
def c16(order, body):
    return "".join(D[c] for c in order) + "        tilesPerRow = ((width + 3) & ~3) >> 2;\n        for (y = 0, srcRow = 0; y < height; y++) {\n" + body + "            srcRow += stride;\n        }\n"
B = {
 "idx": """            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
            for (x = 0; x < width; x += 4) {
                memcpy(dst + ((((rowBase + (x >> 2)) << 4) + lineOffset) << 1), line + (x << 1), 8);
            }
""",
 "idxt": """            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
            x = 0;
            tile = 0;
            for (; x < width; x += 4) {
                memcpy(dst + ((((rowBase + tile) << 4) + lineOffset) << 1), line + (x << 1), 8);
                tile++;
            }
""",
 "idxl": """            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
            for (x = 0; x < width; x += 4) {
                memcpy(dst + ((((rowBase + (x >> 2)) << 4) + lineOffset) << 1), line, 8);
                line += 8;
            }
""",
}
REPL = {}
for bk, bv in B.items():
    for o in ("tyroxslk", "tyroxlks", "styrolxk", "tyroxlsk", "tyrolxks", "tylroxks", "tyrosxlk", "ltyroxks"):
        oo = o if "tile" in bv else o.replace("k", "")
        REPL["%s_%s" % (bk, oo)] = [(C16, c16(oo, bv))]
