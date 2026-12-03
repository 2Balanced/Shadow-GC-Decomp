SCORE = ["fn_803EF03C", "fn_803EF168"]
OLD = """    s64 hi = t >> 32;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi += c;
    return (hi << 32) | v;"""
def B(b): return [(OLD, b)]
REPL = {
 "a": B("""    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    return (((t >> 32) + c) << 32) | v;"""),
 "b": B("""    s64 hi;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = t >> 32;
    hi += c;
    return (hi << 32) | v;"""),
 "c": B("""    s64 c;
    s64 hi;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = (t >> 32) + c;
    return (hi << 32) | v;"""),
 "d": B("""    s64 c = (v < (u32)t) ? 1 : 0;
    return (((t >> 32) + c) << 32) | v;"""),
 "e": B("""    s64 hi = t >> 32;
    if (v < (u32)t) {
        hi += 1;
    } else {
        hi += 0;
    }
    return (hi << 32) | v;"""),
}
