"""Wave 51 (R3): one leaf-colour body for fn_8048DAC8 and its expansion in fn_8048F1E4: each
channel declared at function scope or in an inner block (block locals are numbered apart)."""
import itertools, os
SCORE = ["fn_8048DAC8", "fn_8048F1E4"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwPaletteQuantize.c"),
            encoding="utf-8").read().replace("\r\n", "\n")
a = _src.index("void fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) {")
b = _src.index("\n}\n", a) + 3
OLD = _src[a:b]
CALL = "            PalQuantLeafColour(&palette[index], &node->leaf);"
CALL2 = "            fn_8048DAC8(&palette[index], &node->leaf);"
CL = """    color->red = 255;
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
"""
CV = """    r = (s32)(255.99f * c.red);
    g = (s32)(255.99f * c.green);
    b = (s32)(255.99f * c.blue);
    a = (s32)(255.99f * c.alpha);
"""
def ind(t):
    return "".join("    " + l + "\n" if l else "\n" for l in t.split("\n")[:-1])
REPL = {"call": [(CALL, CALL2)]}
for recip in ("var", "inl"):
    for perm in itertools.permutations("rgba"):
        for mask in range(1, 16):
            outer = [p for i, p in enumerate(perm) if not mask & (1 << i)]
            inner = [p for i, p in enumerate(perm) if mask & (1 << i)]
            h = "void fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) {\n    RwRGBAReal c;\n"
            if recip == "var":
                h += "    f32 recip = 1.0f / leaf->weight;\n"
            h += "".join("    s32 %s;\n" % p for p in outer) + "\n"
            m = "recip" if recip == "var" else "(1.0f / leaf->weight)"
            h += "".join("    c.%s = leaf->%s * %s;\n" % (n, s, m) for n, s in (("red", "r"), ("green", "g"), ("blue", "b"), ("alpha", "a")))
            h += "    fn_8048D85C(&c);\n    {\n" + "".join("        s32 %s;\n" % p for p in inner) + "\n"
            h += ind(CV) + "\n" + ind(CL) + "    }\n}\n"
            REPL["%s_%s_%d" % (recip, "".join(perm), mask)] = [(CALL, CALL2), (OLD, h)]
