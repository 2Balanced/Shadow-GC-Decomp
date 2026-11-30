"""Wave 43: fn_80464814 with `#pragma opt_lifetimes off` (the size takes retail's r31) and
declaration orders of its locals and of the normals' tables."""
import os
import random
import itertools

SCORE = ["fn_80464814"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpInterpolatorGameCube.c"),
            encoding="utf-8").read()
_a = _src.index("void fn_80464814(RpGeometry *geometry, RxGCInstanceHeader *header, RpInterpolator *interpolator) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
L = {"s": "    u32 size;\n", "a": "    RpMorphTarget *start;\n", "b": "    RpMorphTarget *end;\n",
     "x": "    u32 extra;\n", "f": "    f32 scale;\n", "o": "    void *out;\n", "d": "    RxGCVertexDesc *desc;\n",
     "g": "    register u32 gqr;\n"}
DECL = "".join(L[k] for k in "sabxfodg")
assert DECL in FN
T0 = ("            u8 scales[5] = { 0, 6, 0, 14, 0 };\n            u8 sizes[5] = { 1, 1, 2, 2, 4 };\n"
      "            u8 types[5] = { 4, 6, 5, 7, 0 };\n")
assert T0 in FN
TL = ["            u8 scales[5] = { 0, 6, 0, 14, 0 };\n", "            u8 sizes[5] = { 1, 1, 2, 2, 4 };\n",
      "            u8 types[5] = { 4, 6, 5, 7, 0 };\n"]


def v(o, t=(0, 1, 2)):
    fn = FN.replace(DECL, "".join(L[k] for k in o), 1).replace(T0, "".join(TL[i] for i in t), 1)
    return [(FN, "#pragma opt_lifetimes off\n" + fn + "#pragma opt_lifetimes reset\n")]


REPL = {"cur": [], "life": v("sabxfodg")}
rnd = random.Random(4314)
perms = ["".join(p) for p in itertools.permutations("abxfodg")]
rnd.shuffle(perms)
for p in perms[:40]:
    REPL["s_" + p] = v("s" + p)
for t in itertools.permutations((0, 1, 2)):
    REPL["t_" + "".join(map(str, t))] = v("sabxfodg", t)
