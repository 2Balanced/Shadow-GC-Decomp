"""Wave 56 (R2): fn_8046B79C in the world-sector twin's shape (table W56r2a) with the caller's
locals in the order a colouring search over the traced graph gave (build/t/local2.py-style
insertion moves on colsim's replay); flags numbered below the texture-set count in FillArrays as
well; the strip counts the caller's (n*: one stack pair for both loops, as retail).
k*/n*/z*: the counter a caller variable of its own (k) gives every register but leaves the mesh
offsets' zero as li: the copied zero (mr r25,r22) needs a counter that had an earlier web.
exp_kfirst: k also counts the first loop: the copy comes back, the two counters swap registers.
e1 (KEPT, 0 rows): the flushed size is a later web of i (`i = size`) and the mesh counter a later
web of `end`; a variable's later webs are numbered above the declared locals in groups, latest
first-defined variable first (end, i, size, headerSize), which puts the counter below the size
copy and both below the mesh offsets, as the replay wanted."""
import runpy, os
_a = runpy.run_path(os.path.join(os.path.dirname(__file__), "RenderWare_RpGeometryGameCubeInstance_W56r2a.py"))
# e1 is kept (wave 56): the table applies to the wave 54 source only and is empty on the current one
if _a["OLD"] is None:
    raise ImportError("W56r2b rewrites the wave 54 source of fn_8046B79C; e1 is kept")
SCORE = ["fn_8046B79C"]
FA_OLD = """static inline void FillArrays(RpGeometry *geom, RwGameCubeVtxArray *vtx, RwGameCubeArrays *arrays) {
    u8 numTexCoords = geom->numTexCoordSets;
    u32 flags = geom->flags;
    u32 n;
    u32 i;
"""
FA_FL = """static inline void FillArrays(RpGeometry *geom, RwGameCubeVtxArray *vtx, RwGameCubeArrays *arrays) {
    u32 flags;
    u8 numTexCoords;
    u32 n;
    u32 i;

    numTexCoords = geom->numTexCoordSets;
    flags = geom->flags;
"""
K_DECLS = """    u32 i;
    s32 instSize;
    u32 k;
    u32 size;
    void *vdesc;
    u8 *data;
    RwGameCubeDisplayList *lists;
    u32 listsSize;
    RwResEntry *entry;
    RwGameCubeInstHeader *header;
    RwGameCubeVtxDesc *desc;
    u32 primitive;
    u32 listSize;
    u32 headerSize;
    u8 *instData;
    u32 end;
    RwGameCubeArrays arrays;
    u16 *indices[26];
    void *vertexData;
    void **meshData;
    s32 numLists;
    s32 numVertices;
"""
CALL_OLD = """    i = 0;
    vdesc = desc;
    GeometryMeshLists(geom, vdesc, &meshData, indices, &lists, &data, primitive, &listSize, &i, &headerSize, &size);"""
CALL_K = """    k = 0;
    vdesc = desc;
    GeometryMeshLists(geom, vdesc, &meshData, indices, &lists, &data, primitive, &listSize, &k, &headerSize, &size);"""
def mk(decls=K_DECLS, fa=True):
    r = _a["mk"](decls)
    o, n = r[0]
    r[0] = (o, n.replace(CALL_OLD, CALL_K))
    if fa:
        r.append((FA_OLD, FA_FL))
    return r
REPL = {"k1": mk(), "k1_nofa": mk(fa=False)}
_ADDR = """    RwGameCubeArrays arrays;
    u16 *indices[26];
    void *vertexData;
    void **meshData;
    s32 numLists;
    s32 numVertices;
"""
_REG = K_DECLS.replace(_ADDR, "")
REPL["k1a"] = mk(_ADDR + _REG)
_r = _REG.split("\n")
REPL["k1m"] = mk("\n".join(_r[:7]) + "\n" + _ADDR + "\n".join(_r[7:]))
FREE_OLD = """    for (i = 0; i < geom->mesh->numMeshes; i++) {
        RwFree(meshData[i]);
    }"""
FREE_K = """    for (k = 0; k < geom->mesh->numMeshes; k++) {
        RwFree(meshData[k]);
    }"""
def mk2(decls):
    r = mk(decls)
    o, n = r[0]
    r[0] = (o, n.replace(FREE_OLD, FREE_K))
    return r
