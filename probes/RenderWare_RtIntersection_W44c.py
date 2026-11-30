# Wave 44: RtIntersectionSphereTriangle (fn_8047B720): the first edge's test (0x538): scalar forms
# (dot products as variables or not, in-place or separate products and differences), statement
# orders within the three vector steps, and declaration orders, sampled. Run with build/t/rs.py.
import os, itertools, random, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_RtIntersection_W44.py")
_s = importlib.util.spec_from_file_location("w44", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_8047B720"]
D = dict(_m.D, t="f32 tt;", s="f32 sq;", d="f32 d1;", e="f32 d2;")
def build(rng):
    dots = rng.choice([0, 1, 2])
    inpl = rng.choice([0, 1, 2])   # 0 separate, 1 scale in place, 2 scale and subtract in place
    E = ["ex = (q).x - (p).x;", "ey = (q).y - (p).y;", "ez = (q).z - (p).z;"]
    rng.shuffle(E)
    vars_ = list("xyzts")
    if dots == 0:
        T = ["tt = (ex * (p).x + ey * (p).y + ez * (p).z) / (ex * ex + ey * ey + ez * ez);"]
    elif dots == 1:
        T = ["d1 = ex * (p).x + ey * (p).y + ez * (p).z;", "d2 = ex * ex + ey * ey + ez * ez;", "tt = d1 / d2;"]; vars_ += list("de")
    else:
        T = ["tt = ex * (p).x + ey * (p).y + ez * (p).z;", "tt /= ex * ex + ey * ey + ez * ez;"]
    if inpl == 0:
        P = ["px = ex * tt;", "py = ey * tt;", "pz = ez * tt;"]; N = ["nx = (p).x - px;", "ny = (p).y - py;", "nz = (p).z - pz;"]; vars_ += list("uvwabc"); n = ("nx", "ny", "nz")
    elif inpl == 1:
        P = ["ex *= tt;", "ey *= tt;", "ez *= tt;"]; N = ["nx = (p).x - ex;", "ny = (p).y - ey;", "nz = (p).z - ez;"]; vars_ += list("abc"); n = ("nx", "ny", "nz")
    else:
        P = ["ex *= tt;", "ey *= tt;", "ez *= tt;"]; N = ["ex = (p).x - ex;", "ey = (p).y - ey;", "ez = (p).z - ez;"]; n = ("ex", "ey", "ez")
    rng.shuffle(P); rng.shuffle(N)
    tail = ["sq = %s * %s + %s * %s + %s * %s;" % (n[0], n[0], n[1], n[1], n[2], n[2]),
            "if (sq > radiusSq && sq < %s * (r).x + %s * (r).y + %s * (r).z) {" % n, "    return 0;", "}"]
    rng.shuffle(vars_)
    return [D[k] for k in vars_], E + T + P + N + tail
def GEN():
    rng = random.Random(44044)
    seen = set()
    while len(seen) < 7000:
        decl, lines = build(rng)
        key = "|".join(decl + lines)
        if key in seen: continue
        seen.add(key)
        yield key, [(_m.OLD, _m.mac(decl, lines))]
