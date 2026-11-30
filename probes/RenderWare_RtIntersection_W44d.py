# Wave 44: RtIntersectionSphereTriangle (fn_8047B720): the second and third edges through block
# scalars in an order that matches them (W44b); the first edge's scalars declared at function
# scope, interleaved at random with the function's other float locals, in W44c's forms.
# Run with build/t/rs.py (edges at 0x538, 0x5a8, 0x618).
import os, itertools, random, importlib.util
def _load(n):
    p = os.path.join(os.path.dirname(__file__), n + ".py")
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load("RenderWare_RtIntersection_W44"); _c = _load("RenderWare_RtIntersection_W44c")
SCORE = ["fn_8047B720"]
BS = chr(92)
_src = _m._src
FDECL_A = _src.index("    RwV3d a;\n    RwV3d b;\n    RwV3d c;\n    f32 dist;")
FDECL_B = _src.index("    a.x = v0->x - sphere->center.x;")
FDECL = _src[FDECL_A:FDECL_B]
CALLS = "    R5EDGETEST(a, b, c)\n    R5EDGETEST(b, c, a)\n    R5EDGETEST(c, a, b)\n"
assert CALLS in _src
vars_, lines = _m.FORMS["sep"]
EDGE23 = _m.mac([_m.D[k] for k in "tavxyzubcw"], lines + _m.TEST)
def mac1(lines):
    return "#define R5EDGETEST1(p, q, r) " + BS + "\n    { " + BS + "\n" + "".join("        " + l + " " + BS + "\n" for l in lines) + "    }\n\n"
BASEF = ["RwV3d a;", "RwV3d b;", "RwV3d c;", "f32 dist;", "f32 radiusSq;", "f32 aSq;", "f32 bSq;", "f32 cSq;"]
def GEN():
    rng = random.Random(440)
    seen = set()
    while len(seen) < 6000:
        decl, lines1 = _c.build(rng)
        mode = rng.choice(["fn", "fn", "blk"])
        if mode == "fn":
            f = list(BASEF)
            for d in decl:
                f.insert(rng.randint(0, len(f)), d)
            fdecl = "".join("    " + x + "\n" for x in f) + "\n"
            m1 = mac1(lines1)
        else:
            fdecl = "".join("    " + x + "\n" for x in BASEF) + "\n"
            m1 = mac1(decl + lines1)
        key = fdecl + m1
        if key in seen: continue
        seen.add(key)
        yield key, [(_m.OLD, EDGE23 + m1), (FDECL, fdecl), (CALLS, CALLS.replace("R5EDGETEST(a, b, c)", "R5EDGETEST1(a, b, c)"))]
