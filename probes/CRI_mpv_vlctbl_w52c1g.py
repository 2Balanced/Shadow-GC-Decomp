FN = "void fn_803DD014(void) {"
END = "\nvoid fn_803DD3F0(void) {"
P = {
 "ul_off": "#pragma opt_unroll_loops off",
 "ul_on": "#pragma opt_unroll_loops on",
 "uc1": "#pragma opt_unroll_count 1",
 "uc2": "#pragma opt_unroll_count 2",
 "uc4": "#pragma opt_unroll_count 4",
 "uc16": "#pragma opt_unroll_count 16",
 "uic0": "#pragma opt_unroll_instr_count 0",
 "uic10": "#pragma opt_unroll_instr_count 10",
 "uic100": "#pragma opt_unroll_instr_count 100",
 "pil0": "#pragma ppc_unroll_instructions_limit 0",
 "pil128": "#pragma ppc_unroll_instructions_limit 128",
 "pil200": "#pragma ppc_unroll_instructions_limit 200",
 "pfl1": "#pragma ppc_unroll_factor_limit 1",
 "lifetimes": "#pragma opt_lifetimes off",
 "prop": "#pragma opt_propagation off",
 "cse": "#pragma opt_common_subs off",
 "li": "#pragma opt_loop_invariants off",
 "sr": "#pragma opt_strength_reduction off",
 "dead": "#pragma opt_dead_code off",
 "da": "#pragma opt_dead_assignments off",
}
REPL = {k: [(FN, "#pragma push\n" + v + "\n" + FN), (END, "\n#pragma pop\n" + END)] for k, v in P.items()}
SCORE = ["fn_803DD014"]
