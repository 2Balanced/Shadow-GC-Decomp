"""Wave 54 (R2): fn_8044F9E4 takes the geometry twin's wave 54 fixes: the vertex size in a block
local before fn_8046E594 and the texture-set count read before the format lookup (not kept)."""
SCORE = ["fn_8044F9E4"]
CALL = """        fn_8046E594(desc, (u8 *)&lists[i], (u32 *)indices,
                    ((R2Mesh *)(geometry->mesh + 1))[i].numIndices, geometry->flags & 1,
                    fn_8046ACBC(desc), 1, primitive, 0);
"""
VS = """        {
            void *vertexSize = fn_8046ACBC(desc);
            fn_8046E594(desc, (u8 *)&lists[i], (u32 *)indices,
                        ((R2Mesh *)(geometry->mesh + 1))[i].numIndices, geometry->flags & 1,
                        vertexSize, 1, primitive, 0);
        }
"""
FA0 = """    u32 flags = geometry->flags;
    u8 numTexCoords = geometry->numTexCoordSets;
    R2VertexDesc *format = VERTEX_DESC(geometry);
    u32 n;
    u32 i;

    if (format == NULL) {
        format = fn_80462E1C();
    }
"""
FA1 = """    u8 numTexCoords = geometry->numTexCoordSets;
    u32 flags = geometry->flags;
    u32 n;
    u32 i;

    if (VERTEX_DESC(geometry) == NULL) {
        fn_80462E1C();
    }
"""
FI0 = """    R2VertexDesc *format = VERTEX_DESC(geometry);
    u8 numTexCoords = geometry->numTexCoordSets;
    u32 n;
    u32 flags = geometry->flags;
    u32 i;

    if (format == NULL) {
        format = fn_80462E1C();
    }
"""
FI1 = """    u8 numTexCoords = geometry->numTexCoordSets;
    u32 n;
    u32 flags = geometry->flags;
    u32 i;

    if (VERTEX_DESC(geometry) == NULL) {
        fn_80462E1C();
    }
"""
FI2 = FA1
REPL = {"vs": [(CALL, VS)], "vs_a": [(CALL, VS), (FA0, FA1)], "vs_i": [(CALL, VS), (FI0, FI1)], "vs_ai": [(CALL, VS), (FA0, FA1), (FI0, FI1)],
        "vs_ai2": [(CALL, VS), (FA0, FA1), (FI0, FI2)], "a": [(FA0, FA1)], "i": [(FI0, FI1)]}
