"""Wave 55 (R3): fn_8049572C's 32-bit case: the row copy as an inline function (its zeros as the
expansion's locals or parameters)."""
SCORE = ["fn_8049572C"]
FN = "void fn_8049572C(u8 *dst, u8 *src, RwInt32 width, RwInt32 height, RwInt32 depth, RwInt32 stride) {\n"
OLDROW = """            offset = 0;
            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
            tileOffset = 0;
            for (x = 0; x < width; x++) {
                if ((x & 3) == 0) tileOffset = (rowBase + (x >> 2)) << 4;
                at = (tileOffset << 2) + ((lineOffset + (x & 3)) << 1);
                from = (u16 *)(line + offset);
                *(u16 *)(dst + at) = from[0];
                *(u16 *)(dst + (at + 0x20)) = from[1];
                offset += 4;
            }
"""
LOOP = """    for (x = 0; x < width; x++) {
        if ((x & 3) == 0) tileOffset = (rowBase + (x >> 2)) << 4;
        at = (tileOffset << 2) + ((lineOffset + (x & 3)) << 1);
        from = (u16 *)(line + offset);
        *(u16 *)(dst + at) = from[0];
        *(u16 *)(dst + (at + 0x20)) = from[1];
        offset += 4;
    }
}

"""
I1 = """#pragma auto_inline on
static void TileRow32(u8 *dst, u8 *line, RwInt32 rowBase, RwInt32 lineOffset, RwInt32 width) {
    RwInt32 offset = 0;
    RwInt32 tileOffset = 0;
    RwInt32 x;
    RwInt32 at;
    u16 *from;

""" + LOOP + "#pragma auto_inline reset\n"
I2 = I1.replace("#pragma auto_inline on\nstatic void", "static inline void")[:-len("#pragma auto_inline reset\n")]
I3 = """static inline void TileRow32(u8 *dst, u8 *line, RwInt32 rowBase, RwInt32 lineOffset, RwInt32 width, RwInt32 offset) {
    RwInt32 tileOffset = 0;
    RwInt32 x;
    RwInt32 at;
    u16 *from;

""" + LOOP
CALL = "            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n            TileRow32(dst, line, rowBase, lineOffset, width%s);\n"
REPL = {
 "i2": [(FN, I2 + FN), (OLDROW, CALL % "")],
 "i3": [(FN, I3 + FN), (OLDROW, CALL % ", 0")],
 "i2b": [(FN, I2 + FN), (OLDROW, "            TileRow32(dst, src + srcRow, tilesPerRow * (y >> 2), (y & 3) << 2, width);\n")],
}
