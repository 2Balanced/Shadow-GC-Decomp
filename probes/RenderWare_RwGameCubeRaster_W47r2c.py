"""Wave 47 (r2): fn_8049572C's 32-bit case: which of its locals live at function scope."""
import itertools
SCORE = ["fn_8049572C"]
C32 = """    case 32: {
        RwInt32 offset;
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
"""
TOP = "    RwInt32 tile;\n    RwInt32 srcRow;\n    u8 *line;\n\n    switch (depth) {\n    case 4: {"
DL = ["        RwInt32 offset;\n", "        RwInt32 srcRow;\n", "        u16 *from;\n", "        RwInt32 tilesPerRow;\n", "        RwInt32 y;\n", "        u8 *line;\n", "        RwInt32 rowBase;\n", "        RwInt32 lineOffset;\n", "        RwInt32 x;\n", "        RwInt32 tileOffset;\n", "        RwInt32 at;\n"]
REPL = {}
for mask in range(1, 1 << 11):
    moved = [d for i, d in enumerate(DL) if mask >> i & 1]
    if "        RwInt32 srcRow;\n" in moved or "        u8 *line;\n" in moved:
        extra = [d for d in moved if d not in ("        RwInt32 srcRow;\n", "        u8 *line;\n")]
    else:
        extra = moved
    c32 = C32
    for d in moved:
        c32 = c32.replace(d, "")
    for where in ("a", "b"):
        if where == "a":
            top = TOP.replace("\n    switch", "".join(d[4:] for d in extra) + "\n    switch")
        else:
            top = "".join(d[4:] for d in extra) + TOP
        REPL["%s%04x" % (where, mask)] = [(TOP, top), (C32, c32)]
