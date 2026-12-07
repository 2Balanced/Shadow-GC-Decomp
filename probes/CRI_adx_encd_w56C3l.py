"""Wave 56 (C3): fn_803BF188 (the constant's addi kept before the second loop): scheduling,
peephole and optimizer pragmas round the function."""
SCORE = ["fn_803BF188"]
FB = "s32 fn_803BF188(AdxEncObj *enc, s32 ch) {\n"
FBE = "        src++;\n    }\n    return 0;\n}\n"
PR = ["peephole off", "scheduling off", "scheduling 603", "scheduling 750", "scheduling 7400", "opt_common_subs off",
      "opt_lifetimes off", "opt_propagation off", "opt_loop_invariants off", "opt_strength_reduction off",
      "opt_dead_assignments off", "opt_dead_code off", "optimize_for_size on", "fp_contract off", "opt_unroll_loops off",
      "opt_vectorize_loops off", "global_optimizer off", "optimization_level 4"]
REPL = {"base": []}
for j, p in enumerate(PR):
    nm = p.split()[0]
    post = "#pragma %s reset\n" % nm
    REPL["p%d_%s" % (j, p.replace(" ", "_"))] = [(FB, "#pragma %s\n" % p + FB), (FBE, FBE + post)]
