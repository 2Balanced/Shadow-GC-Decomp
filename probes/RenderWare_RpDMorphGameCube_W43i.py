"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C format tables in the section's block."""
SCORE = ["fn_80444E7C"]
P0 = """    if (targetFlags & 2) {
        R1VertexDesc *desc = VERTEX_DESC(geometry);
        register u32 gqr = 0;
        u32 componentSize;
        u8 *source;
        s32 first;

        if (desc != NULL) {
            u8 types[5] = {4, 6, 5, 7, 0};
            u8 sizes[5] = {1, 1, 2, 2, 4};

"""
P1 = """    if (targetFlags & 2) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 sizes[5] = {1, 1, 2, 2, 4};
        R1VertexDesc *desc = VERTEX_DESC(geometry);
        register u32 gqr = 0;
        u32 componentSize;
        u8 *source;
        s32 first;

        if (desc != NULL) {
"""
N0 = """    if (targetFlags & 0x10) {
        R1VertexDesc *desc = VERTEX_DESC(geometry);
        register u32 gqr = 0;
        u32 componentSize;
        u32 scale;
        u8 *source;
        s32 first;

        if (desc != NULL) {
            u8 types[5] = {4, 6, 5, 7, 0};
            u8 sizes[5] = {1, 1, 2, 2, 4};
            u8 fracs[5] = {0, 6, 0, 14, 0};

"""
N1 = """    if (targetFlags & 0x10) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 sizes[5] = {1, 1, 2, 2, 4};
        u8 fracs[5] = {0, 6, 0, 14, 0};
        R1VertexDesc *desc = VERTEX_DESC(geometry);
        register u32 gqr = 0;
        u32 componentSize;
        u32 scale;
        u8 *source;
        s32 first;

        if (desc != NULL) {
"""
REPL = {"outer": [(P0, P1), (N0, N1)]}
