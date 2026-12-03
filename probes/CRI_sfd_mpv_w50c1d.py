SCORE = ["fn_803F4D04"]
REPL = {}
S0 = """static inline s32 SfdMpvSkipTime(SfdMpvHn *hn) {
    SfdMpvTc *tc = &hn->tm.tcC0;
    if (hn->x3558 < 0) {
        return 0;
    }
    if (hn->tm.tc118.valid != 0) {
        return 0;
    }
    if (fn_804021BC(hn->x3558, hn->x355C, tc->x24, tc->x28) != 0) {"""
REPL["t2"] = [(S0, """static inline s32 SfdMpvSkipTime(SfdMpvHn *hn) {
    SfdMpvTc *tc = &hn->tm.tcC0;
    SfdMpvTc *t2 = &hn->tm.tc118;
    if (hn->x3558 < 0) {
        return 0;
    }
    if (t2->valid != 0) {
        return 0;
    }
    if (fn_804021BC(hn->x3558, hn->x355C, tc->x24, tc->x28) != 0) {""")]
REPL["t2r"] = [(S0, """static inline s32 SfdMpvSkipTime(SfdMpvHn *hn) {
    SfdMpvTc *t2 = &hn->tm.tc118;
    SfdMpvTc *tc = &hn->tm.tcC0;
    if (hn->x3558 < 0) {
        return 0;
    }
    if (t2->valid != 0) {
        return 0;
    }
    if (fn_804021BC(hn->x3558, hn->x355C, tc->x24, tc->x28) != 0) {""")]
P = """static inline s32 SfdMpvSkipTime(SfdMpvHn *hn, SfdMpvTc *tc, SfdMpvTc *t2) {
    if (hn->x3558 < 0) {
        return 0;
    }
    if (t2->valid != 0) {
        return 0;
    }
    if (fn_804021BC(hn->x3558, hn->x355C, tc->x24, tc->x28) != 0) {"""
REPL["par"] = [(S0, P), ("    if (SfdMpvSkipTime(hn) != 0) {", "    if (SfdMpvSkipTime(hn, &hn->tm.tcC0, &hn->tm.tc118) != 0) {")]
P2 = P.replace("SfdMpvTc *tc, SfdMpvTc *t2", "SfdMpvTc *t2, SfdMpvTc *tc")
REPL["par2"] = [(S0, P2), ("    if (SfdMpvSkipTime(hn) != 0) {", "    if (SfdMpvSkipTime(hn, &hn->tm.tc118, &hn->tm.tcC0) != 0) {")]
P3 = """static inline s32 SfdMpvSkipTime(SfdMpvHn *hn, SfdMpvTm *tm) {
    if (hn->x3558 < 0) {
        return 0;
    }
    if (tm->tc118.valid != 0) {
        return 0;
    }
    if (fn_804021BC(hn->x3558, hn->x355C, tm->tcC0.x24, tm->tcC0.x28) != 0) {"""
REPL["tm"] = [(S0, P3), ("    if (SfdMpvSkipTime(hn) != 0) {", "    if (SfdMpvSkipTime(hn, &hn->tm) != 0) {")]
FN = "s32 fn_803F4D04(SfdMpvHn *hn, SfdChunk *ck) {\n"
END = "    w2->x074 = st;\n    return skip;\n}\n"
for p in ["opt_propagation off", "opt_common_subs off", "opt_lifetimes off", "opt_dead_assignments off", "opt_loop_invariants off"]:
    n = p.split()[0]
    REPL["pr_" + n] = [(FN, "#pragma " + p + "\n" + FN), (END, END + "#pragma " + n + " reset\n")]
    REPL["prt2_" + n] = REPL["t2"] + REPL["pr_" + n]
LOC = [(S0, P), ("    SfdMpvWork *w2;\n    void *mpv;\n    s32 st;\n", "    SfdMpvWork *w2;\n    void *mpv;\n    s32 st;\n    SfdMpvTc *tc;\n    SfdMpvTc *t2;\n"),
       ("    type = w->pic.x18;\n    if (SfdMpvSkipTime(hn) != 0) {", "    tc = &hn->tm.tcC0;\n    t2 = &hn->tm.tc118;\n    type = w->pic.x18;\n    if (SfdMpvSkipTime(hn, tc, t2) != 0) {")]
REPL["loc"] = LOC
REPL["loc_prop"] = LOC + REPL["pr_opt_propagation"]
REPL["loc_cse"] = LOC + REPL["pr_opt_common_subs"]
