"""Wave 50 (R2): fn_80471300, 2 rows: retail forms the globals' address in r4, ours in r3
(schedtrace: block 1 is rescheduled after allocation; the lis must interfere with an r3 value)."""
import os

SCORE = ["fn_80471300"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_80471300(Rt2dFont *font) {")
FN = _src[_a:_src.index("\n}\n", _a) + 3]


def v(*pairs):
    fn = FN
    for a, b in pairs:
        assert a in fn, a
        fn = fn.replace(a, b, 1)
    return [(FN, fn)]


REPL = {
    "cur": [],
    "nocodes": v(("    codes = globals->glyphCodes;\n", ""), ("        s32 code = codes[i];\n", "        s32 code = globals->glyphCodes[i];\n"), ("    s32 *codes;\n", "")),
    "codes_first": v(("    globals = &lbl_805E1950;\n    lowest = 0xFFFF;\n    highest = 0;\n    found = 0;\n    codes = globals->glyphCodes;\n",
                      "    globals = &lbl_805E1950;\n    codes = globals->glyphCodes;\n    lowest = 0xFFFF;\n    highest = 0;\n    found = 0;\n")),
    "i_init": v(("    for (i = 0; i < font->glyphCount; i++) {\n        s32 code = codes[i];",
                 "    i = 0;\n    for (; i < font->glyphCount; i++) {\n        s32 code = codes[i];")),
    "lowest_u": v(("    lowest = 0xFFFF;\n", "    lowest = 65535;\n")),
    "found_first": v(("    globals = &lbl_805E1950;\n    lowest = 0xFFFF;\n    highest = 0;\n    found = 0;\n",
                      "    found = 0;\n    globals = &lbl_805E1950;\n    lowest = 0xFFFF;\n    highest = 0;\n")),
    "while": v(("    for (i = 0; i < font->glyphCount; i++) {\n        s32 code = codes[i];",
                "    i = 0;\n    while (i < font->glyphCount) {\n        s32 code = codes[i++];"),
               ("            found = 1;\n        }\n    }\n", "            found = 1;\n        }\n    }\n")),
}
