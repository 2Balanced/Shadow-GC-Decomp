"""Wave 43: is #pragma opt_strength_reduction accepted? A strided array loop with and without it."""
A = "extern \"C\" bool fn_803560B8(void) {\n    return false;\n}\n"
T = ("\nstruct SRTest43 {\n    int a, b, c;\n};\n"
     "extern \"C\" int SRTestFn43(SRTest43 *p, int n) {\n    int s = 0;\n    for (int i = 0; i < n; i++) {\n        s += p[i].b * i;\n    }\n    return s;\n}\n")
SCORE = []
REPL = {
    "sr_on": [(A, A + T)],
    "sr_off": [(A, A + "#pragma opt_strength_reduction off\n" + T + "#pragma opt_strength_reduction reset\n")],
    "sr_strict": [(A, A + "#pragma opt_strength_reduction_strict on\n" + T + "#pragma opt_strength_reduction_strict reset\n")],
    "life_off": [(A, A + "#pragma opt_lifetimes off\n" + T + "#pragma opt_lifetimes reset\n")],
    "licm_off": [(A, A + "#pragma opt_loop_invariants off\n" + T + "#pragma opt_loop_invariants reset\n")],
    "dead_off": [(A, A + "#pragma opt_dead_assignments off\n" + T + "#pragma opt_dead_assignments reset\n")],
    "bogus": [(A, A + "#pragma opt_bogus_name_43 off\n" + T + "#pragma opt_bogus_name_43 reset\n")],
}
