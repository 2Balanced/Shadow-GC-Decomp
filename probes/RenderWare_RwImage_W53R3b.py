"""Wave 53 (R3): fn_8048915C (image depth conversion): the source strides as hoisted loads
(late temporaries) instead of declared locals (autowant greedy: both strides numbered high)."""
SCORE = ["fn_8048915C"]
A1 = """    case 0x408: {
        s32 srcStride = sourceImage->stride;
        s32 y;

        for (y = 0; y < height; y++) {
            memcpy(dstPixels, srcPixels, width);
            srcPixels += srcStride;
"""
A1b = """    case 0x408: {
        s32 y;

        for (y = 0; y < height; y++) {
            memcpy(dstPixels, srcPixels, width);
            srcPixels += sourceImage->stride;
"""
A2 = """    case 0x820: {
        s32 srcStride = sourceImage->stride;
        s32 y;
"""
A2b = """    case 0x820: {
        s32 y;
"""
A3 = """                ((RwRGBA *)dstPixels)[x] = palette[srcPixels[x]];
            }
            srcPixels += srcStride;
"""
A3b = """                ((RwRGBA *)dstPixels)[x] = palette[srcPixels[x]];
            }
            srcPixels += sourceImage->stride;
"""
REPL = {
    "both": [(A1, A1b), (A2, A2b), (A3, A3b)],
    "s420": [(A2, A2b), (A3, A3b)],
    "s408": [(A1, A1b)],
}
