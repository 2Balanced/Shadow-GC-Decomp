"""Wave 51 (R3): fn_8048915C: retail loads the palette, the source and then the destination pixels
(the reverse of the declaration order): every order of the six function-scope declarations."""
import itertools
SCORE = ["fn_8048915C"]
L = ["    RwBool result = FALSE;\n", "    s32 width = destImage->width;\n", "    s32 height = destImage->height;\n",
     "    u8 *dstPixels = destImage->cpPixels;\n", "    const u8 *srcPixels = sourceImage->cpPixels;\n",
     "    const RwRGBA *palette = sourceImage->palette;\n"]
OLD = "".join(L)
REPL = {}
for perm in itertools.permutations(range(6)):
    REPL["o" + "".join(map(str, perm))] = [(OLD, "".join(L[i] for i in perm))]
