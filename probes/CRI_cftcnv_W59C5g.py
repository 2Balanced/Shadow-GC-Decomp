"""cftcnv wave 59 (C5): fn_80408740 under the scheduling pragmas and back-end pragmas."""
SCORE = ["fn_80408740"]
FN = "void fn_80408740(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2) {\n"
END = "/* The alpha table of the second luminance-key mode"
REPL = {"base": []}
for k, (on, off) in {
    "s_once": ("#pragma scheduling once", "#pragma scheduling reset"),
    "s_twice": ("#pragma scheduling twice", "#pragma scheduling reset"),
    "s_off": ("#pragma scheduling off", "#pragma scheduling reset"),
    "s_601": ("#pragma scheduling 601", "#pragma scheduling reset"),
    "s_604": ("#pragma scheduling 604", "#pragma scheduling reset"),
    "s_750": ("#pragma scheduling 750", "#pragma scheduling reset"),
    "peep_off": ("#pragma peephole off", "#pragma peephole reset"),
    "unroll_off": ("#pragma opt_unroll_loops off", "#pragma opt_unroll_loops reset"),
    "ol3": ("#pragma optimization_level 3", "#pragma optimization_level reset"),
    "ol2": ("#pragma optimization_level 2", "#pragma optimization_level reset"),
    "osize": ("#pragma optimize_for_size on", "#pragma optimize_for_size reset"),
}.items():
    REPL[k] = [(FN, on + "\n" + FN), (END, off + "\n" + END)]
