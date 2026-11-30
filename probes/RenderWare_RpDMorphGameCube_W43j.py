"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C format tables in inline helpers (retail's
ascending stack order of the tables is that of an inlined function's locals)."""
SCORE = ["fn_80444E7C"]
ANCHOR = "/* The pipeline's instance callback: reserves the streams"
HELPERS = """/* The GQR6 setting (quantization type and scale of both halves) and the component size of the
 * vertex format's positions, and of its normals (with the extra bytes a normal format with a
 * scale carries). */
static inline u32 DMorphPositionsGQR(const R1VertexDesc *desc, u32 *componentSize) {
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};
    u32 gqr;

    gqr = types[desc->type[0]] | (desc->frac[0] << 8);
    gqr |= gqr << 16;
    *componentSize = sizes[desc->type[0]];
    return gqr;
}

static inline u32 DMorphNormalsGQR(const R1VertexDesc *desc, u32 *componentSize, u32 *scale) {
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};
    u8 fracs[5] = {0, 6, 0, 14, 0};
    u32 gqr;

    *componentSize = sizes[desc->type[1]];
    *scale = desc->frac[1] != 0 ? *componentSize * 6 : 0;
    gqr = types[desc->type[1]] | (fracs[desc->type[1]] << 8);
    gqr |= gqr << 16;
    return gqr;
}

"""
P = """        if (desc != NULL) {
            u8 types[5] = {4, 6, 5, 7, 0};
            u8 sizes[5] = {1, 1, 2, 2, 4};

            gqr = types[desc->type[0]] | (desc->frac[0] << 8);
            gqr |= gqr << 16;
            componentSize = sizes[desc->type[0]];
        } else {"""
P1 = """        if (desc != NULL) {
            gqr = DMorphPositionsGQR(desc, &componentSize);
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
N1 = """        if (desc != NULL) {
            gqr = DMorphNormalsGQR(desc, &componentSize, &scale);
        } else {"""
REPL = {"inl": [(ANCHOR, HELPERS + ANCHOR), (P, P1), (N, N1)]}
