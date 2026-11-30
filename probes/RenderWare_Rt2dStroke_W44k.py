# Wave 44: the path stroke (fn_80476CF8), copy propagation off: both positions through scalars
# (W44i's F3, declared x, pos.x, y, pos.y) and the second side's colour through scalars declared
# factor, sums, products (W44f).
import os, itertools, importlib.util
def _load(n):
    p = os.path.join(os.path.dirname(__file__), n + ".py")
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load("RenderWare_Rt2dStroke_W44c"); _f = _load("RenderWare_Rt2dStroke_W44f"); _i = _load("RenderWare_Rt2dStroke_W44i")
SCORE = ["fn_80476CF8"]
REPL = {}
for b in ("acbd", "cadb", "abcd"):
    for form in ("F3", "F6", "F7"):
        for co in ("tcd", "tdc", "ctd"):
            REPL["%s_%s_%s" % (form, b, co)] = [(_m.POS0, _i.pos(0, "-", "outer", form, "acbd")), (_m.POS1, _i.pos(1, "+", "inner", form, b)), (_m.COL1, _f.col(1, "bottom", co, 1))]
