"""Wave 43: fn_80470AC4 (the outline font's show function): retail copies the string parameter
first in the prologue, as a parameter used directly does."""
import os

SCORE = ["fn_80470AC4"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_80470AC4(Rt2dFont *font, const RwChar *text, const RwV2d *anchor, Rt2dBrush *brush,\n                      f32 height) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new)
    return [(FN, fn)]


D = ("    const u8 *string;\n", "")
I = ("    string = (const u8 *)text;\n", "")
REPL = {
    "cur": [],
    "param": v(D, I, ("string[0]", "((const u8 *)text)[0]"), ("string[hi]", "((const u8 *)text)[hi]"),
               ("string += step;", "text += step;")),
    "param_u8": [(FN, FN.replace("const RwChar *text,", "const u8 *string,").replace("    const u8 *string;\n", "")
                  .replace("    string = (const u8 *)text;\n", ""))],
    "late": v(("    string = (const u8 *)text;\n    if (font != NULL) {\n", "    if (font != NULL) {\n"),
              ("        fn_804747A0();\n", "        string = (const u8 *)text;\n        fn_804747A0();\n")),
}
PROTO0 = ("Rt2dFont *fn_80470AC4(Rt2dFont *font, const RwChar *text, const RwV2d *anchor, Rt2dBrush *brush,\n"
          "                      f32 height);\n")
REPL["param_u8"].append((PROTO0, PROTO0.replace("const RwChar *text,", "const u8 *string,")))
