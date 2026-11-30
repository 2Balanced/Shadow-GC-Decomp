"""Wave 44 (w5): fn_8049572C, 16-bit case: the row pointer copied into a walking pointer (retail's
unused r23 would be the row pointer, its copy merged into the `add`).
Keys: r rowBase, o lineOffset, x, s srcRow, n line, p walking pointer, k tile."""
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
"""
D = {"r": "        RwInt32 rowBase;\n", "o": "        RwInt32 lineOffset;\n", "x": "        RwInt32 x;\n", "s": "        RwInt32 srcRow;\n",
     "n": "        u8 *line;\n", "k": "        RwInt32 tile;\n", "p": "        u8 *from;\n"}
HEAD = "        RwInt32 tilesPerRow;\n        RwInt32 y;\n"
BODY = """        tilesPerRow = ((width + 3) & ~3) >> 2;
        for (y = 0, srcRow = 0; y < height; y++) {
            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
INIT            for (; x < width; x += 4) {
                memcpy(dst + ((((rowBase + tile) << 4) + lineOffset) << 1), from, 8);
                from += 8;
                tile++;
            }
"""
INITS = {"a": "            from = line;\n            x = 0;\n            tile = 0;\n", "b": "            x = 0;\n            from = line;\n            tile = 0;\n",
         "c": "            x = 0;\n            tile = 0;\n            from = line;\n"}
REPL = {}
for o in ("roxnpks", "roxspnk", "roxsnpk", "roxnpsk", "roxpnks", "roxnkps", "sroxnpk", "roxnspk", "roxnksp", "roxknps"):
    for ik, iv in INITS.items():
        REPL["%s_%s" % (o, ik)] = [(C16, HEAD + "".join(D[c] for c in o) + BODY.replace("INIT", iv))]
