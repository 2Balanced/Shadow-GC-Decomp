# Wave 44: RtCharsetSetColors (fn_80478C14): the font drawn by an inline helper again (retail's
# `mr` of the row's zero into the column, the font straight into its register), with the image's
# pixels and stride read into locals of the caller declared ahead of the result (retail: stride
# r31, pixels r30, result r29, image r28), W44's loop (c from 1, tested before its increment),
# index form of the line and strength reduction off.
import os, itertools
NL = chr(10)
SCORE = ["fn_80478C14"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RtCharset.c"), encoding="utf-8").read()
_h = _src.index("static void CharsetDrawFont(")
_a = _src.index("RtCharset *fn_80478C14(RtCharset *charSet, const RwRGBA *foreGround, const RwRGBA *backGround) {")
_b = _src.index(NL + "}" + NL, _a) + 3
OLD = _src[_h:_b]
def helper(hd, loop, lf, ppos):
    D = {"c": "s32 column;", "w": "s32 row;", "n": "s32 c;", "y": "s32 y;", "p": "u8 *p;", "l": "u8 *line;"}
    line = {"a": "line = pixels + row * stride * desc->height_internal + column * desc->width_internal;",
            "c": "line = &pixels[stride * row * desc->height_internal + column * desc->width_internal];"}[lf]
    head, tail = {"do1": ("c = 1;\n    do {", "} while (c++ < 91);"), "for0": ("for (c = 0; c < 91; c++) {", "}")}[loop]
    params = {"xs": "u8 *pixels, s32 stride, const RtCharsetDesc *desc, const u8 *font", "sx": "s32 stride, u8 *pixels, const RtCharsetDesc *desc, const u8 *font",
              "fdxs": "const u8 *font, const RtCharsetDesc *desc, u8 *pixels, s32 stride", "fdsx": "const u8 *font, const RtCharsetDesc *desc, s32 stride, u8 *pixels"}[ppos]
    return "static void CharsetDrawFont(" + params + ") {\n" + "".join("    " + D[k] + "\n" for k in hd) + """
    row = 0;
    column = 0;
    """ + head + """
        """ + line + """
        for (y = 0; y < desc->height_internal; y++) {
            u8 bits;

            p = line;
            line += stride;
            memset(p, 0, desc->width_internal);
            for (bits = *font; bits != 0; bits >>= 1) {
                *p++ = bits & 1;
            }
            font++;
        }
        column++;
        if (desc->tile_width == column) {
            column = 0;
            row++;
        }
    """ + tail + """
}

"""
def caller(cd, pal, fontarg, ppos):
    D = {"s": "s32 stride;", "x": "u8 *pixels;", "r": "RtCharset *result = 0;", "i": "void *image;", "f": "const u8 *font;"}
    order = {"xs": ("pixels", "stride", "&desc", "@"), "sx": ("stride", "pixels", "&desc", "@"), "fdxs": ("@", "&desc", "pixels", "stride"), "fdsx": ("@", "&desc", "stride", "pixels")}[ppos]
    palc = ("RwRGBA *palette = img->palette;\n\n                palette[0] = *backGround;\n                palette[1] = *foreGround;" if pal else
            "img->palette[0] = *backGround;\n                img->palette[1] = *foreGround;")
    if fontarg == "call":
        pre = ""; fa = "fn_80478AE8(&desc, &size)"
    else:
        pre = "                font = fn_80478AE8(&desc, &size);\n"; fa = "font"
    args = ", ".join(fa if a == "@" else a for a in order)
    return """RtCharset *fn_80478C14(RtCharset *charSet, const RwRGBA *foreGround, const RwRGBA *backGround) {
""" + "".join("    " + D[k] + "\n" for k in cd if not (k == "f" and fontarg == "call")) + """
    if (charSet != 0 && foreGround != 0 && backGround != 0) {
        RtCharsetDesc desc;
        s32 size;

        fn_80478AE8(&desc, &size);
        image = fn_80487D08(size, size, 8);
        if (image != 0) {
            if (fn_80487E18(image) != 0) {
                R5Image *img = (R5Image *)image;
                """ + palc + """
                pixels = img->cpPixels;
                stride = img->stride;
""" + pre + """                CharsetDrawFont(""" + args + """);
                fn_80489A1C(charSet, image);
                result = charSet;
            }
            fn_80487DB0(image);
        }
    } else {
        R5ERROR(0x180, (0x80000016));
    }
    return result;
}
"""
REPL = {}
for hd in ("cwnypl", "wcnypl", "cwnylp"):
    for loop in ("do1",):
        for lf in "c":
            for ppos in ("xs", "sx", "fdxs", "fdsx"):
                for cd in ("sxrif", "xsrif", "risxf", "rifsx", "fsxri"):
                    for pal in (1,):
                        for fa in ("call", "loc"):
                            for sr in ("both", "caller", "none"):
                                h = helper(hd, loop, lf, ppos); c = caller(cd, pal, fa, ppos)
                                if sr == "both": new = "#pragma opt_strength_reduction off\n" + h + c + "#pragma opt_strength_reduction reset\n"
                                elif sr == "caller": new = h + "#pragma opt_strength_reduction off\n" + c + "#pragma opt_strength_reduction reset\n"
                                else: new = h + c
                                REPL["%s_%s_%s_%s_%s" % (hd, ppos, cd, fa, sr)] = [(OLD, new)]
