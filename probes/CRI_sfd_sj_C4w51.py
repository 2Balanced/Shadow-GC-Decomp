SCORE = ["fn_803EF03C"]
F = """    s64 hi = t >> 32;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi += c;
    return (hi << 32) | v;"""
REPL = {}
REPL["a"] = [(F, """    s64 hi;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = (t >> 32) + c;
    return (hi << 32) | v;""")]
REPL["b"] = [(F, """    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    return (((t >> 32) + c) << 32) | v;""")]
REPL["c"] = [(F, """    s64 hi;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = t >> 32;
    hi += c;
    return (hi << 32) | v;""")]
REPL["d"] = [(F, """    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    return ((c + (t >> 32)) << 32) | v;""")]
REPL["e"] = [(F, """    s64 c = (v < (u32)t) ? 1 : 0;
    return (((t >> 32) + c) << 32) | v;""")]
REPL["f"] = [(F, """    s64 hi = t >> 32;
    if (v < (u32)t) {
        hi += 1;
    } else {
        hi += 0;
    }
    return (hi << 32) | v;""")]
REPL["g"] = [(F, """    s64 c;
    s64 hi;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = t;
    hi >>= 32;
    hi += c;
    return (hi << 32) | v;""")]
REPL["h"] = [(F, """    s64 c;
    if ((u32)t > v) {
        c = 1;
    } else {
        c = 0;
    }
    t = (t >> 32) + c;
    return (t << 32) | v;""")]
REPL["i"] = [(F, """    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    t >>= 32;
    t += c;
    return (t << 32) | v;""")]
SIG = "s64 fn_803EF03C(s64 t, u32 v) {"
END = "    return (hi << 32) | v;\n}\n"
for pr in ("opt_common_subs off", "opt_propagation off", "opt_lifetimes off", "opt_loop_invariants off", "opt_dead_assignments off", "opt_strength_reduction off", "optimization_level 1", "optimization_level 2", "optimization_level 3"):
    nm = "p_" + pr.replace(" ", "_")
    REPL[nm] = [(SIG, "#pragma push\n#pragma %s\n" % pr + SIG), (F, F + "\n}\n#pragma pop\n#if 0\n"), ("    return (hi << 32) | v;\n}\n\n#pragma pop\n#if 0\n}\n", "    return (hi << 32) | v;\n}\n#pragma pop\n")]
    REPL[nm + "a"] = REPL["a"] + [(SIG, "#pragma push\n#pragma %s\n" % pr + SIG), ("    hi = (t >> 32) + c;\n    return (hi << 32) | v;\n}\n", "    hi = (t >> 32) + c;\n    return (hi << 32) | v;\n}\n#pragma pop\n")]
