"""Wave 47 (r2): fn_8049572C's 32-bit row set-up (li offset first)."""
SCORE = ["fn_8049572C"]
OLD = """            offset = 0;
            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
            tileOffset = 0;
"""
LO = {"a": "(y & 3) << 2", "b": "(y << 2) & 12", "c": "(y & 3) * 4", "d": "(y << 2) & 0xC", "e": "y * 4 & 12"}
RB = {"a": "tilesPerRow * (y >> 2)", "b": "(y >> 2) * tilesPerRow"}
REPL = {}
for lk, lo in LO.items():
    for rk, rb in RB.items():
        for tk, t in (("t", "            tileOffset = 0;\n"), ("n", "")):
            new = OLD.replace("(y & 3) << 2", lo).replace("tilesPerRow * (y >> 2)", rb).replace("            tileOffset = 0;\n", t)
            REPL[lk + rk + tk] = [(OLD, new)]
