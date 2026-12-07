"""Wave 54 (R2): fn_8046CB94 takes its twin's wave 54 fixes: the vertex size in a block local before
fn_8046E594 (retail's argument scheduling) and the texture-set count read before the format
lookup, which is not kept (retail's volatile registers)."""
SCORE = ["fn_8046CB94"]
CALL = """        fn_8046E594(desc, *lists, indices, ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + offset))->numIndices, world->flags & 1,
                    fn_8046ACBC(desc), 1, primitive, &sector->unk6C);
"""
VS = """        {
            u32 vertexSize = fn_8046ACBC(desc);
            fn_8046E594(desc, *lists, indices, ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + offset))->numIndices,
                        world->flags & 1, vertexSize, 1, primitive, &sector->unk6C);
        }
"""
OLD = """    RwGameCubeGeomFormat *format = RWGAMECUBEWORLDFORMAT(world);
    u8 numTexCoords = world->numTexCoordSets;
    u32 flags = world->flags;
    u32 n;
    u32 i;

    if (format == NULL) {
        format = fn_80462E1C();
    }
"""
NEW = """    u8 numTexCoords = world->numTexCoordSets;
    u32 flags = world->flags;
    u32 n;
    u32 i;

    if (RWGAMECUBEWORLDFORMAT(world) == NULL) {
        fn_80462E1C();
    }
"""
FA = "static inline void FillWorldArrays(RpWorld *world, RpWorldSector *sector, RwGameCubeVtxArray *vtx, RwGameCubeArrays *arrays) {\n"
FI = "static inline void FillWorldIndices(RpWorld *world, RpWorldSector *sector, u16 **idx, u16 **indices) {\n"
REPL = {"vs": [(CALL, VS)], "vs_a": [(CALL, VS), (FA + OLD, FA + NEW)], "vs_i": [(CALL, VS), (FI + OLD, FI + NEW)],
        "vs_ai": [(CALL, VS), (FA + OLD, FA + NEW), (FI + OLD, FI + NEW)], "ai": [(FA + OLD, FA + NEW), (FI + OLD, FI + NEW)]}
