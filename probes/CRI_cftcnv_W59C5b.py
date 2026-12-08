"""cftcnv wave 59 (C5): fn_80408740's entry block: forms that keep the first loop's entry test as a
branch through the first scheduling pass (loads then outrank the pointer addi by height)."""
SCORE = ["fn_80408740"]
FN = "void fn_80408740(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2) {\n"
END = "/* The alpha table of the second luminance-key mode"
OLD = """    i = 0;
    while (i < 256) {
"""
REPL = {"base": []}
for p in ("opt_propagation", "opt_dead_code", "opt_lifetimes", "opt_common_subs", "opt_loop_invariants", "opt_strength_reduction", "opt_dead_assignments"):
    REPL["P_" + p[4:]] = [(FN, "#pragma %s off\n" % p + FN), (END, "#pragma %s reset\n" % p + END)]
REPL["for"] = [(OLD, "    for (i = 0; i < 256; i++) {\n"), ("        i++;\n    }\n    j = 0;", "    }\n    j = 0;")]
REPL["ne"] = [(OLD, "    i = 0;\n    while (i != 256) {\n")]
REPL["whilebrk"] = [(OLD, "    i = 0;\n    while (1) {\n"), ("        i++;\n    }\n    j = 0;", "        if (++i >= 256) break;\n    }\n    j = 0;")]
REPL["j0"] = [(OLD, "    i = j = 0;\n    while (i < 256) {\n"), ("    j = 0;\n    while (j < 48)", "    while (j < 48)")]
