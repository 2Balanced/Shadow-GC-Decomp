"""Wave 47 (r2): fn_8049572C's 32-bit row set-up statement orders."""
import itertools
SCORE = ["fn_8049572C"]
OLD = """            offset = 0;
            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
            tileOffset = 0;
"""
S = {"o": "            offset = 0;\n", "r": "            rowBase = tilesPerRow * (y >> 2);\n", "l": "            lineOffset = (y & 3) << 2;\n",
     "n": "            line = src + srcRow;\n", "t": "            tileOffset = 0;\n"}
REPL = {"".join(p): [(OLD, "".join(S[c] for c in p))] for p in itertools.permutations("orlnt")}