REPL["k2"] = mk2(K_DECLS)
REPL["k2a"] = mk2(_ADDR + _REG)
_NL = [("""                                     RwGameCubeDisplayList **lists, u8 **data, u32 primitive, u32 *listSize,
                                     u32 *k, u32 *offset, u32 *moff) {
    s32 numVertices;
    s32 numLists;
""", """                                     RwGameCubeDisplayList **lists, u8 **data, u32 primitive, u32 *listSize,
                                     s32 *numLists, s32 *numVertices, u32 *k, u32 *offset, u32 *moff) {
"""), ("((RpMesh *)((u8 *)RPMESHES(geom->mesh) + *offset))->numIndices, &numLists, &numVertices, 1);",
       "((RpMesh *)((u8 *)RPMESHES(geom->mesh) + *offset))->numIndices, numLists, numVertices, 1);"),
       ("""            numVertices = ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + *offset))->numIndices;
            numLists = 1;""", """            *numVertices = ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + *offset))->numIndices;
            *numLists = 1;"""),
       ("*listSize = fn_8046B094(desc, numLists, numVertices);", "*listSize = fn_8046B094(desc, *numLists, *numVertices);"),
       ("primitive, &listSize, &k, &headerSize, &size);", "primitive, &listSize, &numLists, &numVertices, &k, &headerSize, &size);")]
def mk3(decls=K_DECLS, free_k=False):
    r = mk2(decls) if free_k else mk(decls)
    o, n = r[0]
    for a, b in _NL:
        assert a in n, a
        n = n.replace(a, b)
    r[0] = (o, n)
    return r
REPL["n1"] = mk3()
REPL["n1a"] = mk3(_ADDR + _REG)
REPL["n2"] = mk3(free_k=True)
_CK = """    k = 0;
    vdesc = desc;
"""
_FOR = "for (*offset = 0, *moff = 0; *k < geom->mesh->numMeshes; (*k)++) {"
def mk4(pairs, free_k=False):
    r = mk3(free_k=free_k)
    o, n = r[0]
    for a, b in pairs:
        assert a in n, a
        n = n.replace(a, b)
    r[0] = (o, n)
    return r
REPL["z_swap"] = mk4([(_CK, "    vdesc = desc;\n    k = 0;\n")])
REPL["z_inl"] = mk4([(_CK, "    vdesc = desc;\n"), (_FOR, "for (*k = 0, *offset = 0, *moff = 0; *k < geom->mesh->numMeshes; (*k)++) {")])
REPL["z_cp"] = mk4([(_FOR, "for (*offset = *k, *moff = *k; *k < geom->mesh->numMeshes; (*k)++) {")])
REPL["z_early"] = mk4([(_CK, "    vdesc = desc;\n"), ("    lists = (RwGameCubeDisplayList *)(instData + headerSize);\n",
                       "    lists = (RwGameCubeDisplayList *)(instData + headerSize);\n    k = 0;\n")])
REPL["z_cp2"] = mk4([(_FOR, "for (*offset = *moff = *k; *k < geom->mesh->numMeshes; (*k)++) {")])
_KD = "    u32 k;\n"
REPL["kp_top"] = mk3(_KD + K_DECLS.replace(_KD, ""))
REPL["kp_bot"] = mk3(K_DECLS.replace(_KD, "") + _KD)
REPL["kp_s32"] = mk3(K_DECLS.replace(_KD, "    s32 k;\n"))
_FL1 = """    for (i = 0; i < geom->mesh->numMeshes; i++) {
        if (geom->flags & 1) {
            fn_8046D8C8(*(u16 **)meshData[i], RPMESHES(geom->mesh)[i].numIndices, &numLists,
                        &numVertices, 1);
            size += fn_8046B094(desc, numLists, numVertices);
        } else {
            numVertices = RPMESHES(geom->mesh)[i].numIndices;"""
REPL["exp_kfirst"] = mk4([(_FL1, _FL1.replace("[i]", "[k]").replace("(i = 0; i <", "(k = 0; k <").replace("i++", "k++"))])
# instSize as a later web of i (i = size), the mesh counter a later web of end
E_DECLS = """    u32 i;
    u32 size;
    void *vdesc;
    u8 *data;
    RwGameCubeDisplayList *lists;
    u32 listsSize;
    RwResEntry *entry;
    RwGameCubeInstHeader *header;
    RwGameCubeVtxDesc *desc;
    u32 primitive;
    u32 listSize;
    u8 *instData;
    u32 headerSize;
    u32 end;
    RwGameCubeArrays arrays;
    u16 *indices[26];
    void *vertexData;
    void **meshData;
    s32 numLists;
    s32 numVertices;
"""
def mk5(decls=E_DECLS, ctr="end", ext=()):
    r = mk3(decls)
    o, n = r[0]
    for a, b in [("    instSize = size;\n", "    i = size;\n"), ("DCFlushRange(header, instSize);", "DCFlushRange(header, i);"),
                 ("    k = 0;\n", "    %s = 0;\n" % ctr), ("&listSize, &numLists, &numVertices, &k,", "&listSize, &numLists, &numVertices, &%s," % ctr)] + list(ext):
        assert a in n, a
        n = n.replace(a, b)
    r[0] = (o, n)
    return r
REPL["e1"] = mk5()
