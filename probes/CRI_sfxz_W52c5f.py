L0 = "    for (i = 0; i < 9; i++) {\n        tbl[i] = 0;\n    }\n"
CL = "    if (hi == 0x80000000) {\n        hi = 0x7FFFFFFF;\n    }\n    if (lo == 0x80000000) {\n        lo = 0x7FFFFFFF;\n    }\n"
F = "void fn_803D22F4(SfxZHn *hn, unsigned long lo, unsigned long hi, unsigned long *tbl) {\n"
REPL = {
 "first": [(CL + L0, L0 + CL)],
 "cs_off": [(F, "#pragma opt_common_subs off\n" + F), ("    sfxz_MakeZtbl(tbl, lo, hi);\n}\n\n/* Sets", "    sfxz_MakeZtbl(tbl, lo, hi);\n}\n#pragma opt_common_subs reset\n\n/* Sets")],
 "prop_off": [(F, "#pragma opt_propagation off\n" + F), ("    sfxz_MakeZtbl(tbl, lo, hi);\n}\n\n/* Sets", "    sfxz_MakeZtbl(tbl, lo, hi);\n}\n#pragma opt_propagation reset\n\n/* Sets")],
 "dead_off": [(F, "#pragma opt_dead_assignments off\n" + F), ("    sfxz_MakeZtbl(tbl, lo, hi);\n}\n\n/* Sets", "    sfxz_MakeZtbl(tbl, lo, hi);\n}\n#pragma opt_dead_assignments reset\n\n/* Sets")],
 "li_off": [(F, "#pragma opt_loop_invariants off\n" + F), ("    sfxz_MakeZtbl(tbl, lo, hi);\n}\n\n/* Sets", "    sfxz_MakeZtbl(tbl, lo, hi);\n}\n#pragma opt_loop_invariants reset\n\n/* Sets")],
 "lt_off": [(F, "#pragma opt_lifetimes off\n" + F), ("    sfxz_MakeZtbl(tbl, lo, hi);\n}\n\n/* Sets", "    sfxz_MakeZtbl(tbl, lo, hi);\n}\n#pragma opt_lifetimes reset\n\n/* Sets")],
 "str_off": [(F, "#pragma opt_strength_reduction off\n" + F), ("    sfxz_MakeZtbl(tbl, lo, hi);\n}\n\n/* Sets", "    sfxz_MakeZtbl(tbl, lo, hi);\n}\n#pragma opt_strength_reduction reset\n\n/* Sets")],
}
SCORE = ["fn_803D22F4"]
