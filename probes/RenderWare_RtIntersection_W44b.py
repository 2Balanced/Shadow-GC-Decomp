# Wave 44: RtIntersectionSphereTriangle (fn_8047B720): the edge test with block-local scalars
# (W44: their declaration order moves the float registers with copy propagation on): every order
# of the in-place form, a sample of the separate form. Run with build/t/rs.py, per-edge rows
# (edges at 0x538, 0x5a8, 0x618).
import os, itertools, random, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_RtIntersection_W44.py")
_s = importlib.util.spec_from_file_location("w44", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_8047B720"]
def GEN():
    vars_, lines = _m.FORMS["inp"]
    for o in itertools.permutations(vars_):
        yield "inp_" + "".join(o), [(_m.OLD, _m.mac([_m.D[k] for k in o], lines + _m.TEST))]
    vars_, lines = _m.FORMS["sep"]
    random.seed(4444)
    seen = set()
    while len(seen) < 3000:
        l = list(vars_); random.shuffle(l); o = "".join(l)
        if o in seen: continue
        seen.add(o)
        yield "sep_" + o, [(_m.OLD, _m.mac([_m.D[k] for k in o], lines + _m.TEST))]
