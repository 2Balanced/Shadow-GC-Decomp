"""cftcnv wave 60 (C5): with optimizewithasm off (now in the source), each optimizer pragma on top:
GC/2.7 still forwards extrwi/clrlwi into the following slwi of the asm body (rlwinm r18,r16,20,..
where retail keeps slwi r18,r9,4)."""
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
    "ol0": ("#pragma optimization_level 0", "#pragma optimization_level reset"),
    "ol1": ("#pragma optimization_level 1", "#pragma optimization_level reset"),
    "ol2": ("#pragma optimization_level 2", "#pragma optimization_level reset"),
    "peep": ("#pragma peephole off", "#pragma peephole reset"),
    "sch": ("#pragma scheduling off", "#pragma scheduling reset"),
    "pa": ("#pragma opt_pointer_analysis on", "#pragma opt_pointer_analysis reset"),
    "osz": ("#pragma optimize_for_size on", "#pragma optimize_for_size reset"),
}.items():
    REPL[k] = [(F77, on + "\n" + F77), (E77, off + "\n" + E77), (F91, on + "\n" + F91), (E91, off + "\n" + E91)]
