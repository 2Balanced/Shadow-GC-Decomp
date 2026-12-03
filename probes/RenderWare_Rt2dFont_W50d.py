"""Wave 50 (R2): fn_80471300. Retail unrolls the fill loop with the bound range - 7 (so the bound
is the expression range + 1, folded with the unroller's -8) and stores the CSE'd range + 1 (r31)
as the wide count; range in r27."""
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


A0 = """        num = range + 1;
        table = (s16 *)RwMalloc(num * 2, 0x30190);"""
L0 = "        for (i = 0; i < num; i++) {\n            table[i] = -1;"
W0 = "        font->wideCount = range + 1;\n"
REPL = {
    "cur": [],
    "all_expr": v((A0, "        table = (s16 *)RwMalloc((range + 1) * 2, 0x30190);"),
                  (L0, "        for (i = 0; i < range + 1; i++) {\n            table[i] = -1;"),
                  ("    s32 num;\n", "")),
    "loop_expr": v((L0, "        for (i = 0; i < range + 1; i++) {\n            table[i] = -1;")),
    "loop_expr_wnum": v((L0, "        for (i = 0; i < range + 1; i++) {\n            table[i] = -1;"),
                        (W0, "        font->wideCount = num;\n")),
    "wnum": v((W0, "        font->wideCount = num;\n")),
    "loop_le": v((L0, "        for (i = 0; i <= range; i++) {\n            table[i] = -1;"),
                 (W0, "        font->wideCount = num;\n")),
}

R0 = "        range = highest - lowest;\n        num = range + 1;\n"
REPL.update({
    "norange_wnum": v((R0, "        num = highest - lowest + 1;\n"), (W0, "        font->wideCount = num;\n"), ("    s32 range;\n", "")),
    "norange_wexpr": v((R0, "        num = highest - lowest + 1;\n"), (W0, "        font->wideCount = highest - lowest + 1;\n"), ("    s32 range;\n", "")),
    "norange_allexpr": v((R0, ""), ("RwMalloc(num * 2", "RwMalloc((highest - lowest + 1) * 2"),
                         (L0, "        for (i = 0; i < highest - lowest + 1; i++) {\n            table[i] = -1;"),
                         (W0, "        font->wideCount = highest - lowest + 1;\n"), ("    s32 range;\n", ""), ("    s32 num;\n", "")),
})

import itertools
_NA = REPL["norange_allexpr"][0][1]
S0 = "    globals = &lbl_805E1950;\n    lowest = 0xFFFF;\n    highest = 0;\n    found = 0;\n    codes = globals->glyphCodes;\n"
_st = ["    globals = &lbl_805E1950;\n", "    lowest = 0xFFFF;\n", "    highest = 0;\n", "    found = 0;\n"]
for perm in itertools.permutations(range(4)):
    body = "".join(_st[k] for k in perm) + "    codes = globals->glyphCodes;\n"
    REPL["na_" + "".join(map(str, perm))] = [(FN, _NA.replace(S0, body, 1))]

def na(*pairs):
    fn = _NA
    for a, b in pairs:
        assert a in fn, a
        fn = fn.replace(a, b, 1)
    return [(FN, fn)]

REPL.update({
    "na_noglob": na(("    globals = &lbl_805E1950;\n", ""), ("codes = globals->glyphCodes", "codes = lbl_805E1950.glyphCodes"),
                    ("code = globals->glyphCodes[i]", "code = lbl_805E1950.glyphCodes[i]"), ("    Rt2dGlobals *globals;\n", "")),
    "na_globinit": na(("    globals = &lbl_805E1950;\n", ""), ("    Rt2dGlobals *globals;\n", "    Rt2dGlobals *globals = &lbl_805E1950;\n")),
    "na_globlast": na(("    globals = &lbl_805E1950;\n", ""), ("    codes = globals->glyphCodes;\n", "    globals = &lbl_805E1950;\n    codes = globals->glyphCodes;\n")),
    "na_codes2": na(("code = globals->glyphCodes[i]", "code = codes[i]")),
})
