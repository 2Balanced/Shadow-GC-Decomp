"""Wave 51 (R5): fn_8046D4C8 - the mesh loop as an inline function (copied zero of the mesh offset)."""
SCORE = ["fn_8046D4C8"]
OLD = """    for (k = 0, offset = 0; k < sector->mesh->numMeshes; k++) {
        listSize = fn_8046B094(desc, 1, ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + offset))->numIndices);
        fn_8046B0E0((void **)lists, k, listSize, data);
        SectorIndices(world, indices, ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + offset))->indices);
        fn_8046E594(desc, lists, indices, ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + offset))->numIndices, 0, fn_8046ACBC(desc), 1,
                    primitive, &sector->unk6C);
        data += listSize;
        offset += sizeof(RpMesh);
        lists++;
    }
"""
BODYP = """    for (k = 0, offset = 0; k < sector->mesh->numMeshes; k++) {
        *listSize = fn_8046B094(desc, 1, ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + offset))->numIndices);
        fn_8046B0E0((void **)*lists, k, *listSize, *data);
        SectorIndices(world, indices, ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + offset))->indices);
        fn_8046E594(desc, *lists, indices, ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + offset))->numIndices, 0, fn_8046ACBC(desc), 1,
                    primitive, &sector->unk6C);
        *data += *listSize;
        offset += sizeof(RpMesh);
        (*lists)++;
    }
"""
A = "#pragma opt_dead_assignments off\nRwResEntry *fn_8046D4C8("
def inl(order, sig):
    return """static inline void SectorMeshLists(%s) {
%s
%s}

""" % (sig, order, BODYP) + A
S1 = "RpWorld *world, RpWorldSector *sector, RwGameCubeVtxDesc *desc, RwGameCubeDisplayList **lists, u16 **indices, u8 **data, u32 primitive, u32 *listSize"
C1 = "    SectorMeshLists(world, sector, desc, &lists, indices, &data, primitive, &listSize);\n"
S2 = "RpWorld *world, RpWorldSector *sector, RwGameCubeVtxDesc *desc, RwGameCubeDisplayList **lists, u16 **indices, u8 **data, u32 *listSize, u32 primitive"
C2 = "    SectorMeshLists(world, sector, desc, &lists, indices, &data, &listSize, primitive);\n"
def v(order, sig=S1, call=C1):
    return [(OLD, call), ("    u32 offset;\n    u32 headerSize;\n    s32 instSize;\n    u32 k;\n", "    u32 headerSize;\n    s32 instSize;\n"),
            (A, inl(order, sig))]
REPL = {"base": [], "ok": v("    u32 offset;\n    u32 k;\n"), "ko": v("    u32 k;\n    u32 offset;\n"),
        "ok2": v("    u32 offset;\n    u32 k;\n", S2, C2)}
