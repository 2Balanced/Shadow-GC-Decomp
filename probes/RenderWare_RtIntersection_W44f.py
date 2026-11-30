# Wave 44: RtIntersectionSphereTriangle (fn_8047B720): the first edge with each component's
# product and difference in place or in a variable of its own (retail: the y product stays in the
# edge's register, x and z take others), at function or block scope, sampled.
# Run with build/t/rs.py (edges at 0x538, 0x5a8, 0x618).
import os, itertools, random, importlib.util
def _load(n):
    p = os.path.join(os.path.dirname(__file__), n + ".py")
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_d = _load("RenderWare_RtIntersection_W44d"); _c = _d._c; _m = _d._m
SCORE = ["fn_8047B720"]
def build(rng):
    E = ["ex = (q).x - (p).x;", "ey = (q).y - (p).y;", "ez = (q).z - (p).z;"]
    rng.shuffle(E)
    vars_ = ["f32 ex;", "f32 ey;", "f32 ez;", "f32 tt;", "f32 sq;"]
    T = ["tt = (ex * (p).x + ey * (p).y + ez * (p).z) / (ex * ex + ey * ey + ez * ez);"]
    P = []; N = []; n = {}
    for k in "xyz":
        pm = rng.choice([0, 1])
        if pm == 0:
            P.append("p%s = e%s * tt;" % (k, k)); vars_.append("f32 p%s;" % k); pv = "p" + k
        else:
            P.append("e%s *= tt;" % k); pv = "e" + k
        nm = rng.choice([0, 1])
        if nm == 0:
            N.append("n%s = (p).%s - %s;" % (k, k, pv)); vars_.append("f32 n%s;" % k); n[k] = "n" + k
        else:
            N.append("%s = (p).%s - %s;" % (pv, k, pv)); n[k] = pv
    rng.shuffle(P); rng.shuffle(N)
    tail = ["sq = %s * %s + %s * %s + %s * %s;" % (n["x"], n["x"], n["y"], n["y"], n["z"], n["z"]),
            "if (sq > radiusSq && sq < %s * (r).x + %s * (r).y + %s * (r).z) {" % (n["x"], n["y"], n["z"]), "    return 0;", "}"]
    rng.shuffle(vars_)
    return vars_, E + T + P + N + tail
def GEN():
    rng = random.Random(44011)
    seen = set()
    while len(seen) < 9000:
        decl, lines1 = build(rng)
        if rng.random() < 0.6:
            f = list(_d.BASEF)
            for d in decl:
                f.insert(rng.randint(0, len(f)), d)
            fdecl = "".join("    " + x + "\n" for x in f) + "\n"
            m1 = _d.mac1(lines1)
        else:
            fdecl = "".join("    " + x + "\n" for x in _d.BASEF) + "\n"
            m1 = _d.mac1(decl + lines1)
        key = fdecl + m1
        if key in seen: continue
        seen.add(key)
        yield key, [(_m.OLD, _d.EDGE23 + m1), (_d.FDECL, fdecl), (_d.CALLS, _d.CALLS.replace("R5EDGETEST(a, b, c)", "R5EDGETEST1(a, b, c)"))]
