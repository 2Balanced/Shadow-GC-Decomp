"""Wave 59 (R3): fn_804754F4's halving sums in a vector local of their own (sum.x, sum.y) instead
of the chord's ax and ay."""
import re
SCORE = ["fn_804754F4"]
src = open("src/RenderWare/Rt2dPath.c", encoding="utf-8").read()
a = src.index("            RwV2d left[4];\n            RwV2d right[4];\n            RwV2d mid;\n")
b = src.index("            left[0] = p[0];\n", a)
OLD = src[a:b]
HB = OLD.split("\n\n", 1)[1]
HS = re.sub(r"\bax\b", "sum.x", re.sub(r"\bay\b", "sum.y", HB))
DECL = ["            RwV2d left[4];\n", "            RwV2d right[4];\n", "            RwV2d mid;\n"]
P0 = "#pragma opt_propagation off\n"
P1 = "#pragma opt_propagation reset\n"
PR = {"prop": [], "none": [(P0, ""), (P1, "")],
      "dead": [(P0, "#pragma opt_dead_assignments off\n"), (P1, "#pragma opt_dead_assignments reset\n")]}
REPL = {}
for k in range(4):
    d = DECL[:k] + ["            RwV2d sum;\n"] + DECL[k:]
    for pn, pp in PR.items():
        REPL["s%d_%s" % (k, pn)] = [(OLD, "".join(d) + "\n" + HS)] + pp
