# Wave 44: the path stroke (fn_80476CF8): the flat colour written in place with locals for green,
# blue and alpha (retail loads them into r4-r6 in that order, then red into r0).
import os, itertools
SCORE = ["fn_80476CF8"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dStroke.c"), encoding="utf-8").read()
CALL0 = """                R5VertexSetRGBA(&vertex[0], brush->colorCache.red, brush->colorCache.green,
                                brush->colorCache.blue, brush->colorCache.alpha);
"""
CALL1 = CALL0.replace("vertex[0]", "vertex[1]")
assert CALL0 in _src and CALL1 in _src
ANCH = "/* Strokes a path with a brush:"
def both(fmt):
    return [(CALL0, fmt.replace("@", "0")), (CALL1, fmt.replace("@", "1"))]
REPL = {}
REPL["gba"] = both("""                {
                    u8 g = brush->colorCache.green;
                    u8 b = brush->colorCache.blue;
                    u8 a = brush->colorCache.alpha;

                    vertex[@].color.red = brush->colorCache.red;
                    vertex[@].color.green = g;
                    vertex[@].color.blue = b;
                    vertex[@].color.alpha = a;
                }
""")
REPL["gbar"] = both("""                {
                    u8 g = brush->colorCache.green;
                    u8 b = brush->colorCache.blue;
                    u8 a = brush->colorCache.alpha;
                    u8 r = brush->colorCache.red;

                    vertex[@].color.red = r;
                    vertex[@].color.green = g;
                    vertex[@].color.blue = b;
                    vertex[@].color.alpha = a;
                }
""")
REPL["struct"] = both("                vertex[@].color = brush->colorCache;\n")
REPL["structtmp"] = both("                {\n                    RwRGBA c = brush->colorCache;\n\n                    vertex[@].color = c;\n                }\n")
REPL["tmpfields"] = both("""                {
                    RwRGBA c;

                    c = brush->colorCache;
                    vertex[@].color.red = c.red;
                    vertex[@].color.green = c.green;
                    vertex[@].color.blue = c.blue;
                    vertex[@].color.alpha = c.alpha;
                }
""")
H = """static inline void R5VertexSetColor(RwIm3DVertex *vertex, const RwRGBA *c) {
    u8 g = c->green;
    u8 b = c->blue;
    u8 a = c->alpha;

    vertex->color.red = c->red;
    vertex->color.green = g;
    vertex->color.blue = b;
    vertex->color.alpha = a;
}

"""
REPL["hptr"] = [(ANCH, H + ANCH)] + both("                R5VertexSetColor(&vertex[@], &brush->colorCache);\n")
H2 = """static inline void R5SetRGBA(RwRGBA *c, u8 r, u8 g, u8 b, u8 a) {
    c->red = r;
    c->green = g;
    c->blue = b;
    c->alpha = a;
}

"""
REPL["hcol"] = [(ANCH, H2 + ANCH)] + both("                R5SetRGBA(&vertex[@].color, brush->colorCache.red, brush->colorCache.green,\n                          brush->colorCache.blue, brush->colorCache.alpha);\n")
