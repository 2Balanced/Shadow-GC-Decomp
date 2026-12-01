"""Wave 49 (r1): fn_8049B350's output walk init (retail li r8,0; mr r6,r8), with pragmas."""
SCORE = ["fn_8049B350"]
OLD = "            for (i = 0, ioff = i; i < pipeline->numNodes - 1;"
INITS = {"a": OLD,
         "b": "            for (ioff = 0, i = ioff; i < pipeline->numNodes - 1;",
         "c": "            for (i = 0, ioff = 0; i < pipeline->numNodes - 1;",
         "d": "            i = 0;\n            for (ioff = i; i < pipeline->numNodes - 1;",
         "e": "            ioff = 0;\n            for (i = ioff; i < pipeline->numNodes - 1;",
         "f": "            for (i = ioff = 0; i < pipeline->numNodes - 1;",
         "g": "            for (ioff = i = 0; i < pipeline->numNodes - 1;"}
PR = {"": [], "lt": ["opt_lifetimes"], "cs": ["opt_common_subs"], "dead": ["opt_dead_assignments"],
      "li": ["opt_loop_invariants"], "sr": ["opt_strength_reduction"]}
REPL = {}
for ik, iv in INITS.items():
    for pk, pl in PR.items():
        r = [(OLD, iv)]
        for p in pl:
            r.append(("#pragma opt_propagation off\nRwDlPipelineNode *fn_8049B350(", "#pragma opt_propagation off\n#pragma %s off\nRwDlPipelineNode *fn_8049B350(" % p))
            r.append(("    return node;\n}\n#pragma opt_propagation reset\n", "    return node;\n}\n#pragma opt_propagation reset\n#pragma %s reset\n" % p))
        REPL[ik + pk] = r
