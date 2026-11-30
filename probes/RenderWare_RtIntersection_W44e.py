# Wave 44: RtIntersectionSphereTriangle (fn_8047B720): the first edge's scalars at function scope
# (W44d: 8 rows), more samples of their places among the function's float locals.
# Run with build/t/rs.py (edges at 0x538, 0x5a8, 0x618).
import os, itertools, random, importlib.util
def _load(n):
    p = os.path.join(os.path.dirname(__file__), n + ".py")
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_d = _load("RenderWare_RtIntersection_W44d"); _c = _d._c; _m = _d._m
SCORE = ["fn_8047B720"]
def GEN():
    rng = random.Random(4401)
    seen = set()
    while len(seen) < 9000:
        decl, lines1 = _c.build(rng)
        f = list(_d.BASEF)
        for d in decl:
            f.insert(rng.randint(0, len(f)), d)
        fdecl = "".join("    " + x + "\n" for x in f) + "\n"
        m1 = _d.mac1(lines1)
        key = fdecl + m1
        if key in seen: continue
        seen.add(key)
        yield key, [(_m.OLD, _d.EDGE23 + m1), (_d.FDECL, fdecl), (_d.CALLS, _d.CALLS.replace("R5EDGETEST(a, b, c)", "R5EDGETEST1(a, b, c)"))]
