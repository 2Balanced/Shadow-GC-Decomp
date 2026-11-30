"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C inline format helpers, shapes."""
SCORE = ["fn_80444E7C"]
ANCHOR = "/* The pipeline's instance callback: reserves the streams"
P = """        if (desc != NULL) {
            u8 types[5] = {4, 6, 5, 7, 0};
            u8 sizes[5] = {1, 1, 2, 2, 4};

            gqr = types[desc->type[0]] | (desc->frac[0] << 8);
            gqr |= gqr << 16;
            componentSize = sizes[desc->type[0]];
        } else {"""
N = """        if (desc != NULL) {
            u8 types[5] = {4, 6, 5, 7, 0};
            u8 sizes[5] = {1, 1, 2, 2, 4};
            u8 fracs[5] = {0, 6, 0, 14, 0};

            componentSize = sizes[desc->type[1]];
            scale = desc->frac[1] != 0 ? componentSize * 6 : 0;
            gqr = types[desc->type[1]] | (fracs[desc->type[1]] << 8);
            gqr |= gqr << 16;
        } else {"""
V = {}
# (a) helper returns the 16-bit half, the caller doubles it
V["a"] = ("""static inline u32 DMorphPositionsGQR(const R1VertexDesc *desc, u32 *componentSize) {
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};

    *componentSize = sizes[desc->type[0]];
    return types[desc->type[0]] | (desc->frac[0] << 8);
}

static inline u32 DMorphNormalsGQR(const R1VertexDesc *desc, u32 *componentSize, u32 *scale) {
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};
    u8 fracs[5] = {0, 6, 0, 14, 0};

    *componentSize = sizes[desc->type[1]];
    *scale = desc->frac[1] != 0 ? *componentSize * 6 : 0;
    return types[desc->type[1]] | (fracs[desc->type[1]] << 8);
}

""", """        if (desc != NULL) {
            gqr = DMorphPositionsGQR(desc, &componentSize);
            gqr |= gqr << 16;
        } else {""", """        if (desc != NULL) {
            gqr = DMorphNormalsGQR(desc, &componentSize, &scale);
            gqr |= gqr << 16;
        } else {""")
# (b) void helper writing every output
V["b"] = ("""static inline void DMorphPositionsFormat(const R1VertexDesc *desc, u32 *gqr, u32 *componentSize) {
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};

    *gqr = types[desc->type[0]] | (desc->frac[0] << 8);
    *gqr |= *gqr << 16;
    *componentSize = sizes[desc->type[0]];
}

static inline void DMorphNormalsFormat(const R1VertexDesc *desc, u32 *gqr, u32 *componentSize, u32 *scale) {
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};
    u8 fracs[5] = {0, 6, 0, 14, 0};

    *componentSize = sizes[desc->type[1]];
    *scale = desc->frac[1] != 0 ? *componentSize * 6 : 0;
    *gqr = types[desc->type[1]] | (fracs[desc->type[1]] << 8);
    *gqr |= *gqr << 16;
}

""", """        if (desc != NULL) {
            DMorphPositionsFormat(desc, &gqr, &componentSize);
        } else {""", """        if (desc != NULL) {
            DMorphNormalsFormat(desc, &gqr, &componentSize, &scale);
        } else {""")
# (c) the helper takes the descriptor and the attribute's index, returns the size
V["c"] = ("""static inline u32 DMorphPositionsFormat(const R1VertexDesc *desc, u32 *gqr) {
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};

    *gqr = types[desc->type[0]] | (desc->frac[0] << 8);
    *gqr |= *gqr << 16;
    return sizes[desc->type[0]];
}

static inline u32 DMorphNormalsFormat(const R1VertexDesc *desc, u32 *gqr, u32 *scale) {
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};
    u8 fracs[5] = {0, 6, 0, 14, 0};
    u32 size = sizes[desc->type[1]];

    *scale = desc->frac[1] != 0 ? size * 6 : 0;
    *gqr = types[desc->type[1]] | (fracs[desc->type[1]] << 8);
    *gqr |= *gqr << 16;
    return size;
}

""", """        if (desc != NULL) {
            componentSize = DMorphPositionsFormat(desc, &gqr);
        } else {""", """        if (desc != NULL) {
            componentSize = DMorphNormalsFormat(desc, &gqr, &scale);
        } else {""")
REPL = {}
for k, (h, p, n) in V.items():
    REPL[k] = [(ANCHOR, h + ANCHOR), (P, p), (N, n)]
