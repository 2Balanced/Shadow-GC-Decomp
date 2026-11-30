ALTS = {}
ALTS["b"] = ("""    s64 hi = t >> 32;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi += c;
    return (hi << 32) | v;""", [
"""    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    {
        s64 hi = t >> 32;
        hi += c;
        return (hi << 32) | v;
    }""",
"""    s64 hi;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = (t >> 32) + c;
    hi = hi << 32;
    return hi | v;""",
"""    s64 hi;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = c + (t >> 32);
    return (hi << 32) | v;""",
"""    s64 hi;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = t >> 32;
    hi = hi + c;
    return (hi << 32) | (u32)v;""",
"""    s64 c = 0;
    s64 hi;
    if (v < (u32)t) {
        c = 1;
    }
    hi = t >> 32;
    hi += c;
    return (hi << 32) | v;""",
])
