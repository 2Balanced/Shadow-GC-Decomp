# Wave 44: the path stroke (fn_80476CF8) with contraction off and propagation on (regime "c" of
# W44c: positions as single expressions match): texture coordinates and shaded colours through
# scalar temporaries in their declaration orders. Scored per region with build/t/rp.py.
import os, itertools, importlib.util
def _load(n):
    p = os.path.join(os.path.dirname(__file__), n + ".py")
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load("RenderWare_Rt2dStroke_W44c"); _d = _load("RenderWare_Rt2dStroke_W44d"); _f = _load("RenderWare_Rt2dStroke_W44f")
SCORE = ["fn_80476CF8"]
I = "                "
BASE = list(_m.PR["c"]) + [(_m.POS0, _m.pos("postmp", 0, "-", "outer")), (_m.POS1, _m.pos("postmp", 1, "+", "inner"))]
def uv(v, side, order, form):
    V = "vertex[%d]" % v
    D = {"t": "f32 t;\n", "a": "f32 du;\n", "b": "f32 dv;\n", "c": "f32 u;\n", "d": "f32 v;\n"}
    out = "".join(I + D[k] for k in order) + "\n" + I + "t = node->dist * scale;\n"
    if form == "two":
        out += I + "du = brush->d%s.uv.x * t;\n" % side + I + "dv = brush->d%s.uv.y * t;\n" % side
        out += I + "u = brush->%s.uv.x + du;\n" % side + I + "v = brush->%s.uv.y + dv;\n" % side
    else:
        out += I + "u = brush->%s.uv.x + brush->d%s.uv.x * t;\n" % (side, side) + I + "v = brush->%s.uv.y + brush->d%s.uv.y * t;\n" % (side, side)
    out += I + "%s.u = u;\n" % V + I + "%s.v = v;\n" % V
    return out
REPL = {"base": BASE}
for order in itertools.permutations("tabcd"):
    REPL["uv_two_" + "".join(order)] = BASE + [(_d.UV0, uv(0, "top", order, "two"))]
for order in itertools.permutations("tcd"):
    REPL["uv_one_" + "".join(order)] = BASE + [(_d.UV0, uv(0, "top", "".join(order), "one"))]
for which in ("top", "bot"):
    for order in itertools.permutations("tdc"):
        for scal in (0, 1):
            REPL["col_%s_%s_%d" % (which, "".join(order), scal)] = BASE + ([(_m.COL0, _f.col(0, "top", order, scal))] if which == "top" else [(_m.COL1, _f.col(1, "bottom", order, scal))])
