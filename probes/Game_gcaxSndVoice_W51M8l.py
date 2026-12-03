# Wave 51 (agent M8): fn_8043C89C under more optimizer pragmas.
SCORE = ["fn_8043C89C"]
FN = "void fn_8043C89C(GcaxListNode **list, int bank, u32 program, int key, u32 data) {"
REPL = {}
for pr in ("opt_common_subs off", "opt_lifetimes off", "opt_loop_invariants off", "opt_strength_reduction off", "opt_dead_assignments off", "opt_pointer_analysis on"):
    REPL[pr.split()[0][4:]] = [(FN, "#pragma " + pr + chr(10) + FN)]
REPL["cs_li"] = [(FN, "#pragma opt_common_subs off" + chr(10) + "#pragma opt_loop_invariants off" + chr(10) + FN)]
REPL["cs_sr"] = [(FN, "#pragma opt_common_subs off" + chr(10) + "#pragma opt_strength_reduction off" + chr(10) + FN)]
