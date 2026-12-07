"""Wave 53 (R3): fn_8048915C on W53R3d a01432: the palette case's row and column counters at
function scope, declared ahead of the width (colsim: y, x, width, palette in that colouring order)."""
import itertools
exec(open(__file__.replace("W53R3e", "W53R3b")).read().split("REPL = {")[0])
SCORE = ["fn_8048915C"]
TOP = """    RwBool result = FALSE;
    s32 width = destImage->width;
    s32 height = destImage->height;
    u8 *dstPixels = destImage->cpPixels;
    const u8 *srcPixels = sourceImage->cpPixels;
    const RwRGBA *palette = sourceImage->palette;
"""
AS = "    width = destImage->width;\n    height = destImage->height;\n    palette = sourceImage->palette;\n    srcPixels = sourceImage->cpPixels;\n    dstPixels = destImage->cpPixels;\n"
D = {"r": "    RwBool result = FALSE;\n", "w": "    s32 width;\n", "h": "    s32 height;\n", "d": "    u8 *dstPixels;\n",
     "s": "    const u8 *srcPixels;\n", "p": "    const RwRGBA *palette;\n", "y": "    s32 y;\n", "x": "    s32 x;\n"}
B420 = """    case 0x820: {
        s32 y;

        for (y = 0; y < height; y++) {
            s32 x;

            for (x = 0; x < width; x++) {"""
B420b = """    case 0x820: {
        for (y = 0; y < height; y++) {
            for (x = 0; x < width; x++) {"""
REPL = {}
for order in ("ryxwhdsp", "yxrwhdsp", "ryxwhdps", "rywxhdsp", "yrxwhdsp", "rwhdsyxp", "rwhdyxsp", "ryxhdswp", "rwyxhdsp"):
    REPL[order] = [(A1, A1b), (A2, A2b), (A3, A3b), (TOP, "".join(D[c] for c in order) + "\n" + AS)]
for k in list(REPL):
    REPL[k] = REPL[k][:2] + [(A2b + "\n        for (y = 0; y < height; y++) {\n            s32 x;\n\n            for (x = 0; x < width; x++) {",
                              "    case 0x820: {\n        for (y = 0; y < height; y++) {\n            for (x = 0; x < width; x++) {")] + REPL[k][2:]
