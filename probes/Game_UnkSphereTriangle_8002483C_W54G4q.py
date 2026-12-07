"""Wave 54 (agent G4): fn_80025E2C: pragma pairs on the wave 52 shape."""
import itertools
SCORE = ["fn_80025E2C"]
P = "#pragma opt_propagation off\nextern \"C\" bool fn_80025E2C"
R = "#pragma opt_propagation reset\n"
PR = ["opt_lifetimes off", "opt_common_subs off", "opt_loop_invariants off", "opt_dead_assignments off",
      "opt_pointer_analysis on", "opt_strength_reduction off", "opt_dead_code off", "opt_unroll_loops off"]
REPL = {"cur": []}
for a, b in itertools.combinations(PR, 2):
    n = a.split()[0] + "+" + b.split()[0]
    REPL[n] = [(P, "#pragma %s\n#pragma %s\n" % (a, b) + P), (R, R + "#pragma %s reset\n#pragma %s reset\n" % (a.split()[0], b.split()[0]))]
for a, b in itertools.combinations(PR, 2):
    n = "np:" + a.split()[0] + "+" + b.split()[0]
    REPL[n] = [(P, "#pragma %s\n#pragma %s\nextern \"C\" bool fn_80025E2C" % (a, b)), (R, "#pragma %s reset\n#pragma %s reset\n" % (a.split()[0], b.split()[0]))]
