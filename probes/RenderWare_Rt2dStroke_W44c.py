# Wave 44: the path stroke (fn_80476CF8): shapes of the side positions and the shaded colours, with
# floating-point contraction and copy propagation on and off (retail has no fused multiply-add in
# this file; the path file beside it has twenty).
import os, itertools
SCORE = ["fn_80476CF8"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dStroke.c"), encoding="utf-8").read()
def blk(start, end, frm=0):
    a = _src.index(start, frm); b = _src.index(end, a) + len(end)
    return a, _src[a:b]
PA0, POS0 = blk("            {\n                RwV2d offset;", "vertex[0].objVertex.z = z;\n            }\n")
PA1, POS1 = blk("            {\n                RwV2d offset;", "vertex[1].objVertex.z = z;\n            }\n", PA0 + 10)
CA0, COL0 = blk("                f32 t = node->dist * scale;\n                RwRGBAReal delta;", "vertex[0].color.alpha = col.alpha;\n")
CA1, COL1 = blk("                f32 t = node->dist * scale;\n                RwRGBAReal delta;", "vertex[1].color.alpha = col.alpha;\n", CA0 + 10)
PRA = "#pragma opt_propagation off\nRt2dPath *fn_80476CF8("
PRB = "#pragma opt_propagation reset\n\n/* Rt2dPathStroke. */"
assert PRA in _src and PRB in _src
def pos(kind, v, op, w):
    I = "                "
    V = "vertex[%d].objVertex" % v
    if kind == "expr":
        return "            {\n" + I + "%s.x = node->pos.x %s node->normal.x * %s;\n" % (V, op, w) + I + "%s.y = node->pos.y %s node->normal.y * %s;\n" % (V, op, w) + I + "%s.z = z;\n            }\n" % V
    if kind == "postmp":
        return "            {\n" + I + "RwV2d pos;\n\n" + I + "pos.x = node->pos.x %s node->normal.x * %s;\n" % (op, w) + I + "pos.y = node->pos.y %s node->normal.y * %s;\n" % (op, w) + I + "%s.x = pos.x;\n" % V + I + "%s.y = pos.y;\n" % V + I + "%s.z = z;\n            }\n" % V
    if kind == "one":
        return "            {\n" + I + "RwV2d v;\n\n" + I + "v.x = node->normal.x * %s;\n" % w + I + "v.y = node->normal.y * %s;\n" % w + I + "v.x = node->pos.x %s v.x;\n" % op + I + "v.y = node->pos.y %s v.y;\n" % op + I + "%s.x = v.x;\n" % V + I + "%s.y = v.y;\n" % V + I + "%s.z = z;\n            }\n" % V
    if kind == "inpl":
        return "            {\n" + I + "RwV2d v;\n\n" + I + "v.x = node->normal.x;\n" + I + "v.y = node->normal.y;\n" + I + "v.x *= %s;\n" % w + I + "v.y *= %s;\n" % w + I + "v.x = node->pos.x %s v.x;\n" % op + I + "v.y = node->pos.y %s v.y;\n" % op + I + "%s.x = v.x;\n" % V + I + "%s.y = v.y;\n" % V + I + "%s.z = z;\n            }\n" % V
    if kind == "xy":
        return "            {\n" + I + "f32 x;\n" + I + "f32 y;\n\n" + I + "x = node->pos.x %s node->normal.x * %s;\n" % (op, w) + I + "y = node->pos.y %s node->normal.y * %s;\n" % (op, w) + I + "%s.x = x;\n" % V + I + "%s.y = y;\n" % V + I + "%s.z = z;\n            }\n" % V
def col(kind, v, side):
    I = "                "
    C = "vertex[%d].color" % v
    names = ("red", "green", "blue", "alpha")
    if kind == "expr":
        return I + "f32 t = node->dist * scale;\n\n" + "".join(I + "%s.%s = brush->%s.col.%s + brush->d%s.col.%s * t;\n" % (C, n, side, n, side, n) for n in names)
    if kind == "coltmp":
        return I + "f32 t = node->dist * scale;\n" + I + "RwRGBAReal col;\n\n" + "".join(I + "col.%s = brush->%s.col.%s + brush->d%s.col.%s * t;\n" % (n, side, n, side, n) for n in names) + "".join(I + "%s.%s = col.%s;\n" % (C, n, n) for n in names)
    if kind == "one":
        return I + "f32 t = node->dist * scale;\n" + I + "RwRGBAReal col;\n\n" + "".join(I + "col.%s = brush->d%s.col.%s * t;\n" % (n, side, n) for n in names) + "".join(I + "col.%s = brush->%s.col.%s + col.%s;\n" % (n, side, n, n) for n in names) + "".join(I + "%s.%s = col.%s;\n" % (C, n, n) for n in names)
PR = {
 "p": [],
 "pc": [(PRA, "#pragma fp_contract off\n" + PRA), (PRB, "#pragma fp_contract reset\n" + PRB)],
 "c": [(PRA, PRA.replace("opt_propagation", "fp_contract")), (PRB, PRB.replace("opt_propagation", "fp_contract"))],
 "n": [(PRA, PRA.replace("#pragma opt_propagation off\n", "")), (PRB, PRB.replace("#pragma opt_propagation reset\n", ""))],
}
REPL = {}
for pk in ("cur", "expr", "postmp", "one", "inpl", "xy"):
    for ck in ("cur", "expr", "coltmp", "one"):
        for prk, pr in PR.items():
            rep = list(pr)
            if pk != "cur":
                rep += [(POS0, pos(pk, 0, "-", "outer")), (POS1, pos(pk, 1, "+", "inner"))]
            if ck != "cur":
                rep += [(COL0, col(ck, 0, "top")), (COL1, col(ck, 1, "bottom"))]
            REPL["%s_%s_%s" % (pk, ck, prk)] = rep
