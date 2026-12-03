"""Wave 51 (R1): fn_8044D344 under scoped pragmas."""
import itertools, os
SCORE = ["fn_8044D344"]
SRC = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"), encoding="utf-8").read()
SIG = "void fn_8044D344(R2Matrix *out, R2Skin *skin, R2Matrix *ltm, R2HAnimHierarchy *hierarchy) {"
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
