"""Wave 43: fn_80475260 (Rt2dPathClose) with `#pragma opt_dead_assignments off` (22 -> 16 rows)
and the declaration orders of its floats."""
import os
import itertools

SCORE = ["fn_80475260"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dPath.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dPath *fn_80475260(Rt2dPath *path) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
O = {"s": "    RwV2d start;\n", "x": "    f32 dx;\n", "y": "    f32 dy;\n"}
OD = "".join(O[k] for k in "sxy")
I = {"x": "        f32 sumX;\n", "y": "        f32 sumY;\n", "c": "        f32 scale;\n"}
ID = "".join(I[k] for k in "xyc")
assert OD in FN and ID in FN


def v(o, i, prag="opt_dead_assignments"):
    fn = FN.replace(OD, "".join(O[k] for k in o), 1).replace(ID, "".join(I[k] for k in i), 1)
    if prag:
        fn = "#pragma %s off\n" % prag + fn + "#pragma %s reset\n" % prag
    return [(FN, fn)]


REPL = {"cur": []}
for o in itertools.permutations("sxy"):
    for i in itertools.permutations("xyc"):
        REPL["d_%s_%s" % ("".join(o), "".join(i))] = v("".join(o), "".join(i))
