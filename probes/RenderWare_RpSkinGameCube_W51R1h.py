"""Wave 51 (R1): fn_8044DE74 under scoped pragmas (its inlined fn_8044DD1C keeps retail's dead
bone counter only with strength reduction off)."""
import itertools, os
SCORE = ["fn_8044DE74"]
SRC = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"), encoding="utf-8").read()
SIG = "R2Atomic *fn_8044DE74(R2Atomic *atomic, R2GxNodeData *node) {"
a = SRC.index(SIG)
b = SRC.index("\n}\n", a) + 3
FN = SRC[a:b]
PR = ["opt_strength_reduction", "opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_loop_invariants", "opt_dead_assignments"]
REPL = {"cur": []}
for n in (1, 2, 3):
    for c in itertools.combinations(PR, n):
        if n == 3 and "opt_strength_reduction" not in c:
            continue
        pre = "".join("#pragma %s off\n" % p for p in c)
        post = "".join("#pragma %s reset\n" % p for p in c)
        REPL["+".join(x[4:] for x in c)] = [(FN, pre + FN + post)]
