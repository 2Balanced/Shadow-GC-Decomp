"""Wave 47 (r2): fn_8049572C's 16-bit case: srcRow r26 (alloctrace: coloured before the case's other locals)."""
import itertools
SCORE = ["fn_8049572C"]
SIG = "void fn_8049572C(u8 *dst, u8 *src, RwInt32 width, RwInt32 height, RwInt32 depth, RwInt32 stride) {\n    switch (depth) {\n"
C16 = """    case 16: {
        RwInt32 tilesPerRow;
        RwInt32 y;
        RwInt32 rowBase;
        RwInt32 lineOffset;
        RwInt32 x;
        RwInt32 srcRow;
        u8 *line;
        RwInt32 tile;
        tilesPerRow = ((width + 3) & ~3) >> 2;"""
D = {"s": "RwInt32 srcRow;", "l": "u8 *line;", "k": "RwInt32 tile;", "x": "RwInt32 x;", "y": "RwInt32 y;", "t": "RwInt32 tilesPerRow;", "r": "RwInt32 rowBase;", "o": "RwInt32 lineOffset;"}
REPL = {}
for n in range(1, 4):
    for combo in itertools.permutations("slkx", n):
        top = "".join("    %s\n" % D[c] for c in combo)
        c16 = C16
        for c in combo:
            c16 = c16.replace("        %s\n" % D[c], "")
        REPL["".join(combo)] = [(SIG, SIG.replace("    switch", top + "\n    switch")), (C16, c16)]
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
BASE = REPL["ksl"]
D32 = {"o": "RwInt32 offset;", "f": "u16 *from;", "a": "RwInt32 at;", "T": "RwInt32 tileOffset;", "s": "RwInt32 srcRow;", "l": "u8 *line;"}
REPL = {}
for n in range(1, 3):
    for combo in itertools.permutations("ofaTsl", n):
        for where in ("pre", "post"):
            top = "".join("    %s\n" % D32[c] for c in combo if c not in "sl")
            c32 = C32
            for c in combo:
                c32 = c32.replace("        %s\n" % D32[c], "")
            sig = BASE[0][1]
            if where == "pre":
                sig = sig.replace("    RwInt32 tile;", top + "    RwInt32 tile;")
            else:
                sig = sig.replace("\n    switch", top + "\n    switch")
            REPL[where + "".join(combo)] = [(BASE[0][0], sig), BASE[1], (C32, c32)]
REPL = {}
FN = "void fn_8049572C(u8 *dst"
for pr in ("opt_strength_reduction", "opt_loop_invariants", "opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_dead_assignments", "opt_unroll_loops"):
    REPL["P" + pr] = [BASE[0], BASE[1], (FN, "#pragma %s off\n" % pr + FN)]
REPL["P_ptr_on"] = [BASE[0], BASE[1], (FN, "#pragma opt_pointer_analysis on\n" + FN)]
L32 = "            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n"
REPL["oinit"] = [BASE[0], BASE[1], (L32, "            rowBase = tilesPerRow * (y >> 2);\n"), ("            for (x = 0; x < width; x++) {\n                if ((x & 3)", "            for (x = 0, offset = 0; x < width; x++) {\n                if ((x & 3)")]
REPL["oend"] = [BASE[0], BASE[1], (L32, "            rowBase = tilesPerRow * (y >> 2);\n"), ("        tilesPerRow = ((width + 3) & ~3) >> 2;\n        for (y = 0, srcRow = 0; y < height; y++) {\n            rowBase", "        tilesPerRow = ((width + 3) & ~3) >> 2;\n        for (y = 0, srcRow = 0, offset = 0; y < height; y++, offset = 0) {\n            rowBase")]
REPL = {}
for tn in ("RwUInt32", "long", "unsigned long", "s32", "u32", "unsigned int", "short", "u16"):
    REPL["T" + tn.replace(" ", "_")] = [BASE[0], BASE[1], (C32, C32.replace("        RwInt32 offset;\n", "        %s offset;\n" % tn))]
REPL["Tptr"] = [BASE[0], BASE[1], (C32, C32.replace("        RwInt32 offset;\n", "        u8 *offset;\n")), ("            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n", "            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n            offset = line;\n"), ("                from = (u16 *)(line + offset);", "                from = (u16 *)offset;")]
REPL["Tptr2"] = [BASE[0], BASE[1], (C32, C32.replace("        RwInt32 offset;\n", "        u8 *offset;\n")), ("            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n", "            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n"), ("                from = (u16 *)(line + offset);", "                from = (u16 *)(line + (RwInt32)offset);")]
REPL = {}
REPL["oinit"] = [BASE[0], BASE[1], (L32, "            rowBase = tilesPerRow * (y >> 2);\n"), ("            for (x = 0; x < width; x++) {\n                if ((x & 3)", "            for (x = 0, offset = 0; x < width; x++) {\n                if ((x & 3)")]
