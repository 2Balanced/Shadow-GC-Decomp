"""Wave 56 (R2): fn_8046CB94, looking for the coalesced copy that makes retail's graph stick: a by-value
parameter of SectorMeshLists kept as a copy across FillWorldIndices."""
import runpy, os
_a = runpy.run_path(os.path.join(os.path.dirname(__file__), "RenderWare_RpWorldSectorGameCubeInstance_W56r2a.py"))
SCORE = ["fn_8046CB94"]
B = [(_a["DECL_OLD"], _a["DECL_NEW"]), (_a["FI_OLD"], _a["FI_FL"])]
SIG = """                                   u16 **indices, RwGameCubeDisplayList **lists, u8 **data, u32 primitive,
                                   u32 *listSize, u32 *k, u32 *offset, u32 *moff) {
    s32 numVertices;
    s32 numLists;
"""
def sig(typ="u32", body=""):
    return SIG.replace("u32 primitive,", typ + " primitive,").replace("    s32 numLists;\n", "    s32 numLists;\n" + body)
DSIG = "static inline void SectorMeshLists(RpWorld *world, RpWorldSector *sector, RwGameCubeVtxDesc *desc, void ***meshData,\n"
REPL = {
    "b": B,
    "p_s32": B + [(SIG, sig("s32"))],
    "p_int": B + [(SIG, sig("int"))],
    "p_u16": B + [(SIG, sig("u16"))],
    "p_self": B + [(SIG, sig("u32", "    primitive = primitive;\n"))],
    "p_or": B + [(SIG, sig("u32", "    primitive |= 0;\n"))],
    "d_void": B + [(DSIG, DSIG.replace("RwGameCubeVtxDesc *desc", "void *descp")), (SIG, sig("u32", "    RwGameCubeVtxDesc *desc = descp;\n"))],
}
