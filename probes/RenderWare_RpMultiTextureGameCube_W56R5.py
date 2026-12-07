"""Wave 56 (R5): fn_804A6F8C, scoped optimizer pragmas and the GQR value forms (register-blind
scoring with build/t/cmpobj.py)."""
SCORE = ["fn_804A6F8C"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
HEAD = "void fn_804A6F8C(RwGameCubeInstance *instance, RwGameCubeDisplayList *list,\n                 RwGameCubeVertexFormat *format) {\n"
a = src.index(HEAD)
b = src.index("\n}\n", a) + 3
F = src[a:b]
def prag(names, body=F):
    pre = "".join("#pragma %s off\n" % n for n in names)
    post = "".join("#pragma %s reset\n" % n for n in names)
    return pre + body + post
P = ["opt_lifetimes", "opt_propagation", "opt_common_subs", "opt_dead_assignments", "opt_loop_invariants", "opt_strength_reduction"]
REPL = {}
REPL["base"] = []
for p in P:
    REPL[p] = [(F, prag([p]))]
import itertools
for p, q in itertools.combinations(P, 2):
    REPL[p[4:9] + "_" + q[4:9]] = [(F, prag([p, q]))]
NOREG = F.replace("    register u32 gqr", "    u32 gqr")
REPL["noreg"] = [(F, NOREG)]
REPL["noreg_life"] = [(F, prag(["opt_lifetimes"], NOREG))]
REPL["noreg_prop"] = [(F, prag(["opt_propagation"], NOREG))]
