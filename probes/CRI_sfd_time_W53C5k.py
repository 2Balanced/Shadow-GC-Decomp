SCORE = ["fn_803FD830"]
F = """s32 fn_803FD830(SfdIvl *iv, s32 v) {
    s32 lo = iv->last + iv->avg;
    s32 hi = iv->last + iv->max;

    if (v < lo) {
        return lo;
    }
    return (v < hi) ? hi : 0x7FFFFFFF;
}
"""
def W(b): return [(F, "s32 fn_803FD830(SfdIvl *iv, s32 v) {\n" + b + "}\n")]
H = "    s32 lo = iv->last + iv->avg;\n    s32 hi = iv->last + iv->max;\n\n"
REPL = {
 "c1": W(H + "    s32 r;\n" if False else "    s32 lo = iv->last + iv->avg;\n    s32 hi = iv->last + iv->max;\n    s32 r;\n\n    if (v < lo) {\n        return lo;\n    }\n    r = 0x7FFFFFFF;\n    if (v < hi) {\n        r = hi;\n    }\n    return r;\n"),
 "c2": W(H + "    if (v >= lo) {\n        if (v < hi) {\n            return hi;\n        }\n        return 0x7FFFFFFF;\n    }\n    return lo;\n"),
 "c3": W(H + "    if (v < lo) {\n        return lo;\n    } else if (v >= hi) {\n        return 0x7FFFFFFF;\n    }\n    return hi;\n"),
 "c4": W("    s32 lo = iv->last + iv->avg;\n\n    if (v < lo) {\n        return lo;\n    }\n    if (v < iv->last + iv->max) {\n        return iv->last + iv->max;\n    }\n    return 0x7FFFFFFF;\n"),
 "c5": W(H + "    if (v < lo) {\n        return lo;\n    }\n    if (v < hi) {\n        return hi;\n    }\n    return 0x7FFFFFFF;\n").__class__ and W(H + "    if (v < lo) {\n        v = lo;\n    } else if (v < hi) {\n        v = hi;\n    } else {\n        return 0x7FFFFFFF;\n    }\n    return v;\n"),
 "c6": W(H + "    if (v < lo) {\n        return lo;\n    }\n    if (!(v < hi)) {\n        return 0x7FFFFFFF;\n    }\n    return hi;\n"),
 "c7": W(H + "    if (v < lo) {\n        return lo;\n    }\n    if (v < hi) {\n        return hi;\n    }\n    return (s32)0x7FFFFFFFU;\n"),
 "c8": W(H + "    if (v < lo) {\n        return lo;\n    }\n    if (v < hi) {\n        return hi;\n    }\n    return 0x80000000 - 1;\n"),
}
