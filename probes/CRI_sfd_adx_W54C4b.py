SCORE = ["fn_803EE504"]
A = "s32 fn_803EE504(SfdAdxHn *hn) {\n    s32 err;"
R = "static inline s32 SfdAdxR(s32 r) {\n    return r;\n}\n\n"
C1 = "    if (fn_803FC0D8(hn, 6) == 0) {\n        return 0;\n    }\n    if (fn_803EF280(hn, hn->x2010) == 1) {\n        return 0;\n    }\n    len = 0;"
REPL = {"base": []}
REPL["r1"] = [(A, R + A), (C1, C1.replace("fn_803FC0D8(hn, 6)", "SfdAdxR(fn_803FC0D8(hn, 6))"))]
REPL["r2"] = [(A, R + A), (C1, C1.replace("fn_803EF280(hn, hn->x2010)", "SfdAdxR(fn_803EF280(hn, hn->x2010))"))]
REPL["r12"] = [(A, R + A), (C1, C1.replace("fn_803FC0D8(hn, 6)", "SfdAdxR(fn_803FC0D8(hn, 6))").replace("fn_803EF280(hn, hn->x2010)", "SfdAdxR(fn_803EF280(hn, hn->x2010))"))]
REPL["r12b"] = [(A, R + A), (C1, C1.replace("fn_803FC0D8(hn, 6) == 0", "SfdAdxR(fn_803FC0D8(hn, 6) == 0)").replace("fn_803EF280(hn, hn->x2010) == 1", "SfdAdxR(fn_803EF280(hn, hn->x2010) == 1)"))]
REPL["v1"] = [(A.replace("    s32 err;", ""), A.replace("    s32 err;", "") + "\n    s32 r;"), (C1, "    r = fn_803FC0D8(hn, 6);\n    if (r == 0) {\n        return 0;\n    }\n    r = fn_803EF280(hn, hn->x2010);\n    if (r == 1) {\n        return 0;\n    }\n    len = 0;")]
REPL["v2"] = [(A, R + A), (C1, "    if (SfdAdxR(fn_803FC0D8(hn, 6)) == 0) {\n        return 0;\n    }\n    if (SfdAdxR(fn_803EF280(hn, hn->x2010)) == 1) {\n        return 0;\n    }\n    len = 0;"), ("    err = SfdAdxSupply(hn, &len);", "    err = SfdAdxSupply(hn, &len);")]
