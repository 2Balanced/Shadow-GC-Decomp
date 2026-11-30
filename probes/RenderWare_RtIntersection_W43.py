# Wave 43: RtIntersectionSphereTriangle (fn_8047B720): the edge tests written with comma-expression
# vector macros (one statement per vector operation), in the statement orders of the edge, the
# projection and the closest point.
import itertools, os
SCORE = ["fn_8047B720"]
BS = chr(92)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RtIntersection.c"), encoding="utf-8").read()
_a = _src.index("#define R5EDGETEST(p, q, r)")
_b = _src.index("/* RtIntersectionSphereTriangle:", _a)
OLD = _src[_a:_b]
def mac(lines):
    return "#define R5EDGETEST(p, q, r) " + BS + "\n    { " + BS + "\n" + "".join("        " + l + " " + BS + "\n" for l in lines) + "    }\n\n"
SUB = "(e.x = (q).x - (p).x, e.y = (q).y - (p).y, e.z = (q).z - (p).z);"
T = "t = R5DOT(e, p) / R5DOT(e, e);"
SCALE = "(proj.x = e.x * t, proj.y = e.y * t, proj.z = e.z * t);"
NEAR = "(near.x = (p).x - proj.x, near.y = (p).y - proj.y, near.z = (p).z - proj.z);"
NEARYX = "(near.y = (p).y - proj.y, near.x = (p).x - proj.x, near.z = (p).z - proj.z);"
TEST = ["nearSq = R5DOT(near, near);", "if (nearSq > radiusSq && nearSq < R5DOT(near, r)) {", "    return 0;", "}"]
REPL = {}
for nk, n in {"xyz": NEAR, "yxz": NEARYX}.items():
    REPL["comma_" + nk] = [(OLD, mac([SUB, T, SCALE, n] + TEST))]
# statement-per-component forms with the near vector in xyz order and the scaled edge as a product
REPL["plain_xyz"] = [(OLD, mac(["e.x = (q).x - (p).x;", "e.y = (q).y - (p).y;", "e.z = (q).z - (p).z;", T,
                                "proj.x = e.x * t;", "proj.y = e.y * t;", "proj.z = e.z * t;",
                                "near.x = (p).x - proj.x;", "near.y = (p).y - proj.y;", "near.z = (p).z - proj.z;"] + TEST))]
# the projection subtracted in place
REPL["inplace"] = [(OLD, mac(["e.x = (q).x - (p).x;", "e.y = (q).y - (p).y;", "e.z = (q).z - (p).z;", T,
                              "near.x = (p).x - e.x * t;", "near.y = (p).y - e.y * t;", "near.z = (p).z - e.z * t;"] + TEST))]
REPL["inplace_comma"] = [(OLD, mac([SUB, T, "(near.x = (p).x - e.x * t, near.y = (p).y - e.y * t, near.z = (p).z - e.z * t);"] + TEST))]
