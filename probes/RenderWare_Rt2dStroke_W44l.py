# Wave 44: the path stroke (fn_80476CF8), copy propagation off: the shaded colour's converted bytes
# (retail: red r4, green r0, blue r4, alpha r0, as if converted and stored two at a time).
import os, itertools
SCORE = ["fn_80476CF8"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dStroke.c"), encoding="utf-8").read()
I = "                "
names = ("red", "green", "blue", "alpha")
ST0 = "".join(I + "vertex[0].color.%s = col.%s;\n" % (n, n) for n in names)
ST1 = "".join(I + "vertex[1].color.%s = c%s;\n" % (n, n[0]) for n in names)
assert ST0 in _src and ST1 in _src, (ST0 in _src, ST1 in _src)
ANCH = "/* Strokes a path with a brush:"
def forms(v, src):
    C = "vertex[%d].color" % v
    f = {}
    f["pair_u8"] = I + "{\n" + I + "    u8 r = %s;\n" % src("red") + I + "    u8 g = %s;\n\n" % src("green") + I + "    %s.red = r;\n" % C + I + "    %s.green = g;\n" % C + I + "}\n" + I + "{\n" + I + "    u8 b = %s;\n" % src("blue") + I + "    u8 a = %s;\n\n" % src("alpha") + I + "    %s.blue = b;\n" % C + I + "    %s.alpha = a;\n" % C + I + "}\n"
    f["pair_s32"] = f["pair_u8"].replace("u8 ", "s32 ")
    f["rev_pairs"] = I + "{\n" + I + "    u8 g = %s;\n\n" % src("green") + I + "    %s.red = %s;\n" % (C, src("red")) + I + "    %s.green = g;\n" % C + I + "}\n" + I + "{\n" + I + "    u8 a = %s;\n\n" % src("alpha") + I + "    %s.blue = %s;\n" % (C, src("blue")) + I + "    %s.alpha = a;\n" % C + I + "}\n"
    f["tmp4_s32"] = I + "{\n" + "".join(I + "    s32 %s = %s;\n" % (n[0], src(n)) for n in names) + "\n" + "".join(I + "    %s.%s = %s;\n" % (C, n, n[0]) for n in names) + I + "}\n"
    f["h4"] = I + "R5VertexSetRGBA(&vertex[%d], %s, %s, %s, %s);\n" % (v, src("red"), src("green"), src("blue"), src("alpha"))
    f["h4i"] = I + "R5VertexSetRGBAInt(&vertex[%d], %s, %s, %s, %s);\n" % (v, src("red"), src("green"), src("blue"), src("alpha"))
    f["h4cast"] = I + "R5VertexSetRGBA(&vertex[%d], (u8)%s, (u8)%s, (u8)%s, (u8)%s);\n" % (v, src("red"), src("green"), src("blue"), src("alpha"))
    f["h2"] = I + "R5SetRG(&%s, %s, %s);\n" % (C, src("red"), src("green")) + I + "R5SetBA(&%s, %s, %s);\n" % (C, src("blue"), src("alpha"))
    f["s32cast"] = "".join(I + "%s.%s = (s32)%s;\n" % (C, n, src(n)) for n in names)
    f["u32cast"] = "".join(I + "%s.%s = (u32)%s;\n" % (C, n, src(n)) for n in names)
    return f
H = """static inline void R5VertexSetRGBAInt(RwIm3DVertex *vertex, s32 r, s32 g, s32 b, s32 a) {
    vertex->color.red = r;
    vertex->color.green = g;
    vertex->color.blue = b;
    vertex->color.alpha = a;
}

static inline void R5SetRG(RwRGBA *c, u8 r, u8 g) {
    c->red = r;
    c->green = g;
}

static inline void R5SetBA(RwRGBA *c, u8 b, u8 a) {
    c->blue = b;
    c->alpha = a;
}

"""
f0 = forms(0, lambda n: "col." + n); f1 = forms(1, lambda n: "c" + n[0])
REPL = {}
for k in f0:
    REPL["top_" + k] = [(ANCH, H + ANCH), (ST0, f0[k])]
    REPL["bot_" + k] = [(ANCH, H + ANCH), (ST1, f1[k])]
