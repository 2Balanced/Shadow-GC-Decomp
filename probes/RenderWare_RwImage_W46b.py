"""Wave 46 (r1): RwImageApplyMask (fn_80488088): the mask copy's load order and palette index."""
import itertools
SCORE = ["fn_80488088"]
D = """        u8 *imageRow = image->cpPixels;
        s32 maskDepth = mask->depth;
        s32 y;
        const RwRGBA *maskPalette = mask->palette;
        s32 maskStride = mask->stride;
        const u8 *maskRow = mask->cpPixels;
"""
IX = "                    dst[3] = maskPalette[*src++].alpha;\n"
IXV = {
 "i32": "                    s32 index = *src++;\n                    dst[3] = maskPalette[index].alpha;\n",
 "int": "                    int index = *src++;\n                    dst[3] = maskPalette[index].alpha;\n",
 "u32": "                    u32 index = *src++;\n                    dst[3] = maskPalette[index].alpha;\n",
}
DECL = {"r": "        const u8 *maskRow = mask->cpPixels;\n", "p": "        const RwRGBA *maskPalette = mask->palette;\n",
        "i": "        u8 *imageRow = image->cpPixels;\n", "d": "        s32 maskDepth = mask->depth;\n",
        "s": "        s32 maskStride = mask->stride;\n", "y": "        s32 y;\n"}
REPL = {}
for k, v in IXV.items():
    REPL["ix_" + k] = [(IX, v)]
for order in ("rpidsy", "yrpids", "rpiyds", "rpidys"):
    d = "".join(DECL[c] for c in order)
    REPL["o_" + order] = [(D, d)]
    for k, v in IXV.items():
        REPL["o_%s_%s" % (order, k)] = [(D, d), (IX, v)]
IXV = {
 "ent": "                    const RwRGBA *entry = &maskPalette[*src++];\n                    dst[3] = entry->alpha;\n",
 "bytes": "                    dst[3] = ((const u8 *)maskPalette)[*src++ * 4 + 3];\n",
 "bytes2": "                    dst[3] = ((const u8 *)maskPalette)[(*src++ << 2) + 3];\n",
 "cast": "                    dst[3] = maskPalette[(s32)*src++].alpha;\n",
 "srcx": "                    dst[3] = maskPalette[src[x]].alpha;\n",
 "plus": "                    dst[3] = (maskPalette + *src++)->alpha;\n",
 "two": "                    dst[3] = maskPalette[*src].alpha;\n                    src++;\n",
}
REPL = {k: [(IX, v)] for k, v in IXV.items()}
REPL["srcx_nopp"] = [(IX, IXV["srcx"])]
DV = {"s": "        s32 maskStride;\n", "d": "        s32 maskDepth;\n", "y": "        s32 y;\n", "r": "        const u8 *maskRow;\n",
      "p": "        const RwRGBA *maskPalette;\n", "i": "        u8 *imageRow;\n"}
AS = "\n        maskRow = mask->cpPixels;\n        maskPalette = mask->palette;\n        imageRow = image->cpPixels;\n        maskDepth = mask->depth;\n        maskStride = mask->stride;\n"
REPL = {}
for perm in ("sdyrpi", "sdrpiy", "dsyrpi", "sdyipr", "ysdrpi"):
    REPL["u_" + perm] = [(IX, IXV["srcx"]), (D, "".join(DV[c] for c in perm) + AS)]
REPL = {}
for perm in itertools.permutations("sdyrpi"):
    perm = "".join(perm)
    REPL["u_" + perm] = [(IX, IXV["srcx"]), (D, "".join(DV[c] for c in perm) + AS)]
AL = {"r": "        maskRow = mask->cpPixels;\n", "p": "        maskPalette = mask->palette;\n", "i": "        imageRow = image->cpPixels;\n",
      "d": "        maskDepth = mask->depth;\n", "s": "        maskStride = mask->stride;\n"}
REPL = {}
for dp in ("dysrpi", "dyrspi", "dyprsi", "dsyrpi"):
    for ap in itertools.permutations("rpids"):
        ap = "".join(ap)
        REPL["a_%s_%s" % (dp, ap)] = [(IX, IXV["srcx"]), (D, "".join(DV[c] for c in dp) + "\n" + "".join(AL[c] for c in ap))]
REPL = {}
base = [(IX, IXV["srcx"])]
DD = "".join(DV[c] for c in "dysrpi") + "\n" + "".join(AL[c] for c in "rpids")
REPL["best"] = base + [(D, DD)]
REPL["nostride"] = base + [(D, DD.replace(DV["s"], "").replace(AL["s"], "")), ("            maskRow += maskStride;\n", "            maskRow += mask->stride;\n")]
for k in ("s", "d", "y"):
    pass
REPL["s_tail"] = base + [(D, DD.replace(AL["s"], "")), ("        for (y = 0; y < image->height; y++) {\n            u8 *dst = imageRow;\n", "        for (maskStride = mask->stride, y = 0; y < image->height; y++) {\n            u8 *dst = imageRow;\n")]
C4 = """                const u8 *src = maskRow;
                s32 x;

                for (x = 0; x < image->width; x++) {
                    dst[3] = maskPalette[src[x]].alpha;
                    dst += 4;
                }
"""
C32 = """                const u8 *src = maskRow;
                s32 x;

                for (x = 0; x < image->width; x++) {
                    dst[3] = src[3];
                    src += 4;
                    dst += 4;
                }
"""
B = base + [(D, DD)]
C4V = {
 "norow": "                s32 x;\n\n                for (x = 0; x < image->width; x++) {\n                    dst[3] = maskPalette[maskRow[x]].alpha;\n                    dst += 4;\n                }\n",
 "xfirst": C4.replace("                const u8 *src = maskRow;\n                s32 x;\n", "                s32 x;\n                const u8 *src = maskRow;\n"),
}
C32V = {
 "idx": "                const u8 *src = maskRow;\n                s32 x;\n\n                for (x = 0; x < image->width; x++) {\n                    dst[3] = src[x * 4 + 3];\n                    dst += 4;\n                }\n",
 "xfirst": C32.replace("                const u8 *src = maskRow;\n                s32 x;\n", "                s32 x;\n                const u8 *src = maskRow;\n"),
 "srcpp": "                const u8 *src = maskRow;\n                s32 x;\n\n                for (x = 0; x < image->width; x++) {\n                    dst[3] = src[3];\n                    dst += 4;\n                    src += 4;\n                }\n",
}
REPL = {}
for a, av in [("c4cur", C4)] + list(C4V.items()):
    for b, bv in [("c32cur", C32)] + list(C32V.items()):
        REPL[a + "_" + b] = B + [(C4, av), (C32, bv)]
REPL = {"best": B}
