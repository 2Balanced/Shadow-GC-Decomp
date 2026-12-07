"""Wave 54 (R4): fn_8048A790. A short-lived declared local (the row base or the row offset) numbered
below srcX is pushed first in pass A and takes one neighbour off srcX; the row locals declared at
the top are numbered above the outer locals, so xStep/yStep (30) are visited before them."""
SCORE = ["fn_8048A790"]
import re as _re, itertools as _it
_src = open("src/RenderWare/RwImageResample.c").read()
OLDFN = _re.search(r"/\* RwImageResample: each.*?\n}\n", _src, _re.S).group(0)
D = {"pixel": "u8 *pixel;", "srcYEnd": "s32 srcYEnd;", "x": "s32 x;", "srcX": "s32 srcX;",
     "y": "s32 y;", "xStep": "s32 xStep;", "srcY": "s32 srcY;", "yStep": "s32 yStep;",
     "destWidth": "s32 destWidth;", "destHeight": "s32 destHeight;", "base": "u8 *base;", "off": "s32 off;"}
ROWS = {
 "base": ["base = destImage->cpPixels;", "pixel = base + destImage->stride * y;"],
 "base2": ["pixel = (base = destImage->cpPixels) + destImage->stride * y;"],
 "off": ["off = destImage->stride * y;", "pixel = destImage->cpPixels + off;"],
}
def make(order, row, pos):
    decls = "".join("    %s\n" % D[k] for k in order)
    body = ("    RwRGBAReal color;\n\n"
          "    destWidth = destImage->width;\n"
          "    destHeight = destImage->height;\n"
          "    srcY = 0;\n"
          "    destImage->flags |= sourceImage->flags & 2;\n"
          "    xStep = 65536.0f * ((f32)sourceImage->width / (f32)destWidth);\n"
          "    yStep = 65536.0f * ((f32)sourceImage->height / (f32)destHeight);\n"
          "    for (y = 0; y < destHeight; y++) {\n")
    rl = ROWS[row]
    lines = ["srcYEnd = srcY + yStep - 1;"]
    if pos == 0:
        lines = rl + lines
    else:
        lines = lines + rl
    body += "".join("        %s\n" % l for l in lines) + (
          "        srcX = 0;\n"
          "        for (x = 0; x < destWidth; x++) {\n"
          "            fn_8048A50C(sourceImage, srcX, srcX + xStep - 1, srcY, srcYEnd, &color);\n"
          "            srcX += xStep;\n"
          "            pixel[0] = 255.0f * color.red + 0.5f;\n"
          "            pixel[1] = 255.0f * color.green + 0.5f;\n"
          "            pixel[2] = 255.0f * color.blue + 0.5f;\n"
          "            pixel[3] = 255.0f * color.alpha + 0.5f;\n"
          "            pixel += 4;\n"
          "        }\n"
          "        srcY += yStep;\n"
          "    }\n"
          "    return destImage;\n"
          "}\n")
    return ("/* RwImageResample: each destination pixel is the mean of the source area it covers. */\n"
            "RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {\n" + decls + body)
REPL = {}
OUT = ["y", "xStep", "srcY", "yStep", "destWidth", "destHeight"]
RL = ["pixel", "srcYEnd", "x", "srcX"]
for row in ROWS:
    v = "off" if row == "off" else "base"
    for pos in (0, 1):
        REPL["%s_%d_top" % (row, pos)] = [(OLDFN, make(RL + OUT + [v], row, pos))]
        REPL["%s_%d_mid" % (row, pos)] = [(OLDFN, make(RL + [v] + OUT, row, pos))]
        REPL["%s_%d_std" % (row, pos)] = [(OLDFN, make(OUT + RL + [v], row, pos))]
PR = {"pp": ["opt_propagation"], "pl": ["opt_lifetimes"], "plp": ["opt_lifetimes", "opt_propagation"],
      "cse": ["opt_common_subs"]}
for k in list(REPL):
    if not k.endswith("_top"):
        continue
    for pn, ps in PR.items():
        new = REPL[k][0][1]
        pre = "".join("#pragma %s off\n" % p for p in ps)
        post = "".join("#pragma %s reset\n" % p for p in ps)
        new = new.replace("RwImage *fn_8048A790(", pre + "RwImage *fn_8048A790(", 1) + post
        REPL[k + "_" + pn] = [(OLDFN, new)]
