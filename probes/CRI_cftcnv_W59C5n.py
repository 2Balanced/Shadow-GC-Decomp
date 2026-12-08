"""cftcnv wave 59 (C5): fn_8040977C and fn_804091B4 under the optimizer pragmas (retail keeps zero
in r29 although it is 0; ours folds it into the asm as li)."""
SCORE = ["fn_8040977C", "fn_804091B4"]
F77 = "void fn_8040977C(CftDst *dst, CftArg *arg) {\n"
E77 = "/* SFX's conversion callback"
F91 = "void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n"
E91 = "/* The packed-input twin of fn_804091B4"
REPL = {"base": []}
for k, (on, off) in {
    "prop": ("#pragma opt_propagation off", "#pragma opt_propagation reset"),
    "cse": ("#pragma opt_common_subs off", "#pragma opt_common_subs reset"),
    "li": ("#pragma opt_loop_invariants off", "#pragma opt_loop_invariants reset"),
    "lt": ("#pragma opt_lifetimes off", "#pragma opt_lifetimes reset"),
    "dc": ("#pragma opt_dead_code off", "#pragma opt_dead_code reset"),
    "da": ("#pragma opt_dead_assignments off", "#pragma opt_dead_assignments reset"),
    "sr": ("#pragma opt_strength_reduction off", "#pragma opt_strength_reduction reset"),
    "ur": ("#pragma opt_unroll_loops off", "#pragma opt_unroll_loops reset"),
    "ol1": ("#pragma optimization_level 1", "#pragma optimization_level reset"),
    "ol2": ("#pragma optimization_level 2", "#pragma optimization_level reset"),
    "ol3": ("#pragma optimization_level 3", "#pragma optimization_level reset"),
    "peep": ("#pragma peephole off", "#pragma peephole reset"),
    "sch": ("#pragma scheduling off", "#pragma scheduling reset"),
    "prop_cse": ("#pragma opt_propagation off\n#pragma opt_common_subs off", "#pragma opt_propagation reset\n#pragma opt_common_subs reset"),
}.items():
    REPL[k] = [(F77, on + "\n" + F77), (E77, off + "\n" + E77), (F91, on + "\n" + F91), (E91, off + "\n" + E91)]
