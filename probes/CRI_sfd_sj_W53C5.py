SCORE = ["fn_803EF03C"]
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
_s = OLD.index("s64 fn_803EF03C(s64 t, u32 v) {")
_e = OLD.index("\n}\n", _s) + 3
FOLD = OLD[_s:_e]
REPL = {"base": []}
REPL["a"] = [(FOLD, """s64 fn_803EF03C(s64 t, u32 v) {
    s64 hi;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = (t >> 32) + c;
    return (hi << 32) | v;
}
""")]
REPL["b"] = [(FOLD, """s64 fn_803EF03C(s64 t, u32 v) {
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    return (((t >> 32) + c) << 32) | v;
}
""")]
REPL["c"] = [(FOLD, """s64 fn_803EF03C(s64 t, u32 v) {
    s64 c;
    s64 hi;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = t >> 32;
    hi += c;
    return (hi << 32) | v;
}
""")]
REPL["d"] = [(FOLD, """static inline s64 SfdSjAddHi(s64 t, s64 c) {
    return (t >> 32) + c;
}

s64 fn_803EF03C(s64 t, u32 v) {
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    return (SfdSjAddHi(t, c) << 32) | v;
}
""")]
REPL["e"] = [(FOLD, """s64 fn_803EF03C(s64 t, u32 v) {
    s64 c = (v < (u32)t) ? 1 : 0;
    s64 hi = t >> 32;
    hi += c;
    return (hi << 32) | v;
}
""")]
REPL["f"] = [(FOLD, """s64 fn_803EF03C(s64 t, u32 v) {
    s64 hi = t >> 32;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    return ((hi + c) << 32) | v;
}
""")]
REPL["g"] = [(FOLD, """s64 fn_803EF03C(s64 t, u32 v) {
    s64 hi;
    s64 c;
    hi = t;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi >>= 32;
    hi += c;
    return (hi << 32) | v;
}
""")]
REPL["h"] = [(FOLD, """s64 fn_803EF03C(s64 t, u32 v) {
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    t >>= 32;
    t += c;
    return (t << 32) | v;
}
""")]
H = REPL["h"][0][1]
REPL["j"] = [(FOLD, H.replace("    t >>= 32;\n    t += c;\n", "    t = (t >> 32) + c;\n"))]
REPL["m"] = [(FOLD, H.replace("if (v < (u32)t)", "if ((u32)t > v)"))]
REPL["n"] = [(FOLD, H.replace("    s64 c;\n", "    u64 c;\n"))]
REPL["o"] = [(FOLD, H.replace("s64 fn_803EF03C(s64 t, u32 v) {\n    s64 c;\n", "s64 fn_803EF03C(s64 t, u32 v) {\n    s64 c;\n    u32 lo = t;\n").replace("if (v < (u32)t)", "if (v < lo)"))]
REPL["p"] = [(FOLD, H.replace("    t >>= 32;\n    t += c;\n    return (t << 32) | v;\n", "    t >>= 32;\n    t += c;\n    t <<= 32;\n    return t | v;\n"))]
REPL["q"] = [(FOLD, H.replace("    t >>= 32;\n    t += c;\n    return (t << 32) | v;\n", "    c += t >> 32;\n    return (c << 32) | v;\n"))]
REPL["r1"] = [(FOLD, """s64 fn_803EF03C(s64 t, u32 v) {
    s32 h = t >> 32;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    c += h;
    return (c << 32) | v;
}
""")]
REPL["r2"] = [(FOLD, """s64 fn_803EF03C(s64 t, u32 v) {
    s32 h = t >> 32;
    s64 c;
    s64 hi;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = h + c;
    return (hi << 32) | v;
}
""")]
REPL["r3"] = [(FOLD, """s64 fn_803EF03C(s64 t, u32 v) {
    s64 hi = (s32)(t >> 32);
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi += c;
    return (hi << 32) | v;
}
""")]
REPL["r4"] = [(FOLD, """s64 fn_803EF03C(s64 t, u32 v) {
    s32 h = t >> 32;
    u32 l = t;
    s64 c;
    s64 hi;
    if (v < l) {
        c = 1;
    } else {
        c = 0;
    }
    hi = h + c;
    return (hi << 32) | v;
}
""")]
