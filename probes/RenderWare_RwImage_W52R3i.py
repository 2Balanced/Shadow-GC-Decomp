"""Wave 52 (R3): fn_8048915C, the six top declarations in every order (retail loads width,
height, palette, source pixels, destination pixels), initialised in place."""
import itertools
SCORE = ["fn_8048915C"]
D0 = ("    RwBool result = FALSE;\n    s32 width = destImage->width;\n    s32 height = destImage->height;\n"
      "    u8 *dstPixels = destImage->cpPixels;\n    const u8 *srcPixels = sourceImage->cpPixels;\n"
      "    const RwRGBA *palette = sourceImage->palette;\n")
L = {"r": "    RwBool result = FALSE;\n", "w": "    s32 width = destImage->width;\n", "h": "    s32 height = destImage->height;\n",
     "d": "    u8 *dstPixels = destImage->cpPixels;\n", "s": "    const u8 *srcPixels = sourceImage->cpPixels;\n",
     "p": "    const RwRGBA *palette = sourceImage->palette;\n"}
REPL = {}
for perm in itertools.permutations("rwhdsp"):
    REPL["".join(perm)] = [(D0, "".join(L[c] for c in perm))]
