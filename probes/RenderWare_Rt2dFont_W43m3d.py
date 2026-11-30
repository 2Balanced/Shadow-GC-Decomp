"""Wave 43: fn_804724AC (METRICS3 reader), round 4: the outline, the glyph pointer and the new code
list at function level, and the glyph array as two variables."""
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


OUT0 = "                Rt2dPath *outline = fn_80475B4C(path);\n                Rt2dFontGlyph *glyph;\n\n                fn_80476830(outline);\n"
OUT1 = "                outline = fn_80475B4C(path);\n                fn_80476830(outline);\n"
REPL = {"cur": []}
for pos, anchor in [("top", "    Rt2dFont *result;\n"), ("aK", "    s32 code;\n"), ("aW", "    s32 newCount;\n"),
                    ("aD", "    s32 *codes;\n"), ("aP", "    Rt2dPath *path;\n"), ("aG", "    Rt2dFontGlyph *glyphs;\n"),
                    ("end", "    s16 *map;\n")]:
    for kind, decl in [("og", "    Rt2dPath *outline;\n    Rt2dFontGlyph *glyph;\n"),
                       ("go", "    Rt2dFontGlyph *glyph;\n    Rt2dPath *outline;\n")]:
        REPL["%s_%s" % (kind, pos)] = v((anchor, anchor + decl) if pos != "top" else (anchor, decl + anchor), (OUT0, OUT1))
