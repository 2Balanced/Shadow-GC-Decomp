"""Wave 43, round 5 of fn_80470C54: a string cursor of its own (retail keeps the string in r19,
just above ltm in r18)."""
import os

SCORE = ["fn_80470C54"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dBrush *brush) {\n    f32 pos;")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
_b = FN.index("\n\n") + 1
DECL = FN[:_b]

CAST = "((const u8 *)string)"
WIDTH = "fn_80473584(font, (const u8 *)string, 1.0f)"
ADV = "string += step;"
FIRST = "        code = (" + CAST


def variant(decl_after, assign_before, width_s):
    fn = FN
    d = DECL.replace(decl_after, decl_after + "    const u8 *s;\n", 1)
    fn = d + fn[len(DECL):]
    fn = fn.replace(CAST, "s").replace(ADV, "s += step;")
    if width_s:
        fn = fn.replace(WIDTH, "fn_80473584(font, s, 1.0f)")
    if assign_before == "first":
        fn = fn.replace("        code = (s[0]", "        s = (const u8 *)string;\n        code = (s[0]", 1)
    elif assign_before == "top":
        fn = fn.replace("    if (font != NULL) {\n", "    if (font != NULL) {\n        s = (const u8 *)string;\n", 1)
    elif assign_before == "width":
        fn = fn.replace("        recip = 1.0f", "        s = (const u8 *)string;\n        recip = 1.0f", 1)
    return [(FN, fn)]


REPL = {"cur": []}
for dn, da in [("bM", "    s32 code;\n"), ("aM", "    RwMatrix *ltm;\n"), ("aR", "    f32 layerDepth = lbl_805E1950.layerDepth;\n"),
               ("aG", "    Rt2dFontGlyph *glyphs;\n"), ("aH", "    s32 shiftHi;\n")]:
    for an in ["first", "top", "width"]:
        for w in [0, 1]:
            REPL["s_%s_%s_%d" % (dn, an, w)] = variant(da, an, w)
