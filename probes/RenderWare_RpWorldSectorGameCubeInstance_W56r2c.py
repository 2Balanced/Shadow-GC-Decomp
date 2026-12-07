"""Wave 56 (R2): fn_8046CB94, a copy of the descriptor for the mesh loop numbered among the caller's
locals (between the parameters' block locals and header)."""
import runpy, os
_a = runpy.run_path(os.path.join(os.path.dirname(__file__), "RenderWare_RpWorldSectorGameCubeInstance_W56r2a.py"))
SCORE = ["fn_8046CB94"]
DN = _a["DECL_NEW"]
B = [(_a["FI_OLD"], _a["FI_FL"])]
CALL = "    SectorMeshLists(world, sector, desc, &meshData,"
DSIG = "static inline void SectorMeshLists(RpWorld *world, RpWorldSector *sector, RwGameCubeVtxDesc *desc, void ***meshData,\n"
SIG_END = """                                   u32 *listSize, u32 *k, u32 *offset, u32 *moff) {
    s32 numVertices;
    s32 numLists;
"""
def decl(extra, after="    u32 end;\n"):
    return [(_a["DECL_OLD"], DN.replace(after, after + extra))]
def v(extra, after, assign, typ_param=None):
    r = B + decl(extra, after) + [(CALL, assign + CALL.replace("desc,", "vdesc,"))]
    if typ_param:
        r += [(DSIG, DSIG.replace("RwGameCubeVtxDesc *desc", "void *descp")),
              (SIG_END, SIG_END + "    RwGameCubeVtxDesc *desc = descp;\n")]
    return r
REPL = {}
for pos, after in (("e", "    u32 end;\n"), ("h", "    u32 headerSize;\n"), ("s", "    s32 instSize;\n")):
    REPL["cv_" + pos] = v("    void *vdesc;\n", after, "    vdesc = desc;\n")
    REPL["ct_" + pos] = v("    RwGameCubeVtxDesc *vdesc;\n", after, "    vdesc = desc;\n")
    REPL["cvp_" + pos] = v("    void *vdesc;\n", after, "    vdesc = desc;\n", True)
    REPL["ctp_" + pos] = v("    RwGameCubeVtxDesc *vdesc;\n", after, "    vdesc = desc;\n", True)
