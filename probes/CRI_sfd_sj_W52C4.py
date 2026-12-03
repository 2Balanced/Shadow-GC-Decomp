SCORE = ["fn_803EF03C"]
A = """    s64 hi = t >> 32;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi += c;
"""
REPL = {}
REPL["base"] = []
REPL["a"] = [(A, """    s64 hi;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = t >> 32;
    hi += c;
""")]
REPL["b"] = [(A, """    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    c += t >> 32;
    return (c << 32) | v;
}
static s64 fn_803EF03C_unused(s64 hi) {
    s64 c = 0;
""")]
REPL["c"] = [(A, """    s64 hi;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = (t >> 32) + c;
""")]
REPL["d"] = [(A, """    s32 h = (s32)(t >> 32);
    s64 hi;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = h;
    hi += c;
""")]
REPL["e"] = [(A, """    s32 h = (s32)(t >> 32);
    u32 lo = (u32)t;
    s64 hi;
    s64 c;
    if (v < lo) {
        c = 1;
    } else {
        c = 0;
    }
    hi = h;
    hi += c;
""")]
REPL["f"] = [(A, """    u32 lo = (u32)t;
    s64 hi;
    s64 c;
    if (v < lo) {
        c = 1;
    } else {
        c = 0;
    }
    hi = t >> 32;
    hi += c;
""")]
REPL["g"] = [(A, """    s64 hi;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = (s32)(t >> 32);
    hi += c;
""")]
F = "s64 fn_803EF03C(s64 t, u32 v) {\n" + A + "    return (hi << 32) | v;\n}\n"
REPL["s1"] = [(F, "s64 fn_803EF03C(s32 h, u32 lo, u32 v) {\n    s64 c;\n    if (v < lo) {\n        c = 1;\n    } else {\n        c = 0;\n    }\n    return (((s64)h + c) << 32) | v;\n}\n")]
REPL["s2"] = [(F, "s64 fn_803EF03C(s64 t, u32 v) {\n    s64 c;\n    if (v < (u32)t) {\n        c = 1;\n    } else {\n        c = 0;\n    }\n    return (((t >> 32) + c) << 32) | v;\n}\n")]
REPL["s3"] = [(F, "s64 fn_803EF03C(s64 t, u32 v) {\n    s64 c = 0;\n    if (v < (u32)t) {\n        c = 1;\n    }\n    return (((t >> 32) + c) << 32) | v;\n}\n")]
REPL["s4"] = [(F, "s64 fn_803EF03C(s64 t, u32 v) {\n    s64 c;\n    s64 hi;\n    c = (v < (u32)t) ? 1 : 0;\n    hi = t >> 32;\n    return ((hi + c) << 32) | v;\n}\n")]
