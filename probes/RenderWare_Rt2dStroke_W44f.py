# Wave 44: the path stroke (fn_80476CF8): where the interpolation factor is declared among the
# block's locals (after the colour temporaries, between them), and scalar temporaries instead of
# RwRGBAReal ones, for each side. Scored per region with build/t/rp.py.
import os, itertools, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_Rt2dStroke_W44c.py")
_s = importlib.util.spec_from_file_location("w44c", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_80476CF8"]
I = "                "
names = ("red", "green", "blue", "alpha")
def col(v, side, order, scal):
    C = "vertex[%d].color" % v
    D = {"t": I + "f32 t;\n", "d": I + "RwRGBAReal delta;\n", "c": I + "RwRGBAReal col;\n"}
    if scal:
        D["d"] = "".join(I + "f32 d%s;\n" % n[0] for n in names)
        D["c"] = "".join(I + "f32 c%s;\n" % n[0] for n in names)
        dn = lambda n: "d" + n[0]; cn = lambda n: "c" + n[0]
    else:
        dn = lambda n: "delta." + n; cn = lambda n: "col." + n
    out = "".join(D[k] for k in order) + "\n" + I + "t = node->dist * scale;\n"
    out += "".join(I + "%s = brush->d%s.col.%s * t;\n" % (dn(n), side, n) for n in names)
    out += "".join(I + "%s = brush->%s.col.%s + %s;\n" % (cn(n), side, n, dn(n)) for n in names)
    out += "".join(I + "%s.%s = %s;\n" % (C, n, cn(n)) for n in names)
    return out
REPL = {}
for which in ("top", "bot"):
    for order in itertools.permutations("tdc"):
        for scal in (0, 1):
            rep = []
            if which == "top": rep.append((_m.COL0, col(0, "top", order, scal)))
            else: rep.append((_m.COL1, col(1, "bottom", order, scal)))
            REPL["%s_%s_%d" % (which, "".join(order), scal)] = rep
