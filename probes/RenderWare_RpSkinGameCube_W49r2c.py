"""Wave 49 (r2): fn_8044DD1C keeps the dead bone counter beside its strength-reduced offset:
scoped optimizer pragmas that keep dead assignments."""
SCORE = ["fn_8044DD1C"]
SIG = "void fn_8044DD1C(R2Skin *skin, u32 meshIndex, s32 normals) {"
END = "            id += 3;\n            bone++;\n        }\n    }\n}\n"
REPL = {}
for p in ("opt_dead_assignments", "opt_dead_code", "opt_lifetimes", "opt_propagation", "opt_strength_reduction", "opt_loop_invariants", "opt_common_subs"):
    REPL[p] = [(SIG, "#pragma %s off\n" % p + SIG), (END, END + "#pragma %s reset\n" % p)]
for p in ("opt_lifetimes", "opt_propagation", "opt_loop_invariants", "opt_common_subs"):
    REPL["da+" + p] = [(SIG, "#pragma opt_dead_assignments off\n#pragma %s off\n" % p + SIG), (END, END + "#pragma opt_dead_assignments reset\n#pragma %s reset\n" % p)]
