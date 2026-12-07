import itertools
SCORE = ["fn_803FD104"]
F0 = "s32 fn_803FD104(SfdHn *hn, s32 *t, s32 *unit) {\n    s32 a;"
F1 = "    *unit = hn->time_unit;\n}\n\ns32 fn_803FD0C0("
def sc(ps):
    return [(F0, "".join("#pragma %s off\n" % p for p in ps) + F0), (F1, F1.replace("}\n\ns32", "}\n" + "".join("#pragma %s reset\n" % p for p in ps) + "\ns32"))]
PR = ["opt_propagation", "opt_lifetimes", "opt_common_subs", "opt_dead_assignments", "opt_loop_invariants"]
REPL = {"base": []}
for r in (1, 2):
    for c in itertools.combinations(PR, r):
        REPL["p_" + "_".join(x[4:8] for x in c)] = sc(c)
B0 = """    if (run && hn->time_last != -5) {
        d = a - hn->time_last;
        if (d < 0) {
            d = d + (hn->time_wrap + 1);
        }
        hn->time_acc += d;
    }
"""
INL = """static inline s32 SfdTimeDelta(SfdHn *hn, s32 a) {
    s32 d = a - hn->time_last;
    if (d < 0) {
        d = d + (hn->time_wrap + 1);
    }
    return d;
}

"""
REPL["i1"] = [(F0, INL + F0), (B0, """    if (run && hn->time_last != -5) {
        hn->time_acc += SfdTimeDelta(hn, a);
    }
""")]
REPL["i2"] = [(F0, INL + F0), (B0, """    if (run && hn->time_last != -5) {
        d = SfdTimeDelta(hn, a);
        hn->time_acc += d;
    }
""")]
INL3 = """static inline s32 SfdTimeHasLast(SfdHn *hn) {
    return hn->time_last != -5;
}

"""
REPL["i3"] = [(F0, INL3 + F0), (B0, B0.replace("hn->time_last != -5", "SfdTimeHasLast(hn)"))]
REPL["i4"] = [(F0, INL3 + F0), (B0, B0.replace("if (run && hn->time_last != -5) {", "if (run) {\n    if (SfdTimeHasLast(hn)) {").replace("        hn->time_acc += d;\n    }\n", "        hn->time_acc += d;\n    }\n    }\n"))]
REPL["i5"] = [(B0, B0.replace("if (run && hn->time_last != -5) {", "if (run) {\n    if (hn->time_last != -5) {").replace("        hn->time_acc += d;\n    }\n", "        hn->time_acc += d;\n    }\n    }\n"))]
REPL["v1"] = [(B0, B0.replace("hn->time_last != -5", "*(volatile s32 *)&hn->time_last != -5"))]
REPL["v2"] = [(B0, B0.replace("d = a - hn->time_last;", "d = a - *(volatile s32 *)&hn->time_last;"))]
REPL["v3"] = [(B0, B0.replace("hn->time_last != -5", "(&hn->time_last)[0] != -5"))]
REPL["v4"] = [(B0, B0.replace("d = a - hn->time_last;", "d = a - (&hn->time_last)[0];"))]
REPL["v5"] = [(F0, INL + F0), (B0, """    if (run && hn->time_last != -5) {
        hn->time_acc = hn->time_acc + SfdTimeDelta(hn, a);
    }
""")]
REPL["v6"] = [(B0, B0.replace("        d = a - hn->time_last;\n", "        d = a;\n        d -= hn->time_last;\n"))]
HDR = {"hv": {"CRI/c7.h": [("    s32 time_last;                /* +0x1008 */", "    volatile s32 time_last;       /* +0x1008 */")]}}
REPL["hv"] = []
SCORE = ["fn_803FD104", "fn_803FD940", "fn_803FD660", "fn_803FD3B0"]
