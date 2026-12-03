import os
F0 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
i = F0.index("void fn_80409E1C(Float32 (*tbl)[4]) {")
j = F0.index("\n}\n", i) + 3
OLD = F0[i:j]
PR = ["opt_common_subs", "opt_loop_invariants", "opt_propagation", "opt_strength_reduction", "opt_lifetimes", "opt_dead_assignments"]
REPL = {}
for p in PR:
    REPL[p] = [(OLD, "#pragma %s off\n%s#pragma %s reset\n" % (p, OLD, p))]
for a in range(len(PR)):
    for b in range(a + 1, len(PR)):
        REPL[PR[a] + "+" + PR[b]] = [(OLD, "#pragma %s off\n#pragma %s off\n%s#pragma %s reset\n#pragma %s reset\n" % (PR[a], PR[b], OLD, PR[a], PR[b]))]
SCORE = ["fn_80409E1C"]
