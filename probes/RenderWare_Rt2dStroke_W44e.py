# Wave 44: the path stroke (fn_80476CF8): the shaded colours of the two sides varied separately
# (retail keeps the interpolation factor in f7 on the first side and f4 on the second, and loads
# each converted byte before the store of the one before it), in both regimes of W44c/W44d.
# Scored per region with build/t/rp.py.
import os, itertools, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_Rt2dStroke_W44c.py")
_s = importlib.util.spec_from_file_location("w44c", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_80476CF8"]
_src = _m._src
I = "                "
names = ("red", "green", "blue", "alpha")
ANCH = "/* Strokes a path with a brush:"
DECLT = "        f32 halfwidth;\n"
def col(v, side, sums, tk, st):
    C = "vertex[%d].color" % v
    T = {"blk": "t", "fn": "t", "expr": "(node->dist * scale)"}[tk]
    out = ""
    if tk == "blk": out += I + "f32 t = node->dist * scale;\n"
    if sums == "two":
        out += I + "RwRGBAReal delta;\n" + I + "RwRGBAReal col;\n\n"
        if tk == "fn": out += I + "t = node->dist * scale;\n"
        out += "".join(I + "delta.%s = brush->d%s.col.%s * %s;\n" % (n, side, n, T) for n in names)
        out += "".join(I + "col.%s = brush->%s.col.%s + delta.%s;\n" % (n, side, n, n) for n in names)
    elif sums == "one":
        out += I + "RwRGBAReal col;\n\n"
        if tk == "fn": out += I + "t = node->dist * scale;\n"
        out += "".join(I + "col.%s = brush->d%s.col.%s * %s;\n" % (n, side, n, T) for n in names)
        out += "".join(I + "col.%s = brush->%s.col.%s + col.%s;\n" % (n, side, n, n) for n in names)
    elif sums == "expr":
        out += I + "RwRGBAReal col;\n\n"
        if tk == "fn": out += I + "t = node->dist * scale;\n"
        out += "".join(I + "col.%s = brush->%s.col.%s + brush->d%s.col.%s * %s;\n" % (n, side, n, side, n, T) for n in names)
    if st == "direct":
        out += "".join(I + "%s.%s = col.%s;\n" % (C, n, n) for n in names)
    elif st == "helper":
        out += I + "R5VertexSetRGBA(&vertex[%d], col.red, col.green, col.blue, col.alpha);\n" % v
    elif st == "tmp4":
        out += I + "{\n" + "".join(I + "    u8 %s = col.%s;\n" % (n[0], n) for n in names) + "\n" + "".join(I + "    %s.%s = %s;\n" % (C, n, n[0]) for n in names) + I + "}\n"
    elif st == "tmp3":
        out += I + "{\n" + "".join(I + "    u8 %s = col.%s;\n" % (n[0], n) for n in names[1:]) + "\n" + I + "    %s.red = col.red;\n" % C + "".join(I + "    %s.%s = %s;\n" % (C, n, n[0]) for n in names[1:]) + I + "}\n"
    elif st == "tmp4r":
        out += I + "{\n" + "".join(I + "    u8 %s = col.%s;\n" % (n[0], n) for n in reversed(names)) + "\n" + "".join(I + "    %s.%s = %s;\n" % (C, n, n[0]) for n in names) + I + "}\n"
    return out
REGS = {"p": (list(_m.PR["p"]), None), "c": (list(_m.PR["c"]), "postmp")}
REPL = {}
for rk, (pr, pk) in REGS.items():
    for which in ("top", "bot"):
        for sums in ("two", "one", "expr"):
            for tk in ("blk", "fn", "expr"):
                for st in ("direct", "helper", "tmp4", "tmp3", "tmp4r"):
                    rep = list(pr)
                    if pk: rep += [(_m.POS0, _m.pos(pk, 0, "-", "outer")), (_m.POS1, _m.pos(pk, 1, "+", "inner"))]
                    if which == "top": rep.append((_m.COL0, col(0, "top", sums, tk, st)))
                    else: rep.append((_m.COL1, col(1, "bottom", sums, tk, st)))
                    if tk == "fn": rep.append((DECLT, DECLT + "        f32 t;\n"))
                    REPL["%s_%s_%s_%s_%s" % (rk, which, sums, tk, st)] = rep
