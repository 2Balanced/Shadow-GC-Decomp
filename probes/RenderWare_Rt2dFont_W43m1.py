"""Wave 43: fn_8047149C (METRICS1 reader) with the METRICS3 findings: the new glyph taken with a
post-increment (retail keeps two induction registers for the glyph array), and declaration
orders."""
import os

SCORE = ["fn_8047149C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_8047149C(Rt2dFont *font, RwChar *buffer, void *file, RwChar *line) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
G0 = "                    glyph = &glyphs[numGlyphs];\n                    numGlyphs++;\n"
G1 = "                    glyph = &glyphs[numGlyphs++];\n"


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


REPL = {"cur": [], "postinc": v((G0, G1))}
