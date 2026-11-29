# Wave 42: Rt2dPathStroke (fn_80476CF8): the flat colour set through an inline helper with byte
# parameters; the 24 orders of its parameters.
import itertools
ANCH = "/* Strokes a path with a brush:"
FLAT = """                vertex[%d].color.red = brush->colorCache.red;
                vertex[%d].color.green = brush->colorCache.green;
                vertex[%d].color.blue = brush->colorCache.blue;
                vertex[%d].color.alpha = brush->colorCache.alpha;"""
REPL = {}
for perm in itertools.permutations(["red", "green", "blue", "alpha"]):
    sig = ", ".join("u8 %s" % p for p in perm)
    helper = "static void VertexSetRGBA(RwIm3DVertex *vertex, %s) {\n" % sig + "".join(
        "    vertex->color.%s = %s;\n" % (c, c) for c in ["red", "green", "blue", "alpha"]) + "}\n\n"
    args = ", ".join("brush->colorCache.%s" % p for p in perm)
    rep = [(ANCH, helper + ANCH)]
    for v in (0, 1):
        rep.append((FLAT % (v, v, v, v), "                VertexSetRGBA(&vertex[%d], %s);" % (v, args)))
    REPL["p_" + "".join(p[0] for p in perm)] = rep
SCORE = ["fn_80476CF8"]
