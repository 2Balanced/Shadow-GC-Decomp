"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C, the gqr locals."""
SCORE = ["fn_80444E7C"]
P = """        R1VertexDesc *desc = VERTEX_DESC(geometry);
        register u32 gqr = 0;
        u32 componentSize;
        u8 *source;
        s32 first;
"""
N = """        R1VertexDesc *desc = VERTEX_DESC(geometry);
        register u32 gqr = 0;
        u32 componentSize;
        u32 scale;
        u8 *source;
        s32 first;
"""
REPL = {
 "noreg": [(P, P.replace("register u32 gqr", "u32 gqr")), (N, N.replace("register u32 gqr", "u32 gqr"))],
 "gqr_last": [(P, """        R1VertexDesc *desc = VERTEX_DESC(geometry);
        u32 componentSize;
        u8 *source;
        s32 first;
        register u32 gqr = 0;
"""), (N, """        R1VertexDesc *desc = VERTEX_DESC(geometry);
        u32 componentSize;
        u32 scale;
        u8 *source;
        s32 first;
        register u32 gqr = 0;
""")],
 "gqr_first": [(P, """        register u32 gqr = 0;
        R1VertexDesc *desc = VERTEX_DESC(geometry);
        u32 componentSize;
        u8 *source;
        s32 first;
"""), (N, """        register u32 gqr = 0;
        R1VertexDesc *desc = VERTEX_DESC(geometry);
        u32 componentSize;
        u32 scale;
        u8 *source;
        s32 first;
""")],
 "gqr_late_init": [(P, """        R1VertexDesc *desc;
        register u32 gqr;
        u32 componentSize;
        u8 *source;
        s32 first;

        desc = VERTEX_DESC(geometry);
        gqr = 0;
"""), (N, """        R1VertexDesc *desc;
        register u32 gqr;
        u32 componentSize;
        u32 scale;
        u8 *source;
        s32 first;

        desc = VERTEX_DESC(geometry);
        gqr = 0;
""")],
 "gqr_late_init2": [(P, """        R1VertexDesc *desc;
        register u32 gqr;
        u32 componentSize;
        u8 *source;
        s32 first;

        gqr = 0;
        desc = VERTEX_DESC(geometry);
"""), (N, """        R1VertexDesc *desc;
        register u32 gqr;
        u32 componentSize;
        u32 scale;
        u8 *source;
        s32 first;

        gqr = 0;
        desc = VERTEX_DESC(geometry);
""")],
}
