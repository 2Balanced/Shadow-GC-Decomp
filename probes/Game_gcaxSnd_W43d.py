"""Wave 43: fn_8043F70C under single optimizer pragmas (the o0 declaration order)."""
SCORE = ["fn_8043F70C"]
F = "int fn_8043F70C(GcaxLoader *loader) {\n"
END = "/* Takes a free player. */\n"
HEAD = 'int fn_8043F70C(GcaxLoader *loader) {\n    int error;\n    u32 *file;\n    u32 *command;\n    u32 *base;\n    int result;\n    int count;\n'
O0 = 'int fn_8043F70C(GcaxLoader *loader) {\n    int result;\n    u32 *base;\n    int count;\n    u32 *command;\n    u32 *file;\n    int error;\n'
REPL = {}
for p in ("opt_dead_assignments", "opt_lifetimes", "opt_common_subs", "opt_loop_invariants", "opt_strength_reduction",
          "opt_propagation", "opt_dead_code", "opt_unroll_loops", "opt_vectorize_loops", "peephole", "scheduling",
          "global_optimizer", "opt_strength_reduction_strict", "optimize_for_size", "opt_findoptimalunrollfactor"):
    REPL[p] = [(HEAD, O0), (O0, "#pragma push\n#pragma " + p + " off\n" + O0), (END, "#pragma pop\n" + END)]
    REPL[p + "_on"] = [(HEAD, O0), (O0, "#pragma push\n#pragma " + p + " on\n" + O0), (END, "#pragma pop\n" + END)]
