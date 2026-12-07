"""Wave 54 (R4): fn_8048A790. Retail pushes the four row locals in the first pass but the outer
xStep/yStep (30 neighbours) only after the parameters: the row locals must be numbered above the
outer locals (an inline's own locals) and srcX needs one neighbour fewer (byte temps merged)."""
SCORE = ["fn_8048A790"]
import re as _re
_src = open(__file__.replace("probes", "src").rsplit("/", 1)[0] if False else "src/RenderWare/RwImageResample.c").read()
_m = _re.search(r"/\* RwImageResample: each.*?\n}\r?\n", _src, _re.S)
OLDFN = _m.group(0)
NL = "\r\n" if "\r\n" in OLDFN else "\n"

CONV_PLAIN = """            pixel[0] = 255.0f * color->red + 0.5f;
            pixel[1] = 255.0f * color->green + 0.5f;
            pixel[2] = 255.0f * color->blue + 0.5f;
            pixel[3] = 255.0f * color->alpha + 0.5f;
"""
CONV_C = """            c = 255.0f * color->red + 0.5f;
            pixel[0] = c;
            c = 255.0f * color->green + 0.5f;
            pixel[1] = c;
            c = 255.0f * color->blue + 0.5f;
            pixel[2] = c;
            c = 255.0f * color->alpha + 0.5f;
            pixel[3] = c;
"""

def make(conv, cdecl_in, cdecl_out, ctype, prag, order, rowdecl):
    rd = {"srcX": "        s32 srcX;\n", "x": "        s32 x;\n", "srcYEnd": "        s32 srcYEnd;\n",
          "pixel": "        u8 *pixel;\n"}
    decls = "".join(rd[k] for k in order).replace("        ", "    ")
    inl = ("static inline void fn_8048A790_row(RwImage *destImage, const RwImage *sourceImage, s32 y,"
           " s32 srcY, s32 yStep, s32 xStep, s32 destWidth, RwRGBAReal *color) {\n" + decls +
           ("    %s c;\n" % ctype if cdecl_in else "") +
           "    srcYEnd = srcY + yStep - 1;\n"
           "    pixel = destImage->cpPixels + destImage->stride * y;\n"
           "    srcX = 0;\n"
           "    for (x = 0; x < destWidth; x++) {\n"
           "        fn_8048A50C(sourceImage, srcX, srcX + xStep - 1, srcY, srcYEnd, color);\n"
           "        srcX += xStep;\n" + conv.replace("            ", "        ") +
           "        pixel += 4;\n"
           "    }\n"
           "}\n\n")
    fn = ("/* RwImageResample: each destination pixel is the mean of the source area it covers. */\n" +
          (prag and "#pragma opt_lifetimes off\n" or "") +
          "RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {\n" +
          ("    %s c;\n" % ctype if cdecl_out else "") +
          "    s32 y;\n    s32 xStep;\n    s32 srcY;\n    s32 yStep;\n    s32 destWidth;\n    s32 destHeight;\n"
          "    RwRGBAReal color;\n\n"
          "    destWidth = destImage->width;\n"
          "    destHeight = destImage->height;\n"
          "    srcY = 0;\n"
          "    destImage->flags |= sourceImage->flags & 2;\n"
          "    xStep = 65536.0f * ((f32)sourceImage->width / (f32)destWidth);\n"
          "    yStep = 65536.0f * ((f32)sourceImage->height / (f32)destHeight);\n"
          "    for (y = 0; y < destHeight; y++) {\n"
          "        fn_8048A790_row(destImage, sourceImage, y, srcY, yStep, xStep, destWidth, &color);\n"
          "        srcY += yStep;\n"
          "    }\n"
          "    return destImage;\n"
          "}\n" + (prag and "#pragma opt_lifetimes reset\n" or ""))
    return (inl + fn).replace("\n", NL)

REPL = {}
import itertools as _it
for order in (("srcX", "x", "srcYEnd", "pixel"),):
    for conv in ("plain", "c"):
        for where in (("in", True, False), ("out", False, True)):
            for ctype in ("s32", "u8"):
                for prag in (0, 1):
                    if conv == "plain" and (where[0] == "out" or ctype == "u8"):
                        continue
                    name = "%s_%s_%s_%d" % (conv, where[0] if conv == "c" else "-", ctype if conv == "c" else "-", prag)
                    REPL[name] = [(OLDFN, make(CONV_C if conv == "c" else CONV_PLAIN,
                                               conv == "c" and where[1], conv == "c" and where[2], ctype, prag, order, None))]
