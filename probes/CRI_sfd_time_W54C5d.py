import itertools
SCORE = ["fn_803FD660"]
F0 = "void fn_803FD660(void) {\n"
F1 = "        hn->f_0044 = 1;\n    }\n}\n"
def sc(ps):
    return [(F0, "".join("#pragma %s off\n" % p for p in ps) + F0), (F1, F1 + "".join("#pragma %s reset\n" % p for p in ps))]
PR = ["opt_propagation", "opt_lifetimes", "opt_common_subs", "opt_dead_assignments", "opt_loop_invariants", "opt_strength_reduction"]
REPL = {"base": []}
for r in (1, 2):
    for c in itertools.combinations(PR, r):
        REPL["p_" + "_".join(x[4:8] for x in c)] = sc(c)
S0 = """        src = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)];
        if (src == NULL) {
            src = fn_803FD330;
        }
"""
REPL["k1"] = [(S0, """        src = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)];
        if (src == NULL) {
            src = SfdTimeDefSrc();
        }
"""), (F0, "static inline SfdTimeSrc SfdTimeDefSrc(void) {\n    return fn_803FD330;\n}\n\n" + F0)]
REPL["k2"] = [(S0, """        src = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)];
        if (src == NULL) {
            src = (SfdTimeSrc)&fn_803FD330;
        }
""")]
REPL["k3"] = [(S0, """        if ((src = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)]) == NULL) {
            src = fn_803FD330;
        }
""")]
for k in ("k1", "k3"):
    for pn, ps in (("p", ["opt_propagation"]), ("l", ["opt_lifetimes"]), ("pl", ["opt_propagation", "opt_lifetimes"])):
        REPL[k + pn] = REPL[k] + sc(ps)
G1 = """static inline SfdTimeSrc SfdTimeGetSrc(SfdHn *hn) {
    SfdTimeSrc s = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)];
    if (s == NULL) {
        return fn_803FD330;
    }
    return s;
}

"""
G2 = """static inline SfdTimeSrc SfdTimeGetSrc(SfdHn *hn) {
    SfdTimeSrc s = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)];
    if (s == NULL) {
        s = fn_803FD330;
    }
    return s;
}

"""
for nm, g in (("g1", G1), ("g2", G2)):
    REPL[nm] = [(F0, g + F0), (S0, "        src = SfdTimeGetSrc(hn);\n")]
    REPL[nm + "c"] = [(F0, g + F0), (S0, ""), ("        src(hn, &t, &unit);\n", "        SfdTimeGetSrc(hn)(hn, &t, &unit);\n")]
G3 = """static inline void SfdTimeCall(SfdTimeSrc s, SfdHn *hn, s32 *t, s32 *unit) {
    if (s == NULL) {
        s = fn_803FD330;
    }
    s(hn, t, unit);
}

"""
REPL["g3"] = [(F0, G3 + F0), (S0, "        src = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)];\n"), ("        src(hn, &t, &unit);\n", "        SfdTimeCall(src, hn, &t, &unit);\n")]
REPL["g3b"] = [(F0, G3 + F0), (S0, ""), ("        src(hn, &t, &unit);\n", "        SfdTimeCall((SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)], hn, &t, &unit);\n")]
