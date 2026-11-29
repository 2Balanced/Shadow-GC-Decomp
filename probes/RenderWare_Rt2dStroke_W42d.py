# Wave 42: Rt2dPathStroke (fn_80476CF8): the flat colour read through a pointer to const.
ANCH = "/* Strokes a path with a brush:"
FLAT = """                vertex[%d].color.red = brush->colorCache.red;
                vertex[%d].color.green = brush->colorCache.green;
                vertex[%d].color.blue = brush->colorCache.blue;
                vertex[%d].color.alpha = brush->colorCache.alpha;"""
HELP = """static void VertexSetColor(RwIm3DVertex *vertex, const RwRGBA *color) {
    vertex->color.red = color->red;
    vertex->color.green = color->green;
    vertex->color.blue = color->blue;
    vertex->color.alpha = color->alpha;
}

"""
HELP2 = """static void VertexSetColor(RwRGBA *target, const RwRGBA *color) {
    target->red = color->red;
    target->green = color->green;
    target->blue = color->blue;
    target->alpha = color->alpha;
}

"""
REPL = {"base": []}
def flat(fmt):
    return [(FLAT % (v, v, v, v), fmt.replace("@", str(v))) for v in (0, 1)]
REPL["helper"] = [(ANCH, HELP + ANCH)] + flat("                VertexSetColor(&vertex[@], &brush->colorCache);")
REPL["helper2"] = [(ANCH, HELP2 + ANCH)] + flat("                VertexSetColor(&vertex[@].color, &brush->colorCache);")
REPL["local"] = flat("""                {
                    const RwRGBA *color = &brush->colorCache;

                    vertex[@].color.red = color->red;
                    vertex[@].color.green = color->green;
                    vertex[@].color.blue = color->blue;
                    vertex[@].color.alpha = color->alpha;
                }""")
SCORE = ["fn_80476CF8"]
