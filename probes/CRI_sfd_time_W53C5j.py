SCORE = ["fn_803FC0E8", "fn_803FD830"]
A = """    if (hn == NULL) {
        *v = lbl_805CABA8.cond[n];
        return 0;
    }
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000113);
    }
    *v = hn->flag[n];
    return 0;
"""
B = """    if (v < lo) {
        return lo;
    }
    return (v < hi) ? hi : 0x7FFFFFFF;
"""
REPL = {
 "a1": [(A, """    if (hn == NULL) {
        *v = lbl_805CABA8.cond[n];
    } else if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000113);
    } else {
        *v = hn->flag[n];
    }
    return 0;
""")],
 "a2": [(A, """    if (hn == NULL) {
        *v = lbl_805CABA8.cond[n];
    } else {
        if (fn_803F1378(hn) != 0) {
            return fn_803F1478(NULL, 0xFF000113);
        }
        *v = hn->flag[n];
    }
    return 0;
""")],
 "b1": [(B, """    if (v < lo) {
        return lo;
    }
    if (v < hi) {
        return hi;
    }
    return 0x7FFFFFFF;
""")],
 "b2": [(B, """    if (v < lo) {
        return lo;
    } else if (v < hi) {
        return hi;
    } else {
        return 0x7FFFFFFF;
    }
""")],
 "b3": [(B, """    if (v < lo) {
        return lo;
    }
    if (v >= hi) {
        return 0x7FFFFFFF;
    }
    return hi;
""")],
 "b4": [(B, """    if (v < lo) {
        return lo;
    }
    if (v < hi) {
        v = hi;
    } else {
        v = 0x7FFFFFFF;
    }
    return v;
""")],
 "b5": [(B, """    if (v < lo) {
        return lo;
    }
    if (v >= hi) {
        hi = 0x7FFFFFFF;
    }
    return hi;
""")],
}
