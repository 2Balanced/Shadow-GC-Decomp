"""Wave 50 (R2): fn_804724AC, retail colours the path (and the new code list, coalesced with it)
in r18 and the glyph array in r17; ours swaps them. Declaration order changes nothing (shapesearch
hoist/decl all '='); these move the first assignment of the path and reshape the code list."""
import os

SCORE = ["fn_804724AC"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_804724AC(Rt2dFont *font, RwChar *buffer, void *file, RwChar *line) {")
FN = _src[_a:_src.index("\n}\n", _a) + 3]


def v(*pairs):
    fn = FN
    for a, b in pairs:
        assert a in fn, a
        fn = fn.replace(a, b, 1)
    return [(FN, fn)]


P0 = "    result = font;\n    path = NULL;\n    fn_8047A518(line, 0x100, file);\n"
P1 = "    result = font;\n    fn_8047A518(line, 0x100, file);\n"
M0 = "    memset(glyphs, 0, capacity * sizeof(Rt2dFontGlyph));\n"
S0 = "        code = 0;\n        while (result == font"
G0 = "    glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);\n    memset(glyphs, 0, capacity"
REPL = {
    "cur": [],
    "path_after_memset": v((P0, P1), (M0, M0 + "    path = NULL;\n")),
    "path_after_glyphs": v((P0, P1), (G0, G0.replace("\n    memset", "\n    path = NULL;\n    memset"))),
    "path_before_numglyphs": v((P0, P1), ("    numGlyphs = 0;\n    capacity", "    path = NULL;\n    numGlyphs = 0;\n    capacity")),
    "path_after_codes": v((P0, P1), ("    map = font->map;\n", "    map = font->map;\n    path = NULL;\n")),
    "path_first": v((P0, "    result = font;\n    fn_8047A518(line, 0x100, file);\n"),
                    ("    font->isOutline = 1;\n", "    path = NULL;\n    font->isOutline = 1;\n")),
}

# alloctrace (GC/1.3.2 support added in wave 50): path v41, glyphs v40, newCodes v36 (block local);
# newCodes is pushed before the glyphs and coloured after them, so it takes r17 and the path follows
# it. Retail's colours need newCodes pushed after the glyphs: a higher index, i.e. declared at
# function level ahead of the glyph array (locals are numbered in reverse declaration order).
NC0 = "                    s32 *newCodes;\n                    s32 k;\n"
NC1 = "                    s32 k;\n"
D0 = "    Rt2dPath *path;\n    Rt2dFontGlyph *glyphs;\n    s16 *map;\n"
REPL.update({
    "nc_before_glyphs": v((NC0, NC1), (D0, "    Rt2dPath *path;\n    s32 *newCodes;\n    Rt2dFontGlyph *glyphs;\n    s16 *map;\n")),
    "nc_before_path": v((NC0, NC1), (D0, "    s32 *newCodes;\n    Rt2dPath *path;\n    Rt2dFontGlyph *glyphs;\n    s16 *map;\n")),
    "nc_top": v((NC0, NC1), ("    RwChar name[128];\n", "    s32 *newCodes;\n    RwChar name[128];\n")),
    "nc_after_map": v((NC0, NC1), (D0, D0 + "    s32 *newCodes;\n")),
})
