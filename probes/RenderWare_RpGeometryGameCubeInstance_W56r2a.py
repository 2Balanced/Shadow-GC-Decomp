"""Wave 56 (R2): fn_8046B79C takes the world-sector twin's wave 55/56 shape (fn_8046CB94 matched):
the mesh loop's counter and offsets as caller variables by pointer, a void * copy of the descriptor
for the mesh loop, flags numbered below the texture-set count in FillIndices, the strip flag as a
comparison. The whole tail of the source is replaced from IndexedMeshLists to the pragma reset."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCORE = ["fn_8046B79C"]
_src = open(os.path.join(ROOT, "src", "RenderWare", "RpGeometryGameCubeInstance.c"), newline="").read().replace("\r\n", "\n")
# the wave 54 shape this table rewrites; gone once W56r2b's e1 was kept (the table is then empty)
_s = _src.find("static inline void IndexedMeshLists")
_e = _src.index("#pragma opt_dead_assignments reset", _s) + len("#pragma opt_dead_assignments reset") if _s >= 0 else 0
OLD = _src[_s:_e] if _s >= 0 else None
# the replacement text: a scratch file of wave 56 (build/t/g/new_mesh.c); the kept source has it
_NM = os.path.join(ROOT, "build", "t", "g", "new_mesh.c")
NEW = None
if OLD is not None and os.path.exists(_NM):
    NEW = open(_NM, newline="").read().replace("\r\n", "\n").rstrip("\n")
else:
    OLD = None
FI_OLD = """static inline void FillIndices(RpGeometry *geom, u16 **idx, u16 **indices) {
    u8 numTexCoords = geom->numTexCoordSets;
    u32 flags = geom->flags;
    u32 n;
    u32 i;
"""
FI_FL = """static inline void FillIndices(RpGeometry *geom, u16 **idx, u16 **indices) {
    u32 flags;
    u8 numTexCoords;
    u32 n;
    u32 i;

    numTexCoords = geom->numTexCoordSets;
    flags = geom->flags;
"""
WS_DECLS = """    u8 *data;
    RwGameCubeDisplayList *lists;
    RwResEntry *entry;
    RwGameCubeInstHeader *header;
    RwGameCubeVtxDesc *desc;
    u32 primitive;
    u32 listSize;
    RwGameCubeArrays arrays;
    u16 *indices[26];
    void *vertexData;
    void **meshData;
    s32 numLists;
    s32 numVertices;
    u32 headerSize;
    u32 i;
    u32 size;
    u32 listsSize;
    u8 *instData;
    u32 end;
    void *vdesc;
    s32 instSize;
"""
def mk(decls=WS_DECLS, split="(geom->flags & 1) != 0", fl=True):
    r = [(OLD, NEW.replace("@DECLS@\n", decls).replace("@SPLIT@", split))]
    if fl:
        r.append((FI_OLD, FI_FL))
    return r
REPL = {}
if OLD is not None:
    REPL.update({"ws": mk(), "ws_nofl": mk(fl=False), "ws_split": mk(split="geom->flags & 1")})
    _st = mk()
    _st[0] = (_st[0][0], _st[0][1].replace("""        FillIndices(geom, (u16 **)*(void **)((u8 *)*meshData + *moff), indices);
        {
            u32 vertexSize = fn_8046ACBC(desc);""", """        {
            u32 vertexSize = fn_8046ACBC(desc);
        FillIndices(geom, (u16 **)*(void **)((u8 *)*meshData + *moff), indices);"""))
    REPL["stuck"] = _st
