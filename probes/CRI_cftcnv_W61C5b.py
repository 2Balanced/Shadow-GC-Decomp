"""cftcnv wave 61 (C5): optimizewithasm on again (hypothesis: retail's asm body is the scheduler's
output, the forwardable pairs hidden from the forward peephole by the input order)."""
SCORE = ["fn_804091B4", "fn_8040977C"]
P91 = "#pragma optimizewithasm off\nvoid fn_804091B4("
P77 = "#pragma optimizewithasm off\nvoid fn_8040977C("
REPL = {"base": [], "on91": [(P91, "void fn_804091B4(")], "on77": [(P77, "void fn_8040977C(")]}
# Results (rows, pprobe): on91 378, on77 343 (base 299): optimizewithasm on is far worse in both.
