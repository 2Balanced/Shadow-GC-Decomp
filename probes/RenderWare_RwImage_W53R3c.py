"""Wave 53 (R3): fn_8048915C with the strides as hoisted loads (W53R3b 'both'): every order of
the six top declarations."""
import itertools
exec(open(__file__.replace("W53R3c", "W53R3b")).read().split("REPL = {")[0])
SCORE = ["fn_8048915C"]
TOP = """    RwBool result = FALSE;
    s32 width = destImage->width;
    s32 height = destImage->height;
    u8 *dstPixels = destImage->cpPixels;
    const u8 *srcPixels = sourceImage->cpPixels;
    const RwRGBA *palette = sourceImage->palette;
"""
L = TOP.splitlines(True)
REPL = {}
for p in itertools.permutations(range(6)):
    REPL["o" + "".join(map(str, p))] = [(A1, A1b), (A2, A2b), (A3, A3b), (TOP, "".join(L[i] for i in p))]
