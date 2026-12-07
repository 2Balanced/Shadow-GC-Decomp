SCORE = ["fn_803F42F4"]
SK = "        skip = si.c1.len + si.c2.len;\n        skip = skip - 3;\n        skip = (skip > 0) ? skip : 0;\n"
ANC = "s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {\n"
INL = "static inline s32 SfdMpvMax0(s32 n) {\n    return (n > 0) ? n : 0;\n}\n\n"
INL2 = "static inline s32 SfdMpvMax0(s32 n) {\n    s32 r = (n > 0) ? n : 0;\n    return r;\n}\n\n"
def body(v, e):
    return "        %s = si.c1.len + si.c2.len;\n        %s = %s - 3;\n        skip = %s;\n" % (v, v, v, e)
REPL = {
 "m1": [(ANC, INL + ANC), (SK, "        skip = si.c1.len + si.c2.len;\n        skip = skip - 3;\n        skip = SfdMpvMax0(skip);\n")],
 "m2": [(ANC, INL2 + ANC), (SK, "        skip = si.c1.len + si.c2.len;\n        skip = skip - 3;\n        skip = SfdMpvMax0(skip);\n")],
 "m5": [(SK, "        skip = si.c1.len + si.c2.len;\n        skip = skip - 3;\n        skip = (skip < 0) ? 0 : skip;\n")],
 "n1a": [(SK, body("n1", "(n1 > 0) ? n1 : 0"))],
 "n1b": [(SK, body("n1", "(n1 < 0) ? 0 : n1"))],
 "n2a": [(SK, body("n2", "(n2 > 0) ? n2 : 0"))],
 "n2b": [(SK, body("n2", "(n2 < 0) ? 0 : n2"))],
 "la": [(SK, body("lim", "(lim > 0) ? lim : 0"))],
 "ia": [(SK, body("i", "(i > 0) ? i : 0"))],
 "ka": [(SK, body("k", "(k > 0) ? k : 0"))],
}
