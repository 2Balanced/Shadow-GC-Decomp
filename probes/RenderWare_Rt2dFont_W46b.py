"""Wave 46 (r1): fn_804724AC, the path (retail r18) against the glyph array (r17)."""
SCORE = ["fn_804724AC"]
D = """    Rt2dPath *path;
    Rt2dFontGlyph *glyphs;
    s16 *map;
"""
G = "    glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);\n    memset(glyphs, 0, capacity * sizeof(Rt2dFontGlyph));\n"
REPL = {
 "swap": [(D, "    Rt2dFontGlyph *glyphs;\n    Rt2dPath *path;\n    s16 *map;\n")],
 "swap2": [(D, "    Rt2dFontGlyph *glyphs;\n    s16 *map;\n    Rt2dPath *path;\n")],
 "void": [(D, "    Rt2dPath *path;\n    void *glyphs;\n    s16 *map;\n")],
 "init": [(D, "    Rt2dPath *path;\n    Rt2dFontGlyph *glyphs;\n    s16 *map;\n"), ("    path = NULL;\n    fn_8047A518", "    fn_8047A518"), ("    Rt2dPath *path;\n", "    Rt2dPath *path = NULL;\n")],
}
