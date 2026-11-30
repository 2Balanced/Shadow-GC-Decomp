# Wave 43: the leaf colour (fn_8048DAC8), standalone and inlined into the palette fill
# (fn_8048F1E4): declaration orders and forms of its locals.
import itertools, os
NL = chr(10)
SCORE = ["fn_8048DAC8", "fn_8048F1E4"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwPaletteQuantize.c"), encoding="utf-8").read()
HEAD = "void fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) {"
_a = _src.index(HEAD)
_b = _src.index(NL + "}" + NL, _a) + 3
OLD = _src[_a:_b]
TAIL = """    color->red = 255;
    if (r < 255) {
        color->red = r;
    }
    color->green = 255;
    if (g < 255) {
        color->green = g;
    }
    color->blue = 255;
    if (b < 255) {
        color->blue = b;
    }
    color->alpha = 255;
    if (a < 255) {
        color->alpha = a;
    }
}
"""
CONV = """    r = (s32)(255.99f * c.red);
    g = (s32)(255.99f * c.green);
    b = (s32)(255.99f * c.blue);
    a = (s32)(255.99f * c.alpha);
"""
SCALE = """    c.red = leaf->r * recip;
    c.green = leaf->g * recip;
    c.blue = leaf->b * recip;
    c.alpha = leaf->a * recip;
    fn_8048D85C(&c);
"""
D = {"c": "    RwRGBAReal c;\n", "f": "    f32 recip;\n", "i": "    s32 r, g, b, a;\n"}
REPL = {}
for perm in itertools.permutations("cfi"):
    for init in ("stmt", "decl"):
        decls = "".join(D[k] for k in perm)
        if init == "decl":
            decls = decls.replace("    f32 recip;\n", "    f32 recip = 1.0f / leaf->weight;\n")
            pre = ""
        else:
            pre = "    recip = 1.0f / leaf->weight;\n"
        REPL["%s_%s" % ("".join(perm), init)] = [(OLD, HEAD + NL + decls + NL + pre + SCALE + CONV + NL + TAIL)]
# the four channel integers declared one per line in the order of their use, or reversed
for order in ("rgba", "abgr"):
    decls = "    RwRGBAReal c;\n    f32 recip = 1.0f / leaf->weight;\n" + "".join("    s32 %s;\n" % ch for ch in order)
    REPL["ints_" + order] = [(OLD, HEAD + NL + decls + NL + SCALE + CONV + NL + TAIL)]
for order in itertools.permutations("rgba"):
    for pre in ("cf", "fc"):
        head = {"cf": "    RwRGBAReal c;\n    f32 recip = 1.0f / leaf->weight;\n", "fc": "    f32 recip = 1.0f / leaf->weight;\n    RwRGBAReal c;\n"}[pre]
        for pos in ("after", "before"):
            ints = "".join("    s32 %s;\n" % ch for ch in order)
            decls = head + ints if pos == "after" else ints + head
            REPL["i_%s_%s_%s" % ("".join(order), pre, pos)] = [(OLD, HEAD + NL + decls + NL + SCALE + CONV + NL + TAIL)]
