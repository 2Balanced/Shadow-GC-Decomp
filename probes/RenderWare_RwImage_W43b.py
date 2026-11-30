# Wave 43: RwImageMakeMask (fn_80487FA8): the palette loop's shapes and where its locals live.
import os
NL = chr(10)
SCORE = ["fn_80487FA8"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwImage.c"), encoding="utf-8").read()
HEAD = "RwImage *fn_80487FA8(RwImage *image) {"
_a = _src.index(HEAD)
_b = _src.index(NL + "}" + NL, _a) + 3
OLD = _src[_a:_b]
PAL_OLD = """    case 4:
    case 8: {
        RwRGBA *color = image->palette;
        s32 count = 1 << image->depth;
        s32 i;

        for (i = 0; i < count; i++) {
            s32 max = color->red;

            if (color->green > max) {
                max = color->green;
            }
            if (color->blue > max) {
                max = color->blue;
            }
            color->alpha = max;
            color++;
        }
        break;
    }
"""
assert PAL_OLD in OLD
PALS = {
 "idx": """    case 4:
    case 8: {
        RwRGBA *color = image->palette;
        s32 count = 1 << image->depth;
        s32 i;

        for (i = 0; i < count; i++) {
            s32 max = color[i].red;

            if (color[i].green > max) {
                max = color[i].green;
            }
            if (color[i].blue > max) {
                max = color[i].blue;
            }
            color[i].alpha = max;
        }
        break;
    }
""",
 "u8max": PAL_OLD.replace("s32 max = color->red;", "u8 max = color->red;"),
 "nocount": PAL_OLD.replace("        s32 count = 1 << image->depth;\n", "").replace("i < count", "i < (1 << image->depth)"),
 "while": """    case 4:
    case 8: {
        RwRGBA *color = image->palette;
        s32 count = 1 << image->depth;

        while (count-- > 0) {
            s32 max = color->red;

            if (color->green > max) {
                max = color->green;
            }
            if (color->blue > max) {
                max = color->blue;
            }
            color->alpha = max;
            color++;
        }
        break;
    }
""",
 "order": PAL_OLD.replace("        RwRGBA *color = image->palette;\n        s32 count = 1 << image->depth;\n        s32 i;\n",
                          "        s32 count = 1 << image->depth;\n        RwRGBA *color = image->palette;\n        s32 i;\n"),
 "order2": PAL_OLD.replace("        RwRGBA *color = image->palette;\n        s32 count = 1 << image->depth;\n        s32 i;\n",
                           "        s32 i;\n        s32 count = 1 << image->depth;\n        RwRGBA *color = image->palette;\n"),
}
REPL = {}
for k, v in PALS.items():
    REPL[k] = [(PAL_OLD, v)]
    REPL[k + "_local"] = [(PAL_OLD, v), ("    switch (image->depth) {", "    s32 depth = image->depth;\n\n    switch (depth) {")]
IDX = PALS["idx"]
P32_OLD = """    case 32: {
        u8 *row = image->cpPixels;
        s32 y;

        for (y = 0; y < image->height; y++) {
            u8 *pixel = row;
            s32 x;

            for (x = 0; x < image->width; x++) {
                s32 max = pixel[0];

                if (pixel[1] > max) {
                    max = pixel[1];
                }
                if (pixel[2] > max) {
                    max = pixel[2];
                }
                pixel[3] = max;
                pixel += 4;
            }
            row += image->stride;
        }
        break;
    }
"""
assert P32_OLD in OLD
P32 = {
 "p0": P32_OLD,
 "p1": P32_OLD.replace("        u8 *row = image->cpPixels;\n        s32 y;\n", "        s32 y;\n        u8 *row = image->cpPixels;\n"),
 "p2": P32_OLD.replace("            u8 *pixel = row;\n            s32 x;\n", "            s32 x;\n            u8 *pixel = row;\n"),
 "p3": """    case 32: {
        u8 *row = image->cpPixels;
        s32 y;

        for (y = 0; y < image->height; y++) {
            RwRGBA *pixel = (RwRGBA *)row;
            s32 x;

            for (x = 0; x < image->width; x++) {
                s32 max = pixel[x].red;

                if (pixel[x].green > max) {
                    max = pixel[x].green;
                }
                if (pixel[x].blue > max) {
                    max = pixel[x].blue;
                }
                pixel[x].alpha = max;
            }
            row += image->stride;
        }
        break;
    }
""",
}
MAXF = {
 "m0": lambda t: t,
 "m1": lambda t: t.replace("            s32 max = color[i].red;\n", "            s32 max;\n\n            max = color[i].red;\n"),
 "m2": lambda t: t.replace("s32 max = color[i].red;", "u8 max = color[i].red;"),
 "m3": lambda t: t.replace("            s32 max = color[i].red;\n\n            if (color[i].green > max) {\n                max = color[i].green;\n            }\n            if (color[i].blue > max) {\n                max = color[i].blue;\n            }\n            color[i].alpha = max;\n",
                           "            RwRGBA *c = &color[i];\n            s32 max = c->red;\n\n            if (c->green > max) {\n                max = c->green;\n            }\n            if (c->blue > max) {\n                max = c->blue;\n            }\n            c->alpha = max;\n"),
}
for mk, mf in MAXF.items():
    for pk, pv in P32.items():
        REPL["x_%s_%s" % (mk, pk)] = [(PAL_OLD, mf(IDX)), (P32_OLD, pv)]
TERN = {
 "t1": IDX.replace("""            s32 max = color[i].red;

            if (color[i].green > max) {
                max = color[i].green;
            }
            if (color[i].blue > max) {
                max = color[i].blue;
            }
""", """            s32 max = color[i].red;

            max = (color[i].green > max) ? color[i].green : max;
            max = (color[i].blue > max) ? color[i].blue : max;
"""),
 "t2": IDX.replace("""            s32 max = color[i].red;

            if (color[i].green > max) {
                max = color[i].green;
            }
            if (color[i].blue > max) {
                max = color[i].blue;
            }
""", """            s32 max = (color[i].green > color[i].red) ? color[i].green : color[i].red;

            if (color[i].blue > max) {
                max = color[i].blue;
            }
"""),
 "t3": IDX.replace("""            s32 max = color[i].red;

            if (color[i].green > max) {
                max = color[i].green;
            }
""", """            s32 red = color[i].red;
            s32 green = color[i].green;
            s32 max = red;

            if (green > max) {
                max = green;
            }
"""),
}
for tk, tv in TERN.items():
    REPL["tern_" + tk] = [(PAL_OLD, tv)]
