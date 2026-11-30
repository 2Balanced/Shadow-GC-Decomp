"""Wave 43: fn_804724AC (METRICS3 reader), the path and glyph array trade r17/r18 (retail: glyphs
r17, path r18 shared with the new code list)."""
import os

SCORE = ["fn_804724AC"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_804724AC(Rt2dFont *font, RwChar *buffer, void *file, RwChar *line) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


PN = "    result = font;\n    path = NULL;\n"
REPL = {
    "cur": [],
    "path_init": v(("    Rt2dPath *path;\n", "    Rt2dPath *path = NULL;\n"), (PN, "    result = font;\n")),
    "path_late": v((PN, "    result = font;\n"), ("        code = 0;\n        while", "        code = 0;\n        path = NULL;\n        while")),
    "path_first": v((PN, "    result = font;\n"), ("    font->isOutline = 1;\n", "    path = NULL;\n    font->isOutline = 1;\n")),
    "nc_outer": v(("    s32 newCount;\n", "    s32 newCount;\n    s32 *newCodes;\n"),
                  ("                    s32 *newCodes;\n", "")),
    "nc_outer_top": v(("    Rt2dFont *result;\n", "    s32 *newCodes;\n    Rt2dFont *result;\n"),
                      ("                    s32 *newCodes;\n", "")),
    "nc_outer_end": v(("    s16 *map;\n", "    s16 *map;\n    s32 *newCodes;\n"),
                      ("                    s32 *newCodes;\n", "")),
    "glyphs_init": v(("    glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);\n    memset(glyphs,",
                      "    memset(glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs),")),
}
