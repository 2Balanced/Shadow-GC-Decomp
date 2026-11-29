# Wave 42: Rt2dPathStroke (fn_80476CF8): the flat colour as a copy through RwRGBA pointers.
ANCH = "/* Strokes a path with a brush:"
FLAT = """                vertex[%d].color.red = brush->colorCache.red;
                vertex[%d].color.green = brush->colorCache.green;
                vertex[%d].color.blue = brush->colorCache.blue;
                vertex[%d].color.alpha = brush->colorCache.alpha;"""
HELP_FN = """static void RGBAAssign(RwRGBA *target, const RwRGBA *source) {
    *target = *source;
}

"""
HELP_FN2 = """static void RGBAAssign(RwRGBA *target, RwRGBA *source) {
    *target = *source;
}

"""
REPL = {"base": []}
def flat(fmt):
    return [(FLAT % (v, v, v, v), fmt % (v, v)) for v in (0, 1)]
REPL["ptrlocal"] = flat("                { RwRGBA *c = &vertex[%d].color; *c = brush->colorCache; (void)%d; }")
REPL["ptrboth"] = flat("                { RwRGBA *c = &vertex[%d].color; const RwRGBA *s = &brush->colorCache; *c = *s; (void)%d; }")
REPL["macro"] = flat("                (*(&vertex[%d].color) = *(&brush->colorCache)); (void)%d;")
REPL["fn"] = [(ANCH, HELP_FN + ANCH)] + flat("                RGBAAssign(&vertex[%d].color, &brush->colorCache); (void)%d;")
REPL["fn2"] = [(ANCH, HELP_FN2 + ANCH)] + flat("                RGBAAssign(&vertex[%d].color, &brush->colorCache); (void)%d;")
SCORE = ["fn_80476CF8"]
