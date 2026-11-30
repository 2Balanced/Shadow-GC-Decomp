"""Wave 46 (r1): fn_8049572C's 16-bit case, the row offset (retail r26, ours r23): a local declared
at function scope is coloured ahead of the cases' block locals."""
SCORE = ["fn_8049572C"]
SIG = "void fn_8049572C(u8 *dst, u8 *src, RwInt32 width, RwInt32 height, RwInt32 depth, RwInt32 stride) {\n"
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
C16b = C16.replace("        RwInt32 srcRow;\n", "")
REPL = {
 "top": [(SIG, SIG + "    RwInt32 srcRow16;\n"), (C16, C16b.replace("RwInt32 tile;\n", "RwInt32 tile;\n#define srcRow srcRow16\n")), ("        break;\n    }\n    case 32: {", "#undef srcRow\n        break;\n    }\n    case 32: {")],
}
