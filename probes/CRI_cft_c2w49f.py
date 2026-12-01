SYMBOLS = {}
BODIES = {}
_A = "/* Keys alpha from the Y bytes"
_E = "/* Inverts the 3x3"
REPL = {}
for p in ["opt_propagation off", "opt_common_subs off", "opt_lifetimes off", "opt_dead_assignments off", "opt_loop_invariants off", "opt_strength_reduction off", "opt_pointer_analysis on", "opt_unroll_loops off"]:
    nm = p.split()[0]
    REPL[nm] = [(_A, "#pragma %s\n%s" % (p, _A)), (_E, "#pragma %s reset\n%s" % (nm, _E))]
SCORE = ["fn_8040A30C"]
