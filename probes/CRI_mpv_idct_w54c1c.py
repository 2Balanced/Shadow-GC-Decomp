FN = "void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {\n"
END = "    funcY(mc);\n}\n"
P = ["opt_strength_reduction", "opt_loop_invariants", "opt_propagation", "opt_lifetimes", "opt_dead_assignments", "opt_dead_code", "opt_common_subs"]
REPL = {}
for p in P:
    REPL[p] = [(FN, "#pragma %s off\n" % p + FN), (END, END + "#pragma %s reset\n" % p)]
for l in (0, 1, 2, 3):
    REPL["ol%d" % l] = [(FN, "#pragma push\n#pragma optimization_level %d\n" % l + FN), (END, END + "#pragma pop\n")]
REPL["os"] = [(FN, "#pragma push\n#pragma optimize_for_size on\n" + FN), (END, END + "#pragma pop\n")]
SCORE = ["fn_803DF3A0"]
