"""Wave 54 (R2): fn_8046E594's argument scheduling in fn_8046B79C (retail loads the mesh into r5,
which needs the indices' addi after the add in the first scheduling pass)."""
SCORE = ["fn_8046B79C"]
CALL = """        fn_8046E594(desc, *lists, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices, geom->flags & 1,
                    fn_8046ACBC(desc), 1, primitive, NULL);
"""
MO = "((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices"
HOOK = "static inline void IndexedMeshLists("
W1 = """static inline void MeshDisplayList(RwGameCubeVtxDesc *desc, RwGameCubeDisplayList *list, u16 **indices,
                                   u32 numIndices, s32 split, u32 command) {
    fn_8046E594(desc, list, indices, numIndices, split, fn_8046ACBC(desc), 1, command, NULL);
}

"""
W2 = """static inline void MeshDisplayList(RwGameCubeVtxDesc *desc, RwGameCubeDisplayList *list, u16 **indices,
                                   u32 numIndices, s32 split, u32 vertexSize, u32 command) {
    fn_8046E594(desc, list, indices, numIndices, split, vertexSize, 1, command, NULL);
}

"""
W3 = """static inline void MeshDisplayList(RwGameCubeVtxDesc *desc, RwGameCubeDisplayList *list, u16 **indices,
                                   u32 numIndices, s32 split, u32 vertexSize, s32 swap, u32 command, const RwV3d *offset) {
    fn_8046E594(desc, list, indices, numIndices, split, vertexSize, swap, command, offset);
}

"""
REPL = {
 "w1": [(HOOK, W1 + HOOK), (CALL, "        MeshDisplayList(desc, *lists, indices, %s, geom->flags & 1, primitive);\n" % MO)],
 "w2": [(HOOK, W2 + HOOK), (CALL, "        MeshDisplayList(desc, *lists, indices, %s, geom->flags & 1, fn_8046ACBC(desc), primitive);\n" % MO)],
 "w3": [(HOOK, W3 + HOOK), (CALL, "        MeshDisplayList(desc, *lists, indices, %s, geom->flags & 1, fn_8046ACBC(desc), 1, primitive, NULL);\n" % MO)],
 "vs": [(CALL, "        {\n            u32 vertexSize = fn_8046ACBC(desc);\n            fn_8046E594(desc, *lists, indices, %s, geom->flags & 1,\n                        vertexSize, 1, primitive, NULL);\n        }\n" % MO)],
 "ix": [(CALL, CALL.replace("indices, ((Rp", "&indices[0], ((Rp"))],
 "fl": [(CALL, CALL.replace("geom->flags & 1,", "(s32)(geom->flags & 1),"))],
 "nu": [(CALL, CALL.replace("primitive, NULL", "primitive, (const RwV3d *)0"))],
}
