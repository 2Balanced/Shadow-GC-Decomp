"""Wave 44 (w5): fn_8049572C, 32-bit case: the order of the row's four set-up statements (and the
tile offset's), retail: li offset, mullw rowBase, add line, rlwinm lineOffset."""
import itertools
SCORE = ["fn_8049572C"]
OLD = "            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n            tileOffset = 0;\n"
S = {"o": "            offset = 0;\n", "r": "            rowBase = tilesPerRow * (y >> 2);\n", "l": "            lineOffset = (y & 3) << 2;\n",
     "n": "            line = src + srcRow;\n", "t": "            tileOffset = 0;\n"}
REPL = {}
for p in itertools.permutations("orlnt"):
    if "".join(p) != "orlnt":
        REPL["".join(p)] = [(OLD, "".join(S[c] for c in p))]
