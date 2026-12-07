"""Wave 56 (R2): fn_8046CB94. Retail's colouring needs a stuck graph (instSize cost-pushed, cost 3 with
the loop weights of -O4,p): one more coalesced neighbour for FillWorldIndices' three locals, flags
numbered below the texture-set count, and the caller's i/size/listsSize/instData numbered upwards in
the order instData, listsSize, size, i."""
SCORE = ["fn_8046CB94"]
DECL_OLD = """    u32 headerSize;
    u32 listsSize;
    u8 *instData;
    u32 size;
    u32 i;
    u32 end;
    s32 instSize;
"""
DECL_NEW = """    u32 headerSize;
    u32 i;
    u32 size;
    u32 listsSize;
    u8 *instData;
    u32 end;
    s32 instSize;
"""
FI_OLD = """static inline void FillWorldIndices(RpWorld *world, RpWorldSector *sector, u16 **idx, u16 **indices) {
    u8 numTexCoords = world->numTexCoordSets;
    u32 flags = world->flags;
    u32 n;
    u32 i;
"""
FI_FL = """static inline void FillWorldIndices(RpWorld *world, RpWorldSector *sector, u16 **idx, u16 **indices) {
    u32 flags;
    u8 numTexCoords;
    u32 n;
    u32 i;

    numTexCoords = world->numTexCoordSets;
    flags = world->flags;
"""
FI_FMT = """static inline void FillWorldIndices(RpWorld *world, RpWorldSector *sector, u16 **idx, u16 **indices) {
    u32 flags;
    u8 numTexCoords;
    u32 n;
    u32 i;
    RwGameCubeGeomFormat *format;

    numTexCoords = world->numTexCoordSets;
    flags = world->flags;
    format = RWGAMECUBEWORLDFORMAT(world);
    if (format == NULL) {
        format = fn_80462E1C();
    }
"""
FI_CHK = """    if (RWGAMECUBEWORLDFORMAT(world) == NULL) {
        fn_80462E1C();
    }
    n = 0;
    indices[GX_VA_POS] = idx[n];"""
FI_CHK_NONE = """    n = 0;
    indices[GX_VA_POS] = idx[n];"""
REPL = {
    "base": [],
    "decl": [(DECL_OLD, DECL_NEW)],
    "fl": [(FI_OLD, FI_FL)],
    "decl_fl": [(DECL_OLD, DECL_NEW), (FI_OLD, FI_FL)],
    "decl_fmt": [(DECL_OLD, DECL_NEW), (FI_OLD, FI_FMT), (FI_CHK, FI_CHK_NONE)],
}
FI_FMT2 = """static inline void FillWorldIndices(RpWorld *world, RpWorldSector *sector, u16 **idx, u16 **indices) {
    u32 flags;
    u8 numTexCoords;
    u32 n;
    u32 i;
    RwGameCubeGeomFormat *format;

    numTexCoords = world->numTexCoordSets;
    flags = world->flags;
    if (RWGAMECUBEWORLDFORMAT(world) == NULL) {
        format = fn_80462E1C();
    }
"""
FI_FMT3 = """static inline void FillWorldIndices(RpWorld *world, RpWorldSector *sector, u16 **idx, u16 **indices) {
    u32 flags;
    u8 numTexCoords;
    u32 n;
    u32 i;
    RwGameCubeGeomFormat *format;

    numTexCoords = world->numTexCoordSets;
    flags = world->flags;
    if ((format = RWGAMECUBEWORLDFORMAT(world)) == NULL) {
        format = fn_80462E1C();
    }
"""
PRAG = "#pragma opt_dead_assignments off\n"
REPL.update({
    "fmt2": [(DECL_OLD, DECL_NEW), (FI_OLD, FI_FMT2), (FI_CHK, FI_CHK_NONE)],
    "fmt3": [(DECL_OLD, DECL_NEW), (FI_OLD, FI_FMT3), (FI_CHK, FI_CHK_NONE)],
    "fmt2p": [(DECL_OLD, DECL_NEW), (FI_OLD, PRAG + FI_FMT2), (FI_CHK, FI_CHK_NONE)],
    "fmt3p": [(DECL_OLD, DECL_NEW), (FI_OLD, PRAG + FI_FMT3), (FI_CHK, FI_CHK_NONE)],
    "fmtp": [(DECL_OLD, DECL_NEW), (FI_OLD, PRAG + FI_FMT), (FI_CHK, FI_CHK_NONE)],
})
