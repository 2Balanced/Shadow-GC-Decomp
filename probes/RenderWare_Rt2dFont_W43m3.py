"""Wave 43: fn_804724AC (METRICS3 reader), first draft. Retail compares the glyph count with the
code list's size signed and keeps two induction registers for the glyph array (the new glyph
before the count goes up, the cleared tail after it), which pushes the map pointer to the stack."""
import os

SCORE = ["fn_804724AC", "fn_8047149C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_804724AC(Rt2dFont *font, RwChar *buffer, void *file, RwChar *line) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
S32 = {"Game/rw/r4.h": [("    /* 0xD50 */ u32 numGlyphCodes;", "    /* 0xD50 */ s32 numGlyphCodes;")]}

G0 = ("                glyph = &glyphs[numGlyphs];\n                numGlyphs++;\n"
      "                glyph->path = outline;\n                glyph->width = x[0];\n")
M0 = "                    memset(&glyphs[numGlyphs], 0, 32 * sizeof(Rt2dFontGlyph));\n"


def v(g=None, m=None):
    fn = FN
    if g is not None:
        fn = fn.replace(G0, g)
    if m is not None:
        fn = fn.replace(M0, m)
    return [(FN, fn)]


REPL = {
    "cur": [],
    "postinc": v(g="                glyph = &glyphs[numGlyphs++];\n                glyph->path = outline;\n                glyph->width = x[0];\n"),
    "m_plus": v(m="                    memset(glyphs + numGlyphs, 0, 32 * sizeof(Rt2dFontGlyph));\n"),
    "m_bytes": v(m="                    memset((u8 *)glyphs + numGlyphs * sizeof(Rt2dFontGlyph), 0, 32 * sizeof(Rt2dFontGlyph));\n"),
    "g_plus": v(g="                glyph = glyphs + numGlyphs;\n                numGlyphs++;\n"
                  "                glyph->path = outline;\n                glyph->width = x[0];\n"),
    "g_minus": v(g="                numGlyphs++;\n                glyph = &glyphs[numGlyphs - 1];\n"
                   "                glyph->path = outline;\n                glyph->width = x[0];\n"),
    "g_direct": v(g="                glyphs[numGlyphs].path = outline;\n                glyphs[numGlyphs].width = x[0];\n"
                    "                numGlyphs++;\n"),
    "g_direct_w": v(g="                glyphs[numGlyphs].width = x[0];\n                glyphs[numGlyphs].path = outline;\n"
                      "                numGlyphs++;\n"),
}
HDR = {}
for k in list(REPL):
    REPL[k + "_s32"] = REPL[k]
    HDR[k + "_s32"] = S32
