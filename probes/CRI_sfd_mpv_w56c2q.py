SCORE = ["fn_803F42F4"]
N1 = "        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n"
N2 = "        n2 = SfdMpvMin3(si.c2.len);\n"
N2T = "        n2 = (si.c2.len < 3) ? si.c2.len : 3;\n"
N1IF = "        if (si.c1.len < 3) {\n            n1 = si.c1.len;\n        } else {\n            n1 = 3;\n        }\n"
INL = "static inline s32 SfdMpvMin3(s32 n) {\n    return (n < 3) ? n : 3;\n}\n"
INLP = "static inline s32 SfdMpvMin3(SfdChunk *c) {\n    return (c->len < 3) ? c->len : 3;\n}\n"
INLS = "static inline s32 SfdMpvMin3(SfdSjInfo *s) {\n    return (s->c2.len < 3) ? s->c2.len : 3;\n}\n"
INLV = "static inline s32 SfdMpvMin3(s32 n) {\n    s32 r;\n    r = (n < 3) ? n : 3;\n    return r;\n}\n"
REPL = {
 "q1": [(N1, N1IF)],
 "q2": [(N1, N1IF), (N2, N2T)],
 "q3": [(N1, "        n1 = si.c1.len;\n        if (n1 >= 3) {\n            n1 = 3;\n        }\n")],
 "q3b": [(N1, "        n1 = si.c1.len;\n        if (n1 >= 3) {\n            n1 = 3;\n        }\n"), (N2, N2T)],
 "q4": [(INL, INLP), (N2, "        n2 = SfdMpvMin3(&si.c2);\n")],
 "q5": [(INL, INLS), (N2, "        n2 = SfdMpvMin3(&si);\n")],
 "q6": [(INL, INLV)],
 "q7": [(N1, "        n1 = si.c1.len;\n        n1 = (n1 < 3) ? n1 : 3;\n"), (N2, N2T)],
}
