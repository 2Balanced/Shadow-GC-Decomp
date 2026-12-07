# Wave 56 (C6): fn_803CEA60 (create) under scoped optimizer pragmas: retail keeps the expanded pan
# setters' MAX test with the clamped value in a register (as opt_propagation off does in
# fn_803CE78C's wait loops).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
F = "/* Create: one RNARES, A-RAM ring and AX voice per channel. */\n"
a = SRC.index(F)
e = SRC.index("/* AX voice drop callback: forgets the voice. */")
FN = SRC[a:e]
REPL = {}
for p in ("opt_propagation", "opt_dead_assignments", "opt_common_subs", "opt_lifetimes", "opt_loop_invariants",
          "opt_strength_reduction"):
    REPL[p] = [(FN, "#pragma %s off\n" % p + FN + "#pragma %s reset\n" % p)]
REPL["prop_dead"] = [(FN, "#pragma opt_propagation off\n#pragma opt_dead_assignments off\n" + FN +
                      "#pragma opt_dead_assignments reset\n#pragma opt_propagation reset\n")]
SCORE = ["fn_803CEA60"]
