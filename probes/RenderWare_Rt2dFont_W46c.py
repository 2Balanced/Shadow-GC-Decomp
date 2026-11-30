"""Wave 46 (r1): fn_80471300, the fill loop's bound and the saved registers."""
import itertools
SCORE = ["fn_80471300"]
D = """    s32 lowest;
    s32 num;
    Rt2dGlobals *globals;
    s32 highest;
    s32 found;
    s32 range;
    s16 *table;
    s32 *codes;
    s32 i;
"""
F = "        for (i = 0; i < range + 1; i++) {\n"
REPL = {"num": [(F, "        for (i = 0; i < num; i++) {\n")], "cur": []}
DL = {k: "    %s;\n" % v for k, v in dict(l="s32 lowest", n="s32 num", g="Rt2dGlobals *globals", h="s32 highest", f="s32 found", r="s32 range", t="s16 *table", c="s32 *codes", i="s32 i").items()}
REPL = {"le": [(F, "        for (i = 0; i <= range; i++) {\n")]}
A = "        range = highest - lowest;\n        num = range + 1;\n"
REPL["le_numfirst"] = [(F, "        for (i = 0; i <= range; i++) {\n"), (A, "        num = highest - lowest + 1;\n        range = highest - lowest;\n")]
REPL["while"] = [(F, "        i = 0;\n        while (i < num) {\n            table[i] = -1;\n            i++;\n        }\n        if (0) {\n")]
REPL["numrange"] = [(F, "        for (i = 0; i < num; i++) {\n"), (A, "        range = highest - lowest;\n        num = range + 1;\n        (void)range;\n")]
REPL["memsetlike"] = [(F, "        for (i = range; i >= 0; i--) {\n")]
REPL = {}
M = "        table = (s16 *)RwMalloc(num * 2, 0x30190);\n"
W = "        font->wideCount = num;\n"
REPL["nonum"] = [(A, "        range = highest - lowest;\n"), (M, "        table = (s16 *)RwMalloc((range + 1) * 2, 0x30190);\n"), (W, "        font->wideCount = range + 1;\n"), ("    s32 num;\n", "")]
REPL["nonum2"] = [(A, "        range = highest - lowest;\n"), (M, "        table = (s16 *)RwMalloc((range + 1) * sizeof(s16), 0x30190);\n"), (W, "        font->wideCount = range + 1;\n"), ("    s32 num;\n", "")]
REPL["nonum_w"] = [(A, "        range = highest - lowest;\n"), (M, "        table = (s16 *)RwMalloc((range + 1) * 2, 0x30190);\n"), (W, "        font->wideCount = range + 1;\n")]
REPL = {}
NUMF = "        for (i = 0; i < num; i++) {\n"
REPL["a"] = [(A, "        num = highest - lowest + 1;\n"), (F, NUMF)]
REPL["a2"] = [(A, "        num = (highest - lowest) + 1;\n"), (F, NUMF)]
REPL["b"] = [(A, "        range = highest - lowest;\n"), (M, "        table = (s16 *)RwMalloc((range + 1) * 2, 0x30190);\n        num = range + 1;\n"), (F, NUMF)]
REPL["c"] = [(A, "        range = highest - lowest;\n"), (M, "        num = range + 1;\n        table = (s16 *)RwMalloc(num * 2, 0x30190);\n"), (F, NUMF)]
REPL["d"] = [(A, "        range = highest - lowest;\n        num = range + 1;\n"), (F, "        for (i = 0; i < num; i++) {\n"), (W, "        font->wideCount = range + 1;\n")]
REPL["e"] = [(F, "        for (i = 0; i < num; i++) {\n"), (W, "        font->wideCount = range + 1;\n")]
for k in list(REPL):
    for pr in ("opt_propagation", "opt_common_subs", "opt_lifetimes"):
        REPL[k + "_" + pr] = REPL[k] + [("Rt2dFont *fn_80471300(Rt2dFont *font) {", "#pragma %s off\nRt2dFont *fn_80471300(Rt2dFont *font) {" % pr), ("        font->wideMap = table;\n    }\n    return font;\n}\n", "        font->wideMap = table;\n    }\n    return font;\n}\n#pragma %s reset\n" % pr)]
REPL = {}
for bound in ("range + 1", "num", "1 + range"):
    for place in ("before", "after", "none_"):
        for marg in ("num", "range + 1"):
            for wc in ("num", "range + 1"):
                if place == "none_" and "num" in (bound, marg, wc):
                    continue
                a = "        range = highest - lowest;\n" + ("        num = range + 1;\n" if place == "before" else "")
                m = "        table = (s16 *)RwMalloc((%s) * 2, 0x30190);\n" % marg + ("        num = range + 1;\n" if place == "after" else "")
                if place == "after" and marg == "num":
                    continue
                key = "%s|%s|%s|%s" % (bound, place, marg, wc)
                REPL[key.replace(" ", "")] = [(A, a), (M, m), (F, "        for (i = 0; i < %s; i++) {\n" % bound), (W, "        font->wideCount = %s;\n" % wc)]
REPL = {"e": [(F, "        for (i = 0; i < num; i++) {\n"), (W, "        font->wideCount = range + 1;\n")]}
REPL = {"c12": [(D, "    s32 num;\n    Rt2dGlobals *globals;\n    s32 highest;\n    s32 found;\n    s32 range;\n    s32 lowest;\n    s16 *table;\n    s32 *codes;\n    s32 i;\n")]}
F2 = "        for (i = 0; i < num; i++) {\n"
W2 = "        font->wideCount = range + 1;\n"
REPL = {"le_num": [(F2, "        for (i = 0; i <= range; i++) {\n"), (W2, "        font->wideCount = num;\n")],
        "le_r1": [(F2, "        for (i = 0; i <= range; i++) {\n")]}
REPL = {"best": [(F, "        for (i = 0; i < num; i++) {\n"), (W, "        font->wideCount = range + 1;\n"), (D, "    s32 num;\n    Rt2dGlobals *globals;\n    s32 highest;\n    s32 found;\n    s32 range;\n    s32 lowest;\n    s16 *table;\n    s32 *codes;\n    s32 i;\n")]}
