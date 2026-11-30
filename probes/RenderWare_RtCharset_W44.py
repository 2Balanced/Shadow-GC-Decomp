# Wave 44: RtCharsetSetColors (fn_80478C14): the font drawn in the function itself (no helper),
# locals declared in the order of retail's saved registers (stride r31, pixels r30, result r29,
# image r28, column r26, row r25, c r24, y r23, p r22, font r21, line r20), the palette through a
# local, `column = row = 0`, loop forms, strength reduction on and off.
import os, itertools
NL = chr(10)
SCORE = ["fn_80478C14"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RtCharset.c"), encoding="utf-8").read()
_a = _src.index("RtCharset *fn_80478C14(RtCharset *charSet, const RwRGBA *foreGround, const RwRGBA *backGround) {")
_b = _src.index(NL + "}" + NL, _a) + 3
OLD = _src[_a:_b]
LOOPS = {
 "for0": ("for (c = 0; c < 91; c++) {", "}"),
 "for1": ("for (c = 1; c <= 91; c++) {", "}"),
 "do1": ("c = 1;\n                do {", "} while (c++ < 91);"),
 "do0": ("c = 0;\n                do {", "} while (++c < 91);"),
 "wh": ("c = 1;\n                for (;;) {", "    if (c++ >= 91) {\n                        break;\n                    }\n                }"),
}
INIT = {"chain": "column = row = 0;", "chain2": "row = column = 0;", "sep": "row = 0;\n                column = 0;", "sep2": "row = 0;\n                column = row;"}
def body(decl, loop, init, pal, sr, lineform):
    D = {"s": "s32 stride;", "x": "u8 *pixels;", "r": "RtCharset *result = 0;", "i": "void *image;", "c": "s32 column;", "w": "s32 row;",
         "n": "s32 c;", "y": "s32 y;", "p": "u8 *p;", "f": "const u8 *font;", "l": "u8 *line;"}
    head, tail = LOOPS[loop]
    palc = ("RwRGBA *palette = img->palette;\n\n                palette[0] = *backGround;\n                palette[1] = *foreGround;" if pal else
            "img->palette[0] = *backGround;\n                img->palette[1] = *foreGround;")
    line = {"a": "line = pixels + row * stride * desc.height_internal + column * desc.width_internal;",
            "b": "line = pixels + stride * row * desc.height_internal + column * desc.width_internal;",
            "c": "line = &pixels[stride * row * desc.height_internal + column * desc.width_internal];",
            "d": "line = pixels + (stride * row) * desc.height_internal;\n                    line += column * desc.width_internal;"}[lineform]
    out = ("#pragma opt_strength_reduction off\n" if sr else "") + """RtCharset *fn_80478C14(RtCharset *charSet, const RwRGBA *foreGround, const RwRGBA *backGround) {
""" + "".join("    " + D[k] + "\n" for k in decl) + """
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
                font = fn_80478AE8(&desc, &size);
                """ + INIT[init] + """
                """ + head + """
                    """ + line + """
                    for (y = 0; y < desc.height_internal; y++) {
                        u8 bits;

                        p = line;
                        line += stride;
                        memset(p, 0, desc.width_internal);
                        for (bits = *font; bits != 0; bits >>= 1) {
                            *p++ = bits & 1;
                        }
                        font++;
                    }
                    column++;
                    if (desc.tile_width == column) {
                        column = 0;
                        row++;
                    }
                """ + tail + """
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
""" + ("#pragma opt_strength_reduction reset\n" if sr else "")
    return out
REPL = {}
for decl in ("sxricwnypfl", "ricwnypflsx", "rixscwnypfl"):
    for loop in LOOPS:
        for init in INIT:
            for pal in (0, 1):
                for sr in (0, 1):
                    for lf in "abcd":
                        REPL["%s_%s_%s_p%d_s%d_%s" % (decl, loop, init, pal, sr, lf)] = [(OLD, body(decl, loop, init, pal, sr, lf))]
