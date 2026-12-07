"""Wave 53 (R3): fn_8049572C under #pragma scheduling once (what else moves)."""
SCORE = ["fn_8049572C"]
FN = "void fn_8049572C(u8 *dst"
A = """            offset = 0;
            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
"""
B = """            offset = 0;
            rowBase = tilesPerRow * (y >> 2);
            line = src + srcRow;
            lineOffset = (y & 3) << 2;
"""
REPL = {
    "once": [(FN, "#pragma scheduling once\n" + FN)],
    "once_nl": [(FN, "#pragma scheduling once\n" + FN), (A, B)],
}
