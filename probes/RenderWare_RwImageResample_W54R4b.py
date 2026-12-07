"""Wave 54 (R4): fn_8048A790 with the row as an inline (own locals numbered above the caller's)
and the converted bytes in one variable under opt_lifetimes off; counters passed in to avoid the
copied zero."""
SCORE = ["fn_8048A790"]
import re as _re
_src = open("src/RenderWare/RwImageResample.c").read()
OLDFN = _re.search(r"/\* RwImageResample: each.*?\n}\n", _src, _re.S).group(0)
CONV = {"c": """        c = 255.0f * color->red + 0.5f;
        pixel[0] = c;
        c = 255.0f * color->green + 0.5f;
        pixel[1] = c;
        c = 255.0f * color->blue + 0.5f;
        pixel[2] = c;
        c = 255.0f * color->alpha + 0.5f;
        pixel[3] = c;
""", "p": """        pixel[0] = 255.0f * color->red + 0.5f;
        pixel[1] = 255.0f * color->green + 0.5f;
        pixel[2] = 255.0f * color->blue + 0.5f;
        pixel[3] = 255.0f * color->alpha + 0.5f;
"""}
# (inline params prefix, call args prefix, locals, init lines)
SHAPES = {
 "sx_param": ("s32 srcX, ", "0, ", ["s32 x;", "s32 srcYEnd;", "u8 *pixel;"], ["srcYEnd = srcY + yStep - 1;", "pixel = destImage->cpPixels + destImage->stride * y;"], "x = 0"),
 "sx_x_param": ("s32 srcX, s32 x, ", "0, 0, ", ["s32 srcYEnd;", "u8 *pixel;"], ["srcYEnd = srcY + yStep - 1;", "pixel = destImage->cpPixels + destImage->stride * y;"], ""),
 "x_param": ("s32 x, ", "0, ", ["s32 srcX;", "s32 srcYEnd;", "u8 *pixel;"], ["srcYEnd = srcY + yStep - 1;", "pixel = destImage->cpPixels + destImage->stride * y;", "srcX = 0;"], ""),
 "sx_param_last": ("", "", ["s32 x;", "s32 srcYEnd;", "u8 *pixel;"], ["srcYEnd = srcY + yStep - 1;", "pixel = destImage->cpPixels + destImage->stride * y;"], "x = 0"),
}
def make(shape, conv, prag, cin):
    pp, ca, locs, inits, xinit = SHAPES[shape]
    tail_p = ", s32 srcX" if shape == "sx_param_last" else ""
    tail_a = ", 0" if shape == "sx_param_last" else ""
    inl = ("static inline void fn_8048A790_row(" + pp + "RwImage *destImage, const RwImage *sourceImage, s32 y,"
           " s32 srcY, s32 yStep, s32 xStep, s32 destWidth, RwRGBAReal *color" + tail_p + ") {\n" +
           "".join("    %s\n" % l for l in locs) + ("    s32 c;\n" if cin and conv == "c" else "") +
           "".join("    %s\n" % l for l in inits) +
           "    for (" + xinit + "; x < destWidth; x++) {\n"
           "        fn_8048A50C(sourceImage, srcX, srcX + xStep - 1, srcY, srcYEnd, color);\n"
           "        srcX += xStep;\n" + CONV[conv] +
           "        pixel += 4;\n"
           "    }\n"
           "}\n\n")
    fn = ("/* RwImageResample: each destination pixel is the mean of the source area it covers. */\n" +
          (prag and "#pragma opt_lifetimes off\n" or "") +
          "RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {\n" +
          "    s32 y;\n    s32 xStep;\n    s32 srcY;\n    s32 yStep;\n    s32 destWidth;\n    s32 destHeight;\n"
          "    RwRGBAReal color;\n\n"
          "    destWidth = destImage->width;\n"
          "    destHeight = destImage->height;\n"
          "    srcY = 0;\n"
          "    destImage->flags |= sourceImage->flags & 2;\n"
          "    xStep = 65536.0f * ((f32)sourceImage->width / (f32)destWidth);\n"
          "    yStep = 65536.0f * ((f32)sourceImage->height / (f32)destHeight);\n"
          "    for (y = 0; y < destHeight; y++) {\n"
          "        fn_8048A790_row(" + ca + "destImage, sourceImage, y, srcY, yStep, xStep, destWidth, &color" + tail_a + ");\n"
          "        srcY += yStep;\n"
          "    }\n"
          "    return destImage;\n"
          "}\n" + (prag and "#pragma opt_lifetimes reset\n" or ""))
    return inl + fn
REPL = {}
for shape in SHAPES:
    for conv in ("c", "p"):
        for prag in (0, 1):
            REPL["%s_%s_%d" % (shape, conv, prag)] = [(OLDFN, make(shape, conv, prag, True))]
