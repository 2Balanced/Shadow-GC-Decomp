# Wave 44: RtIntersectionSphereTriangle (fn_8047B720): the edge test with block-local scalars, the
# edge scaled and subtracted in place, in declaration orders (do scalars follow their declaration
# order with copy propagation on, as they do with it off in Rt2dStroke?). Per-edge rows with
# build/t/rp.py (edges at 0x538, 0x5a8, 0x618).
import os, itertools
SCORE = ["fn_8047B720"]
BS = chr(92)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RtIntersection.c"), encoding="utf-8").read()
_a = _src.index("#define R5EDGETEST(p, q, r)")
_b = _src.index("/* RtIntersectionSphereTriangle:", _a)
OLD = _src[_a:_b]
def mac(decl, lines):
    L = [d for d in decl] + lines
    return "#define R5EDGETEST(p, q, r) " + BS + "\n    { " + BS + "\n" + "".join("        " + l + " " + BS + "\n" for l in L) + "    }\n\n"
TEST = ["if (sq > radiusSq && sq < nx * (r).x + ny * (r).y + nz * (r).z) {", "    return 0;", "}"]
FORMS = {
 # separate edge, projection, closest point
 "sep": ("xyzuvwabct", ["ex = (q).x - (p).x;", "ey = (q).y - (p).y;", "ez = (q).z - (p).z;",
         "tt = (ex * (p).x + ey * (p).y + ez * (p).z) / (ex * ex + ey * ey + ez * ez);",
         "px = ex * tt;", "py = ey * tt;", "pz = ez * tt;",
         "ny = (p).y - py;", "nx = (p).x - px;", "nz = (p).z - pz;", "sq = nx * nx + ny * ny + nz * nz;"]),
 # scaled in place
 "inp": ("xyzabct", ["ex = (q).x - (p).x;", "ey = (q).y - (p).y;", "ez = (q).z - (p).z;",
         "tt = (ex * (p).x + ey * (p).y + ez * (p).z) / (ex * ex + ey * ey + ez * ez);",
         "ex *= tt;", "ey *= tt;", "ez *= tt;",
         "ny = (p).y - ey;", "nx = (p).x - ex;", "nz = (p).z - ez;", "sq = nx * nx + ny * ny + nz * nz;"]),
}
D = {"x": "f32 ex;", "y": "f32 ey;", "z": "f32 ez;", "u": "f32 px;", "v": "f32 py;", "w": "f32 pz;", "a": "f32 nx;", "b": "f32 ny;", "c": "f32 nz;", "t": "f32 tt; f32 sq;"}
import random
random.seed(44)
REPL = {}
for fk, (vars_, lines) in FORMS.items():
    orders = set()
    orders.add(vars_)
    orders.add(vars_[::-1])
    while len(orders) < 40:
        l = list(vars_); random.shuffle(l); orders.add("".join(l))
    for o in sorted(orders):
        REPL[fk + "_" + o] = [(OLD, mac([D[k] for k in o], lines + TEST))]
