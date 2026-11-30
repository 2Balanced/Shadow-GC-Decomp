# Wave 44: the perspective frustum (fn_804842C8): W44b's scalars with each doubled component in
# place or in a variable of its own (retail doubles right.z in its register and gives the doubled
# x and y saved registers), sampled declaration orders. Run with build/t/rs.py, then climb.py.
import os, random, re, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_RwCamera_W44c.py")
_s = importlib.util.spec_from_file_location("w44c", _p); _c = importlib.util.module_from_spec(_s); _s.loader.exec_module(_c)
_m = _c._m
SCORE = ["fn_804842C8"]
HEAD = _m.scal(_c.HEAD_OLD)
LOOP = _m.scal(_c.LOOP_OLD)
OLD = "@@never@@"
def variant(rng):
    names = list(_m.NAMES)
    d = {}
    for v in ("right", "up"):
        for k in "XYZ":
            if rng.random() < 0.5:
                d[v + k] = v + "2" + k; names.append(v + "2" + k)
            else:
                d[v + k] = v + k
    form = rng.choice(["mul", "muleq"])
    def dbl(v, k):
        t = d[v + k]
        if t == v + k and form == "muleq": return "%s *= 2.0f;" % t
        return "%s = 2.0f * %s%s;" % (t, v, k)
    mid = ["corners[0] = temp;"] + [dbl("right", k) for k in "XYZ"] + ["temp.%s = temp.%s - %s;" % (k.lower(), k.lower(), d["right" + k]) for k in "XYZ"]
    mid += ["corners[1] = temp;"] + [dbl("up", k) for k in "XYZ"] + ["temp.%s = temp.%s - %s;" % (k.lower(), k.lower(), d["up" + k]) for k in "XYZ"]
    mid += ["corners[2] = temp;"] + ["temp.%s = temp.%s + %s;" % (k.lower(), k.lower(), d["right" + k]) for k in "XYZ"] + ["corners[3] = temp;", ""]
    rng.shuffle(names)
    decl = "".join("    f32 %s;\n" % n for n in names)
    return decl, "".join(("    " + b if b else "") + "\n" for b in mid)
def pairs(decl, mid):
    return [(_m.D_OLD, "@@D@@"), (_c.HEAD_OLD, HEAD), (_c.MID_OLD, mid), (_c.LOOP_OLD, LOOP), ("@@D@@", decl)]
def GEN():
    rng = random.Random(4408)
    seen = set()
    while len(seen) < 8000:
        decl, mid = variant(rng)
        k = decl + "\n\n" + mid
        if k in seen: continue
        seen.add(k)
        yield k, pairs(decl, mid)
PAIRS = lambda decl, mid: pairs(decl, mid.lstrip(chr(10)))
