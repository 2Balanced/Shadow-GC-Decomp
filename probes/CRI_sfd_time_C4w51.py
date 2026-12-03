SCORE = ["fn_803FCD2C"]
F = """void fn_803FCD2C(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = tc->m * 1800000 + (tc->h * 108000000 + tc->s * 30000 + (tc->f + tc->f_18) * 1000 +
                            tc->half * 500);
    *unit = 30000;
    *unit = rate;
}
"""
REPL = {}
for pr in ("opt_common_subs off", "opt_propagation off", "opt_strength_reduction off", "opt_lifetimes off", "opt_dead_assignments off", "optimization_level 0", "optimization_level 1", "optimization_level 2", "optimization_level 3", "optimize_for_size off", "optimize_for_size on", "opt_loop_invariants off", "scheduling off"):
    name = pr.replace(" ", "_")
    key = pr.split()[0]
    REPL[name] = [(F, "#pragma push\n#pragma %s\n" % pr + F + "#pragma pop\n")]
