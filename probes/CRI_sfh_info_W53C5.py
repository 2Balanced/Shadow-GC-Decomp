SCORE = ["fn_80400810"]
OLD = open("src/CRI/sfh_info.c", encoding="utf-8").read().replace("\r\n", "\n")
REPL = {"base": []}
T = "    v = SfhSwap16(e->u.v.f_1A);\n    *out = (v == 0xFFFF) ? 0 : v;\n"
assert T in OLD
REPL["a"] = [(T, "    v = SfhSwap16(e->u.v.f_1A);\n    if (v == 0xFFFF) {\n        v = 0;\n    }\n    *out = v;\n")]
REPL["b"] = [(T, "    v = SfhSwap16(e->u.v.f_1A);\n    if (v == 0xFFFF) {\n        *out = 0;\n    } else {\n        *out = v;\n    }\n")]
SCORE = ["fn_80400810", "fn_80401618", "fn_8040157C"]
SW = "    return (s16)(u16)(((v << 8) & 0xFF00) | ((v >> 8) & 0xFF));\n"
assert SW in OLD
A = REPL["a"]
for nm, body in [
    ("c", "    return (s16)(u16)(((v >> 8) & 0xFF) | ((v << 8) & 0xFF00));\n"),
    ("d", "    return (s16)(u16)((u8)(v >> 8) | ((v << 8) & 0xFF00));\n"),
    ("e", "    return (s16)(u16)(((v << 8) & 0xFF00) | (u8)(v >> 8));\n"),
    ("f", "    return (s16)(u16)((u8)(v >> 8) | (u16)(v << 8));\n"),
    ("g", "    return (s16)((u8)(v >> 8) | ((u8)v << 8));\n"),
    ("h", "    return (s16)(u16)(((u8)(v >> 8)) | (((u8)v) << 8));\n"),
]:
    REPL[nm] = A + [(SW, body)]
NEWI = "static inline s16 SfhSwap16(s32 v) {\n" + SW + "}\n"
assert NEWI in OLD
REPL["k"] = A + [(NEWI, NEWI + "\n/* The same swap with the high byte cast to u8 (fn_80400810 keeps its srawi/clrlwi pair). */\nstatic inline s16 SfhSwap16b(s32 v) {\n    return (s16)(u16)(((v << 8) & 0xFF00) | (u8)(v >> 8));\n}\n"), ("    v = SfhSwap16(e->u.v.f_1A);\n", "    v = SfhSwap16b(e->u.v.f_1A);\n")]
