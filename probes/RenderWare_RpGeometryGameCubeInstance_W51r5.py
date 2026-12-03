"""Wave 51 (R5): fn_8046C0D4 - the mesh loop as an inline function (the copied zero mr r27,r25 of the
mesh offset appears only for a loop expanded from an inline function)."""
SCORE = ["fn_8046C0D4"]
OLD = """    for (k = 0, offset = 0; k < geom->mesh->numMeshes; k++) {
        listSize = fn_8046B094(desc, 1, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices);
        fn_8046B0E0((void **)lists, k, listSize, data);
        GeometryIndices(geom, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->indices);
        fn_8046E594(desc, lists, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices, 0, fn_8046ACBC(desc), 1,
                    primitive, NULL);
        data += listSize;
        offset += sizeof(RpMesh);
        lists++;
    }
"""
BODY = """    for (k = 0, offset = 0; k < geom->mesh->numMeshes; k++) {
        listSize = fn_8046B094(desc, 1, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices);
        fn_8046B0E0((void **)lists, k, listSize, data);
        GeometryIndices(geom, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->indices);
        fn_8046E594(desc, lists, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices, 0, fn_8046ACBC(desc), 1,
                    primitive, NULL);
        data += listSize;
        offset += sizeof(RpMesh);
        lists++;
    }
"""
DECL = "    u32 offset;\n", "    u32 k;\n", "    u32 listSize;\n"
INL_RET = """static inline u8 *GeometryMeshLists(RpGeometry *geom, RwGameCubeVtxDesc *desc, RwGameCubeDisplayList *lists,
                                     u16 **indices, u8 *data, u32 primitive) {
    u32 offset;
    u32 k;
    u32 listSize;

%s    return data;
}

#pragma opt_dead_assignments off
RwResEntry *fn_8046C0D4(""" % BODY
INL_PTR = """static inline void GeometryMeshLists(RpGeometry *geom, RwGameCubeVtxDesc *desc, RwGameCubeDisplayList *lists,
                                     u16 **indices, u8 **pdata, u32 primitive) {
    u32 offset;
    u32 k;
    u32 listSize;
    u8 *data = *pdata;

%s    *pdata = data;
}

#pragma opt_dead_assignments off
RwResEntry *fn_8046C0D4(""" % BODY
A = "#pragma opt_dead_assignments off\nRwResEntry *fn_8046C0D4("
def v(inl, call, rmdecl):
    r = [(OLD, call)]
    if rmdecl:
        r += [("    u32 offset;\n    s32 instSize;\n    u32 k;\n", "    s32 instSize;\n"),
              ("    u32 i;\n    u32 listSize;\n    u32 end;\n", "    u32 i;\n    u32 end;\n")]
    r += [(A, inl)]
    return r
REPL = {
 "base": [],
 "ret": v(INL_RET, "    data = GeometryMeshLists(geom, desc, lists, indices, data, primitive);\n", 1),
 "ptr": v(INL_PTR, "    GeometryMeshLists(geom, desc, lists, indices, &data, primitive);\n", 1),
}
BODYP = """    for (k = 0, offset = 0; k < geom->mesh->numMeshes; k++) {
        *listSize = fn_8046B094(desc, 1, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices);
        fn_8046B0E0((void **)*lists, k, *listSize, *data);
        GeometryIndices(geom, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->indices);
        fn_8046E594(desc, *lists, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices, 0, fn_8046ACBC(desc), 1,
                    primitive, NULL);
        *data += *listSize;
        offset += sizeof(RpMesh);
        (*lists)++;
    }
"""
def inlp(order):
    return """static inline void GeometryMeshLists(RpGeometry *geom, RwGameCubeVtxDesc *desc, RwGameCubeDisplayList **lists,
                                     u16 **indices, u8 **data, u32 primitive, u32 *listSize) {
%s
%s}

#pragma opt_dead_assignments off
RwResEntry *fn_8046C0D4(""" % (order, BODYP)
def vp(order, keepls):
    r = [(OLD, "    GeometryMeshLists(geom, desc, &lists, indices, &data, primitive, &listSize);\n"),
         ("    u32 offset;\n    s32 instSize;\n    u32 k;\n", "    s32 instSize;\n")]
    r += [(A, inlp(order))]
    return r
REPL["p_ko"] = vp("    u32 k;\n    u32 offset;\n", 1)
REPL["p_ok"] = vp("    u32 offset;\n    u32 k;\n", 1)
def inlq(params, order, body):
    return """static inline void GeometryMeshLists(RpGeometry *geom, RwGameCubeVtxDesc *desc, RwGameCubeDisplayList **lists,
                                     u16 **indices, u8 **data, u32 primitive, u32 *listSize%s) {
%s
%s}

#pragma opt_dead_assignments off
RwResEntry *fn_8046C0D4(""" % (params, order, body)
def vq(params, order, body, args):
    return [(OLD, "    GeometryMeshLists(geom, desc, &lists, indices, &data, primitive, &listSize%s);\n" % args),
            ("    u32 offset;\n    s32 instSize;\n    u32 k;\n", "    s32 instSize;\n"),
            (A, inlq(params, order, body))]
B_K = BODYP.replace("for (k = 0, offset = 0;", "for (offset = 0;")
B_O = BODYP.replace("for (k = 0, offset = 0;", "for (k = 0;")
B_KO = BODYP.replace("for (k = 0, offset = 0;", "for (;")
REPL["q_kparam"] = vq(", u32 k", "    u32 offset;\n", B_K, ", 0")
REPL["q_oparam"] = vq(", u32 offset", "    u32 k;\n", B_O, ", 0")
REPL["q_koparam"] = vq(", u32 k, u32 offset", "", B_KO, ", 0, 0")
REPL["q_okparam"] = vq(", u32 offset, u32 k", "", B_KO, ", 0, 0")
