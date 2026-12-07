SCORE = ["fn_803F3B80"]
B = "s32 fn_803F3B80(SfdMpvHn *hn) {\n    s32 r = 0;\n    if (hn->work == NULL) {\n        r = 0;\n    }\n    return r;\n}\n"
REPL = {}
for o in ("opt_dead_assignments", "opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_dead_code", "peephole", "opt_loop_invariants"):
    for lv in (1, 2):
        REPL["%s_%d" % (o, lv)] = [(B, "#pragma optimization_level %d\n#pragma %s on\n" % (lv, o) + B + "#pragma %s reset\n#pragma optimization_level reset\n" % o)]
REPL["L1_pd"] = [(B, "#pragma optimization_level 1\n#pragma opt_propagation on\n#pragma opt_dead_assignments on\n" + B + "#pragma opt_dead_assignments reset\n#pragma opt_propagation reset\n#pragma optimization_level reset\n")]
