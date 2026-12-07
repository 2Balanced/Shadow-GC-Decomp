# Wave 56 (C6): fn_803CE78C, opt_propagation off with other shapes of the wait.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
F = "void fn_803CE78C(AxrnaHn *hn, int sw) {\n"
a = SRC.index(F)
e = SRC.index("/* Destroy. */")
FN = SRC[a:e]
W = "static void axrna_wait(int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n    }\n}\n"
assert W in SRC
REPL = {
 "prop": [(FN, "#pragma opt_propagation off\n" + FN + "#pragma opt_propagation reset\n")],
 "wprop": [(W, "#pragma opt_propagation off\n" + W + "#pragma opt_propagation reset\n")],
 "wdead": [(W, "#pragma opt_dead_assignments off\n" + W + "#pragma opt_dead_assignments reset\n")],
 "wlife": [(W, "#pragma opt_lifetimes off\n" + W + "#pragma opt_lifetimes reset\n")],
 "wcse": [(W, "#pragma opt_common_subs off\n" + W + "#pragma opt_common_subs reset\n")],
 "wlinv": [(W, "#pragma opt_loop_invariants off\n" + W + "#pragma opt_loop_invariants reset\n")],
 "wstr": [(W, "#pragma opt_strength_reduction off\n" + W + "#pragma opt_strength_reduction reset\n")],
}
SCORE = ["fn_803CE78C"]
