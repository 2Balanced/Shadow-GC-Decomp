"""Wave 43: fn_804724AC and fn_8047149C, the capacity step ahead of the memset of the new glyphs
(retail schedules it before the call)."""
import os

SCORE = ["fn_804724AC", "fn_8047149C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
M3 = ("                    glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);\n"
      "                    memset(&glyphs[numGlyphs], 0, 32 * sizeof(Rt2dFontGlyph));\n"
      "                    capacity += 32;\n")
M3b = ("                    glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);\n"
       "                    capacity += 32;\n"
       "                    memset(&glyphs[numGlyphs], 0, 32 * sizeof(Rt2dFontGlyph));\n")
M3c = ("                    capacity += 32;\n"
       "                    glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);\n"
       "                    memset(&glyphs[numGlyphs], 0, 32 * sizeof(Rt2dFontGlyph));\n")
M1 = ("                        glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);\n"
      "                        memset(&glyphs[numGlyphs], 0, 32 * sizeof(Rt2dFontGlyph));\n"
      "                        capacity += 32;\n")
M1b = ("                        glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);\n"
       "                        capacity += 32;\n"
       "                        memset(&glyphs[numGlyphs], 0, 32 * sizeof(Rt2dFontGlyph));\n")
assert M3 in _src and M1 in _src
REPL = {
    "cur": [],
    "m3b": [(M3, M3b)],
    "m3c": [(M3, M3c)],
    "m1b": [(M1, M1b)],
    "both_b": [(M3, M3b), (M1, M1b)],
}
