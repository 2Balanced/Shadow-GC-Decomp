"""Wave 59 (R3): the @N count of fn_804754F4 with both lines written out: the dead-assignment
pragma, a dead assignment, the unused flat-line helper."""
SCORE = ["fn_804754F4"]
P0 = "#pragma opt_dead_assignments off\nvoid fn_804754F4("
P1 = "#pragma opt_dead_assignments reset\n"
CALL2 = "            fn_804754F4(sub, right, depth);\n"
REPL = {
    "nopragma": [(P0, "void fn_804754F4("), (P1, "")],
    "nopragma_dead": [(P0, "void fn_804754F4("), (P1, ""), (CALL2, CALL2 + "            ay = 0.0f;\n")],
    "pragma_dead": [(CALL2, CALL2 + "            ay = 0.0f;\n")],
}
# The last sum of each variable kept a web without the pragma: the product as the variable's last
# value (the product is a temporary in any case).
NP = [(P0, "void fn_804754F4("), (P1, "")]
L2X = "            left[2].x = 0.5f * ax;\n"
L2X_P = "            ax = 0.5f * ax;\n            left[2].x = ax;\n"
L2X_Q = "            ax *= 0.5f;\n            left[2].x = ax;\n"
L3Y = "            left[3].y = 0.5f * ay;\n"
L3Y_P = "            ay = 0.5f * ay;\n            left[3].y = ay;\n"
L3Y_Q = "            ay *= 0.5f;\n            left[3].y = ay;\n"
REPL["np_both"] = NP + [(L2X, L2X_P), (L3Y, L3Y_P)]
REPL["np_both_q"] = NP + [(L2X, L2X_Q), (L3Y, L3Y_Q)]
REPL["np_ax"] = NP + [(L2X, L2X_P)]
REPL["np_ay"] = NP + [(L3Y, L3Y_P)]
REPL["pr_both"] = [(L2X, L2X_P), (L3Y, L3Y_P)]
# Other optimizer pragmas instead of opt_dead_assignments.
for pname in ("opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_dead_code"):
    REPL["pg_" + pname] = [(P0, "#pragma %s off\nvoid fn_804754F4(" % pname),
                           (P1, "#pragma %s reset\n" % pname)]
