"""Wave 44 (w5): fn_8049572C, 16-bit case: every order of its six later declarations (the tile
count and y stay first), for the body as it stands and for the one indexed like the 4-bit case.
Keys (no two differ only by case): r rowBase, o lineOffset, x, s srcRow, n line, k tile."""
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
"""
D = {"r": "        RwInt32 rowBase;\n", "o": "        RwInt32 lineOffset;\n", "x": "        RwInt32 x;\n", "s": "        RwInt32 srcRow;\n",
     "n": "        u8 *line;\n", "k": "        RwInt32 tile;\n"}
HEAD = "        RwInt32 tilesPerRow;\n        RwInt32 y;\n"
REPL = {}
for p in itertools.permutations("roxsnk"):
    if "".join(p) == "roxsnk":
        continue
    REPL["".join(p)] = [(C16, HEAD + "".join(D[c] for c in p) + "        tilesPerRow = ((width + 3) & ~3) >> 2;\n")]
