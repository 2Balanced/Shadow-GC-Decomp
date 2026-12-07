"""Wave 53 (R3): fn_8048915C with the strides as hoisted loads: declarations in the original order
without initialisers, the five loads assigned in every order."""
import itertools
exec(open(__file__.replace("W53R3d", "W53R3b")).read().split("REPL = {")[0])
SCORE = ["fn_8048915C"]
TOP = """    RwBool result = FALSE;
    s32 width = destImage->width;
    s32 height = destImage->height;
    u8 *dstPixels = destImage->cpPixels;
    const u8 *srcPixels = sourceImage->cpPixels;
    const RwRGBA *palette = sourceImage->palette;
"""
DECL = """    RwBool result = FALSE;
    s32 width;
    s32 height;
    u8 *dstPixels;
    const u8 *srcPixels;
    const RwRGBA *palette;

"""
AS = ["    width = destImage->width;\n", "    height = destImage->height;\n", "    dstPixels = destImage->cpPixels;\n",
      "    srcPixels = sourceImage->cpPixels;\n", "    palette = sourceImage->palette;\n"]
REPL = {}
for p in itertools.permutations(range(5)):
    REPL["a" + "".join(map(str, p))] = [(A1, A1b), (A2, A2b), (A3, A3b), (TOP, DECL + "".join(AS[i] for i in p))]
