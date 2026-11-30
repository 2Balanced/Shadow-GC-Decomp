"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C, one gqr for both sections."""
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
TOPS = {
 "t1": ("""    float weight;
    u32 geometryFlags;
    R1Geometry *geometry;
""", """    float weight;
    u32 geometryFlags;
    R1Geometry *geometry;
    register u32 gqr;
"""),
 "t2": ("""    R1DMorphAtomicData *atomicData;
""", """    register u32 gqr;
    R1DMorphAtomicData *atomicData;
"""),
 "t3": ("""    float weight;
""", """    register u32 gqr;
    float weight;
"""),
}
REPL = {}
for k, t in TOPS.items():
    REPL[k] = [t, (P, """        R1VertexDesc *desc = VERTEX_DESC(geometry);
        u32 componentSize;
        u8 *source;
        s32 first;

        gqr = 0;
"""), (N, """        R1VertexDesc *desc = VERTEX_DESC(geometry);
        u32 componentSize;
        u32 scale;
        u8 *source;
        s32 first;

        gqr = 0;
""")]
