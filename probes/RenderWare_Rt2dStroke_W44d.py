# Wave 44: the path stroke (fn_80476CF8) with floating-point contraction off and copy propagation
# on (the side positions then match as single expressions): shapes of the shaded colours, the
# texture coordinates and the flat colour.
import os, itertools, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_Rt2dStroke_W44c.py")
_s = importlib.util.spec_from_file_location("w44c", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_80476CF8"]
_src = _m._src
blk = _m.blk
UA0, UV0 = blk("                f32 t = node->dist * scale;\n                RwV2d delta;", "vertex[0].v = uv.y;\n")
UA1, UV1 = blk("                f32 t = node->dist * scale;\n                RwV2d delta;", "vertex[1].v = uv.y;\n", UA0 + 10)
FA0, FL0 = blk("                {\n                    u8 g = brush->colorCache.green;", "vertex[0].color.alpha = a;\n                }\n")
FA1, FL1 = blk("                {\n                    u8 g = brush->colorCache.green;", "vertex[1].color.alpha = a;\n                }\n", FA0 + 10)
I = "                "
names = ("red", "green", "blue", "alpha")
def col(kind, v, side):
    C = "vertex[%d].color" % v
    if kind in ("expr", "coltmp", "one"):
        return _m.col(kind, v, side)
    if kind == "exprnt":
        return "".join(I + "%s.%s = brush->%s.col.%s + brush->d%s.col.%s * (node->dist * scale);\n" % (C, n, side, n, side, n) for n in names)
    if kind == "u8tmp":
        return I + "f32 t = node->dist * scale;\n" + "".join(I + "u8 %s = brush->%s.col.%s + brush->d%s.col.%s * t;\n" % (n[0], side, n, side, n) for n in names) + "\n" + "".join(I + "%s.%s = %s;\n" % (C, n, n[0]) for n in names)
    if kind == "s32tmp":
        return I + "f32 t = node->dist * scale;\n" + "".join(I + "s32 %s = brush->%s.col.%s + brush->d%s.col.%s * t;\n" % (n[0], side, n, side, n) for n in names) + "\n" + "".join(I + "%s.%s = %s;\n" % (C, n, n[0]) for n in names)
def uv(kind, v, side):
    V = "vertex[%d]" % v
    if kind == "expr":
        return I + "f32 t = node->dist * scale;\n\n" + I + "%s.u = brush->%s.uv.x + brush->d%s.uv.x * t;\n" % (V, side, side) + I + "%s.v = brush->%s.uv.y + brush->d%s.uv.y * t;\n" % (V, side, side)
    if kind == "exprnt":
        return I + "%s.u = brush->%s.uv.x + brush->d%s.uv.x * (node->dist * scale);\n" % (V, side, side) + I + "%s.v = brush->%s.uv.y + brush->d%s.uv.y * (node->dist * scale);\n" % (V, side, side)
    if kind == "tmp":
        return I + "f32 t = node->dist * scale;\n" + I + "RwV2d uv;\n\n" + I + "uv.x = brush->%s.uv.x + brush->d%s.uv.x * t;\n" % (side, side) + I + "uv.y = brush->%s.uv.y + brush->d%s.uv.y * t;\n" % (side, side) + I + "%s.u = uv.x;\n" % V + I + "%s.v = uv.y;\n" % V
    if kind == "xy":
        return I + "f32 t = node->dist * scale;\n" + I + "f32 u = brush->%s.uv.x + brush->d%s.uv.x * t;\n" % (side, side) + I + "f32 v = brush->%s.uv.y + brush->d%s.uv.y * t;\n\n" % (side, side) + I + "%s.u = u;\n" % V + I + "%s.v = v;\n" % V
def flat(kind, v):
    C = "vertex[%d].color" % v
    if kind == "direct":
        return "".join(I + "%s.%s = brush->colorCache.%s;\n" % (C, n, n) for n in names)
    if kind == "helper":
        return I + "R5VertexSetRGBA(&vertex[%d], brush->colorCache.red, brush->colorCache.green,\n" % v + I + "                brush->colorCache.blue, brush->colorCache.alpha);\n"
REPL = {}
for pk in ("postmp", "xy", "expr"):
    for ck in ("cur", "expr", "coltmp", "one", "exprnt", "u8tmp", "s32tmp"):
        for uk in ("cur", "expr", "exprnt", "tmp", "xy"):
            for fk in ("cur", "direct", "helper"):
                rep = list(_m.PR["c"])
                rep += [(_m.POS0, _m.pos(pk, 0, "-", "outer")), (_m.POS1, _m.pos(pk, 1, "+", "inner"))]
                if ck != "cur": rep += [(_m.COL0, col(ck, 0, "top")), (_m.COL1, col(ck, 1, "bottom"))]
                if uk != "cur": rep += [(UV0, uv(uk, 0, "top")), (UV1, uv(uk, 1, "bottom"))]
                if fk != "cur": rep += [(FL0, flat(fk, 0)), (FL1, flat(fk, 1))]
                REPL["%s_%s_%s_%s" % (pk, ck, uk, fk)] = rep
