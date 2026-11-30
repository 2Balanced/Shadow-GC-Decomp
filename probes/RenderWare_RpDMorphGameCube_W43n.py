"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C inline helpers that test the descriptor."""
SCORE = ["fn_80444E7C"]
H0 = """static inline u32 DMorphPositionsGQR(const R1VertexDesc *desc, u32 *componentSize) {
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};

    *componentSize = sizes[desc->type[0]];
    return types[desc->type[0]] | (desc->frac[0] << 8);
}
"""
P0 = """        R1VertexDesc *desc = VERTEX_DESC(geometry);
        register u32 gqr = 0;
        u32 componentSize;
        u8 *source;
        s32 first;

        if (desc != NULL) {
            gqr = DMorphPositionsGQR(desc, &componentSize);
            gqr |= gqr << 16;
        } else {
            componentSize = 4;
        }
"""
V = {
 "d": ("""static inline u32 DMorphPositionsGQR(const R1VertexDesc *desc, u32 *componentSize) {
    u32 gqr = 0;

    if (desc != NULL) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 sizes[5] = {1, 1, 2, 2, 4};

        gqr = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr |= gqr << 16;
        *componentSize = sizes[desc->type[0]];
    } else {
        *componentSize = 4;
    }
    return gqr;
}
""", """        register u32 gqr;
        u32 componentSize;
        u8 *source;
        s32 first;

        gqr = DMorphPositionsGQR(VERTEX_DESC(geometry), &componentSize);
"""),
 "d2": ("""static inline u32 DMorphPositionsGQR(const R1VertexDesc *desc, u32 *componentSize) {
    u32 gqr = 0;

    if (desc != NULL) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 sizes[5] = {1, 1, 2, 2, 4};

        gqr = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr |= gqr << 16;
        *componentSize = sizes[desc->type[0]];
    } else {
        *componentSize = 4;
    }
    return gqr;
}
""", """        R1VertexDesc *desc = VERTEX_DESC(geometry);
        register u32 gqr;
        u32 componentSize;
        u8 *source;
        s32 first;

        gqr = DMorphPositionsGQR(desc, &componentSize);
"""),
 "e": ("""static inline u32 DMorphPositionsGQR(const R1VertexDesc *desc, u32 *componentSize) {
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};
    u32 gqr = types[desc->type[0]] | (desc->frac[0] << 8);

    *componentSize = sizes[desc->type[0]];
    return gqr;
}
""", P0),
 "f": ("""static inline u32 DMorphPositionsGQR(const R1VertexDesc *desc, u32 *componentSize) {
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};
    u32 type = desc->type[0];

    *componentSize = sizes[type];
    return types[type] | (desc->frac[0] << 8);
}
""", P0),
}
REPL = {k: [(H0, h), (P0, p)] for k, (h, p) in V.items()}
