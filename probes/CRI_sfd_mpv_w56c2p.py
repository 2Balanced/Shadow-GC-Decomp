SCORE = ["fn_803F42F4"]
SK = "        skip = si.c1.len + si.c2.len;\n        skip = skip - 3;\n        skip = (skip > 0) ? skip : 0;\n"
ANC = "s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {\n"
END = "    hn->x9A8 += skip;\n    return skip;\n}\n"
LIM = "        lim = n2 + n1 - 3;\n        p = tmp;\n"
LIM2 = "        lim = n1 + n2 - 3;\n        p = tmp;\n"
N1 = "        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n"
N2 = "        n2 = (si.c2.len < 3) ? si.c2.len : 3;\n"
INL = "static inline s32 SfdMpvMin3(s32 n) {\n    return (n < 3) ? n : 3;\n}\n\n"
INLP = "static inline s32 SfdMpvMin3(SfdChunk *c) {\n    return (c->len < 3) ? c->len : 3;\n}\n\n"
def c1(v):
    return "        %s = si.c1.len + si.c2.len;\n        %s = %s - 3;\n        %s = (%s > 0) ? %s : 0;\n        skip = %s;\n" % (v, v, v, v, v, v, v)
D = [(ANC, "#pragma opt_dead_assignments off\n" + ANC), (END, END + "#pragma opt_dead_assignments reset\n")]
B = D + [(SK, c1("n1")), (LIM, LIM2)]
DI = [(ANC, "#pragma opt_dead_assignments off\n" + INL + ANC), (END, END + "#pragma opt_dead_assignments reset\n")]
DIP = [(ANC, "#pragma opt_dead_assignments off\n" + INLP + ANC), (END, END + "#pragma opt_dead_assignments reset\n")]
REPL = {
 "v1": DI + [(SK, c1("n1")), (LIM, LIM2), (N2, "        n2 = SfdMpvMin3(si.c2.len);\n")],
 "v1b": DI + [(SK, c1("n1")), (LIM, LIM2), (N2, "        n2 = SfdMpvMin3(si.c2.len);\n"), (N1, "        n1 = SfdMpvMin3(si.c1.len);\n")],
 "v1p": DIP + [(SK, c1("n1")), (LIM, LIM2), (N2, "        n2 = SfdMpvMin3(&si.c2);\n")],
 "v1pb": DIP + [(SK, c1("n1")), (LIM, LIM2), (N2, "        n2 = SfdMpvMin3(&si.c2);\n"), (N1, "        n1 = SfdMpvMin3(&si.c1);\n")],
}
