"""Wave 43: does #pragma opt_strength_reduction change code? Loops with and without it."""
A = "extern \"C\" bool fn_803560B8(void) {\n    return false;\n}\n"
T = ("\nstruct SRTest43 {\n    int a, b, c;\n};\n"
     "extern \"C\" int SRTestFn43(SRTest43 *p, int n, int *q) {\n    int s = 0;\n    for (int i = 0; i < n; i++) {\n        s += i * 7;\n        q[i * 3] = s;\n        p[i].c = i * 12;\n    }\n    return s;\n}\n"
     "extern \"C\" void SRTestFn43b(float *p, int n) {\n    for (int i = 0; i < n; i++) {\n        p[i * 5 + 1] = (float)i;\n    }\n}\n")
SCORE = []
P = ["opt_strength_reduction off", "opt_strength_reduction_strict on", "opt_loop_invariants off", "opt_common_subs off", "opt_lifetimes off", "opt_dead_assignments off", "opt_propagation off", "opt_pointer_analysis on", "scheduling off", "peephole off", "opt_unroll_loops on", "optimization_level 2"]
REPL = {"none": [(A, A + T)]}
for p in P:
    n = p.split()[0]
    REPL[p.replace(" ", "_")] = [(A, A + "#pragma " + p + "\n" + T + "#pragma " + n + " reset\n")]
REPL2 = dict(REPL)
REPL = REPL2
for p in ["opt_strength_reduction on", "opt_loop_invariants on", "opt_lifetimes on", "opt_dead_assignments on", "opt_common_subs on", "opt_propagation on", "optimize_for_size off", "opt_unroll_loops off"]:
    n = p.split()[0]
    REPL[p.replace(" ", "_")] = [(A, A + "#pragma " + p + "\n" + T + "#pragma " + n + " reset\n")]
