"""Wave 53 (agent G5): fn_80025E2C, pragmas with the propagation pragma (13 rows)."""
SCORE = ["fn_80025E2C"]
P = "#pragma opt_propagation off\nextern \"C\" bool fn_80025E2C"
R = "#pragma opt_propagation reset\n"
REPL = {"cur": []}
for pr in ["opt_lifetimes off", "opt_common_subs off", "opt_loop_invariants off", "opt_dead_assignments off", "opt_pointer_analysis on", "opt_strength_reduction off", "scheduling off", "opt_dead_code off"]:
    n = pr.split()[0]
    REPL[n] = [(P, "#pragma %s\n" % pr + P), (R, R + "#pragma %s reset\n" % n)]
REPL["noprop"] = [(P, "extern \"C\" bool fn_80025E2C"), (R, "")]
