"""cftcnv wave 60 (C5): fn_804091B4/fn_8040977C under optimizewithasm off and the asm-related
pragmas (retail keeps its asm body unscheduled: extrwi + slwi are not merged)."""
SCORE = ["fn_8040977C", "fn_804091B4"]
F77 = "void fn_8040977C(CftDst *dst, CftArg *arg) {\n"
E77 = "/* SFX's conversion callback"
F91 = "void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n"
E91 = "/* The packed-input twin of fn_804091B4"
REPL = {"base": []}
for k, (on, off) in {
    "owa": ("#pragma optimizewithasm off", "#pragma optimizewithasm reset"),
    "owa_on": ("#pragma optimizewithasm on", "#pragma optimizewithasm reset"),
    "owa_sch": ("#pragma optimizewithasm off\n#pragma scheduling off", "#pragma optimizewithasm reset\n#pragma scheduling reset"),
    "owa_peep": ("#pragma optimizewithasm off\n#pragma peephole off", "#pragma optimizewithasm reset\n#pragma peephole reset"),
}.items():
    REPL[k] = [(F77, on + "\n" + F77), (E77, off + "\n" + E77), (F91, on + "\n" + F91), (E91, off + "\n" + E91)]
