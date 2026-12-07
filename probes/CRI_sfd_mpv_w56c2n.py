SCORE = ["fn_803F42F4"]
SK = "        skip = si.c1.len + si.c2.len;\n        skip = skip - 3;\n        skip = (skip > 0) ? skip : 0;\n"
ANC = "s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {\n"
END = "    hn->x9A8 += skip;\n    return skip;\n}\n"
def c1(v):
    return "        %s = si.c1.len + si.c2.len;\n        %s = %s - 3;\n        %s = (%s > 0) ? %s : 0;\n        skip = %s;\n" % (v, v, v, v, v, v, v)
def c3(v):
    return "        skip = si.c1.len + si.c2.len;\n        skip = skip - 3;\n        %s = (skip > 0) ? skip : 0;\n        skip = %s;\n" % (v, v)
def prag(p):
    on = "".join("#pragma %s off\n" % x for x in p)
    off = "".join("#pragma %s reset\n" % x for x in p)
    return [(ANC, on + ANC), (END, END + off)]
REPL = {}
for pn, p in (("P", ["opt_propagation"]), ("D", ["opt_dead_assignments"]), ("PD", ["opt_propagation", "opt_dead_assignments"]), ("C", ["opt_common_subs"])):
    REPL[pn] = prag(p)
    for v in ("n1", "i", "nz"):
        REPL[pn + "c1" + v] = prag(p) + [(SK, c1(v))]
        REPL[pn + "c3" + v] = prag(p) + [(SK, c3(v))]
