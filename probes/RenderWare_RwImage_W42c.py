# Wave 42: RwImageMakeMask (fn_80488088): the palette index of the mask (retail shifts it with slwi,
# GC/2.7 masks the byte with rlwinm when it is used as a u8).
OLD = """                for (x = 0; x < image->width; x++) {
                    dst[3] = maskPalette[*src++].alpha;
                    dst += 4;
                }"""
V = {
    "cast": """                for (x = 0; x < image->width; x++) {
                    dst[3] = maskPalette[(s32)*src++].alpha;
                    dst += 4;
                }""",
    "local": """                for (x = 0; x < image->width; x++) {
                    s32 index = *src++;

                    dst[3] = maskPalette[index].alpha;
                    dst += 4;
                }""",
    "localu": """                for (x = 0; x < image->width; x++) {
                    u32 index = *src++;

                    dst[3] = maskPalette[index].alpha;
                    dst += 4;
                }""",
    "sep": """                for (x = 0; x < image->width; x++) {
                    dst[3] = maskPalette[*src].alpha;
                    src++;
                    dst += 4;
                }""",
    "ptr": """                for (x = 0; x < image->width; x++) {
                    const RwRGBA *color = &maskPalette[*src++];

                    dst[3] = color->alpha;
                    dst += 4;
                }""",
    "idx": """                for (x = 0; x < image->width; x++) {
                    dst[3] = maskPalette[src[x]].alpha;
                    dst += 4;
                }""",
}
REPL = {"base": []}
for k, v in V.items():
    REPL[k] = [(OLD, v)]
SCORE = ["fn_80488088"]
OLDHEAD = """RwImage *fn_80488088(RwImage *image, const RwImage *mask) {
    if (image->width != mask->width || image->height != mask->height) {"""
HEADS = {
    "w_local": """RwImage *fn_80488088(RwImage *image, const RwImage *mask) {
    s32 width = image->width;

    if (width != mask->width || image->height != mask->height) {""",
    "w_local2": """RwImage *fn_80488088(RwImage *image, const RwImage *mask) {
    s32 width;

    width = image->width;
    if (width != mask->width || image->height != mask->height) {""",
}
for hk, hv in HEADS.items():
    REPL[hk] = [(OLDHEAD, hv)]
    REPL[hk + "_idx"] = [(OLDHEAD, hv), (OLD, V["idx"])]
    REPL[hk + "_cw"] = [(OLDHEAD, hv), ("fn_80487D08(image->width, image->height, image->depth)", "fn_80487D08(width, image->height, image->depth)")]
    REPL[hk + "_cw_idx"] = [(OLDHEAD, hv), ("fn_80487D08(image->width, image->height, image->depth)", "fn_80487D08(width, image->height, image->depth)"), (OLD, V["idx"])]
