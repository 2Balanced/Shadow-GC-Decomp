"""Wave 44 (w3): fn_8046C0D4's second loop with the mesh offset as a variable of its own (retail
steps data, the offset, lists and the counter in that order and starts the offset as a copy of
the counter)."""
SCORE = ["fn_8046C0D4"]
OLD = """    for (k = 0; k < geom->mesh->numMeshes; k++) {
        listSize = fn_8046B094(desc, 1, RPMESHES(geom->mesh)[k].numIndices);
        fn_8046B0E0((void **)lists, k, listSize, data);
        GeometryIndices(geom, indices, RPMESHES(geom->mesh)[k].indices);
        fn_8046E594(desc, lists, indices, RPMESHES(geom->mesh)[k].numIndices, 0, fn_8046ACBC(desc), 1,
                    primitive, NULL);
        lists++;
        data += listSize;
    }
"""
M = "((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))"
def v(init, step, decl_before="    s32 instSize;\n"):
    new = (init + "{\n" + """        listSize = fn_8046B094(desc, 1, MM->numIndices);
        fn_8046B0E0((void **)lists, k, listSize, data);
        GeometryIndices(geom, indices, MM->indices);
        fn_8046E594(desc, lists, indices, MM->numIndices, 0, fn_8046ACBC(desc), 1,
                    primitive, NULL);
""".replace("MM", M) + step + "    }\n")
    return [(OLD, new), ("    s32 instSize;\n    u32 k;\n", "    u32 offset;\n    s32 instSize;\n    u32 k;\n")]
REPL = {
    "cur": [],
    "off0": v("    for (k = 0, offset = 0; k < geom->mesh->numMeshes; k++) ", "        data += listSize;\n        offset += sizeof(RpMesh);\n        lists++;\n"),
    "offk": v("    for (k = 0, offset = k; k < geom->mesh->numMeshes; k++) ", "        data += listSize;\n        offset += sizeof(RpMesh);\n        lists++;\n"),
    "off0b": v("    offset = 0;\n    for (k = 0; k < geom->mesh->numMeshes; k++) ", "        data += listSize;\n        offset += sizeof(RpMesh);\n        lists++;\n"),
    "off0c": v("    k = 0;\n    offset = 0;\n    for (; k < geom->mesh->numMeshes; k++) ", "        data += listSize;\n        offset += sizeof(RpMesh);\n        lists++;\n"),
}

ANCH = "RwResEntry *fn_8046C0D4(RpGeometry *geom, void *owner, RwResEntry **ownerRef) {\n"
D = "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n    for (k = 0"
def al(fn, call, base="off0"):
    return REPL[base] + [(ANCH, fn + ANCH), (D, call + "    for (k = 0")]
REPL.update({
    "al_ptr": al("static inline u8 *Align32(u8 *p) {\n    return (u8 *)(((u32)p + 31) & ~31);\n}\n\n", "    data = Align32((u8 *)lists + listsSize);\n"),
    "al_u32": al("static inline u32 Align32(u32 n) {\n    return (n + 31) & ~31;\n}\n\n", "    data = (u8 *)Align32((u32)lists + listsSize);\n"),
    "al_void": al("static inline void *Align32(void *p) {\n    return (void *)(((u32)p + 31) & ~31);\n}\n\n", "    data = (u8 *)Align32((u8 *)lists + listsSize);\n"),
    "al_end": al("static inline u8 *ListsEnd(RwGameCubeDisplayList *lists, u32 size) {\n    return (u8 *)lists + size;\n}\n\n", "    data = (u8 *)(((u32)ListsEnd(lists, listsSize) + 31) & ~31);\n"),
})
