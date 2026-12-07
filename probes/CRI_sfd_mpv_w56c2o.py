SCORE = ["fn_803F42F4"]
SK = "        skip = si.c1.len + si.c2.len;\n        skip = skip - 3;\n        skip = (skip > 0) ? skip : 0;\n"
ANC = "s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {\n"
END = "    hn->x9A8 += skip;\n    return skip;\n}\n"
LIM = "        lim = n2 + n1 - 3;\n        p = tmp;\n"
LIM2 = "        lim = n1 + n2 - 3;\n        p = tmp;\n"
def c1(v):
    return "        %s = si.c1.len + si.c2.len;\n        %s = %s - 3;\n        %s = (%s > 0) ? %s : 0;\n        skip = %s;\n" % (v, v, v, v, v, v, v)
D = [(ANC, "#pragma opt_dead_assignments off\n" + ANC), (END, END + "#pragma opt_dead_assignments reset\n")]
REPL = {
 "Dn1": D + [(SK, c1("n1"))],
 "Dn1l": D + [(SK, c1("n1")), (LIM, LIM2)],
 "Dil": D + [(SK, c1("i")), (LIM, LIM2)],
}
