"""Wave 46 (r1): RwImageApplyMask (fn_80488088) on the W46b source: the stride as a hoisted load."""
import itertools
SCORE = ["fn_80488088"]
D = """        s32 maskDepth;
        s32 y;
        s32 maskStride;
        const u8 *maskRow;
        const RwRGBA *maskPalette;
        u8 *imageRow;

        maskRow = mask->cpPixels;
        maskPalette = mask->palette;
        imageRow = image->cpPixels;
        maskDepth = mask->depth;
        maskStride = mask->stride;
"""
DV = {"d": "        s32 maskDepth;\n", "y": "        s32 y;\n", "r": "        const u8 *maskRow;\n",
      "p": "        const RwRGBA *maskPalette;\n", "i": "        u8 *imageRow;\n"}
AL = {"r": "        maskRow = mask->cpPixels;\n", "p": "        maskPalette = mask->palette;\n", "i": "        imageRow = image->cpPixels;\n",
      "d": "        maskDepth = mask->depth;\n"}
REPL = {}
for dp in itertools.permutations("dyrpi"):
    for ap in itertools.permutations("rpid"):
        dp_ = "".join(dp); ap_ = "".join(ap)
        REPL["n_%s_%s" % (dp_, ap_)] = [(D, "".join(DV[c] for c in dp_) + "\n" + "".join(AL[c] for c in ap_)),
                                       ("            maskRow += maskStride;\n", "            maskRow += mask->stride;\n")]
