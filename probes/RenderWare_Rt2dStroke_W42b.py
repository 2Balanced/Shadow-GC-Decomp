# Wave 42: Rt2dPathStroke (fn_80476CF8): the vertex colour set through an inline helper
# (arguments evaluated before the stores).
ANCH = "/* Strokes a path with a brush:"
HELPER = {
    "u8": """static void VertexSetRGBA(RwIm3DVertex *vertex, u8 red, u8 green, u8 blue, u8 alpha) {
    vertex->color.red = red;
    vertex->color.green = green;
    vertex->color.blue = blue;
    vertex->color.alpha = alpha;
}

""",
    "s32": """static void VertexSetRGBA(RwIm3DVertex *vertex, s32 red, s32 green, s32 blue, s32 alpha) {
    vertex->color.red = red;
    vertex->color.green = green;
    vertex->color.blue = blue;
    vertex->color.alpha = alpha;
}

""",
    "u32": """static void VertexSetRGBA(RwIm3DVertex *vertex, u32 red, u32 green, u32 blue, u32 alpha) {
    vertex->color.red = red;
    vertex->color.green = green;
    vertex->color.blue = blue;
    vertex->color.alpha = alpha;
}

""",
}
FLAT = """                vertex[%d].color.red = brush->colorCache.red;
                vertex[%d].color.green = brush->colorCache.green;
                vertex[%d].color.blue = brush->colorCache.blue;
                vertex[%d].color.alpha = brush->colorCache.alpha;"""
SHADE = """                vertex[%d].color.red = col.red;
                vertex[%d].color.green = col.green;
                vertex[%d].color.blue = col.blue;
                vertex[%d].color.alpha = col.alpha;"""
REPL = {"base": []}
for hk, hv in HELPER.items():
    flat = []
    shade = []
    for v in (0, 1):
        flat.append((FLAT % (v, v, v, v), "                VertexSetRGBA(&vertex[%d], brush->colorCache.red, brush->colorCache.green, brush->colorCache.blue, brush->colorCache.alpha);" % v))
        shade.append((SHADE % (v, v, v, v), "                VertexSetRGBA(&vertex[%d], col.red, col.green, col.blue, col.alpha);" % v))
    REPL["flat_" + hk] = [(ANCH, hv + ANCH)] + flat
    REPL["shade_" + hk] = [(ANCH, hv + ANCH)] + shade
    REPL["both_" + hk] = [(ANCH, hv + ANCH)] + flat + shade
SCORE = ["fn_80476CF8"]
