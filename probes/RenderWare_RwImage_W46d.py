"""Wave 46 (r1): fn_8048915C (the depth conversion): the cases' stride and row counter shared at
function scope, and the head's declaration order."""
import itertools
SCORE = ["fn_8048915C"]
H = """    RwBool result = FALSE;
    s32 width = destImage->width;
    s32 height = destImage->height;
    u8 *dstPixels = destImage->cpPixels;
    const u8 *srcPixels = sourceImage->cpPixels;
    const RwRGBA *palette = sourceImage->palette;
"""
C1 = """    case 0x408: {
        s32 srcStride = sourceImage->stride;
        s32 y;
"""
C2 = """    case 0x820: {
        s32 srcStride = sourceImage->stride;
        s32 y;
"""
HL = {"r": "    RwBool result = FALSE;\n", "w": "    s32 width = destImage->width;\n", "h": "    s32 height = destImage->height;\n",
      "d": "    u8 *dstPixels = destImage->cpPixels;\n", "s": "    const u8 *srcPixels = sourceImage->cpPixels;\n",
      "p": "    const RwRGBA *palette = sourceImage->palette;\n"}
REPL = {}
for perm in itertools.permutations("whdsp"):
    p = "".join(perm)
    head = HL["r"] + "".join(HL[c] for c in p)
    REPL["o_" + p] = [(H, head)]
    REPL["sh_" + p] = [(H, head + "    s32 srcStride;\n    s32 y;\n"), (C1, "    case 0x408: {\n        srcStride = sourceImage->stride;\n"), (C2, "    case 0x820: {\n        srcStride = sourceImage->stride;\n")]
    REPL["shy_" + p] = [(H, head + "    s32 y;\n"), (C1, "    case 0x408: {\n        s32 srcStride = sourceImage->stride;\n"), (C2, "    case 0x820: {\n        s32 srcStride = sourceImage->stride;\n")]
