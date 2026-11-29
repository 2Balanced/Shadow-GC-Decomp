"""RenderWare/RpNativeDataGameCube.c (wave 42): fn_80464A94's array rebasing loop (retail: walker r6,
counter r5; GC/2.7 trades them)."""
L1 = """    for (i = 0; i < header->numArrays; i++) {
        header->arrays[i].data = base + (u32)header->arrays[i].data;
    }
    for (i = 0; i < numMeshes; i++) {
        meshes[i].displayList = base + (u32)meshes[i].displayList;
    }
"""
DI = "    u32 i;\n\n    if (!fn_8047CF50(stream, 1, &size, &version)) {"
REPL = {
    "base": [],
    "s32_i": [(DI, "    s32 i;\n\n    if (!fn_8047CF50(stream, 1, &size, &version)) {")],
    "two_vars": [(DI, "    u32 i;\n    u32 j;\n\n    if (!fn_8047CF50(stream, 1, &size, &version)) {"),
                 (L1, L1.replace("    for (i = 0; i < numMeshes; i++) {\n        meshes[i]", "    for (j = 0; j < numMeshes; j++) {\n        meshes[j]").replace("(u32)meshes[i]", "(u32)meshes[j]"))],
    "two_vars_rev": [(DI, "    u32 j;\n    u32 i;\n\n    if (!fn_8047CF50(stream, 1, &size, &version)) {"),
                 (L1, L1.replace("    for (i = 0; i < numMeshes; i++) {\n        meshes[i]", "    for (j = 0; j < numMeshes; j++) {\n        meshes[j]").replace("(u32)meshes[i]", "(u32)meshes[j]"))],
    "i_first": [(DI, "\n    if (!fn_8047CF50(stream, 1, &size, &version)) {"),
                ("    u32 version;\n", "    u32 i;\n    u32 version;\n")],
    "plus_eq": [(L1, L1.replace("        header->arrays[i].data = base + (u32)header->arrays[i].data;",
                                "        header->arrays[i].data = (u8 *)header->arrays[i].data + (u32)base;"))],
    "block_i": [(DI, "\n    if (!fn_8047CF50(stream, 1, &size, &version)) {"),
                (L1, """    {
        u32 i;
        for (i = 0; i < header->numArrays; i++) {
            header->arrays[i].data = base + (u32)header->arrays[i].data;
        }
        for (i = 0; i < numMeshes; i++) {
            meshes[i].displayList = base + (u32)meshes[i].displayList;
        }
    }
""")],
    "while_i": [(L1, """    i = 0;
    while (i < header->numArrays) {
        header->arrays[i].data = base + (u32)header->arrays[i].data;
        i++;
    }
    for (i = 0; i < numMeshes; i++) {
        meshes[i].displayList = base + (u32)meshes[i].displayList;
    }
""")],
}
SCORE = ["fn_80464A94"]

ANCH = "void *fn_80464A94(RwStream *stream, void *owner, RwResEntry **repEntryRef, u32 numMeshes) {\n"
H_ARR = """/* Turns the stream's array offsets into pointers. */
static inline void InstanceRebaseArrays(RxGCInstanceHeader *header, u8 *base) {
    u32 i;
    for (i = 0; i < header->numArrays; i++) {
        header->arrays[i].data = base + (u32)header->arrays[i].data;
    }
}

"""
H_BOTH = """/* Turns the stream's array and display-list offsets into pointers. */
static inline void InstanceRebase(RxGCInstanceHeader *header, RxGCInstanceMesh *meshes, u32 numMeshes,
                                  u8 *base) {
    u32 i;
    for (i = 0; i < header->numArrays; i++) {
        header->arrays[i].data = base + (u32)header->arrays[i].data;
    }
    for (i = 0; i < numMeshes; i++) {
        meshes[i].displayList = base + (u32)meshes[i].displayList;
    }
}

"""
REPL["inl_arr"] = [(ANCH, H_ARR + ANCH), (L1, """    InstanceRebaseArrays(header, base);
    for (i = 0; i < numMeshes; i++) {
        meshes[i].displayList = base + (u32)meshes[i].displayList;
    }
""")]
REPL["inl_both"] = [(ANCH, H_BOTH + ANCH), (L1, "    InstanceRebase(header, meshes, numMeshes, base);\n")]

LOOP1 = """        header->arrays[i].data = base + (u32)header->arrays[i].data;
"""
REPL["elem_ptr"] = [(LOOP1, """        RxGCInstanceArray *array = &header->arrays[i];
        array->data = base + (u32)array->data;
""")]
REPL["u32_add"] = [(LOOP1, """        header->arrays[i].data = (void *)((u32)header->arrays[i].data + (u32)base);
""")]
REPL["plus_assign"] = [(LOOP1, """        *(u32 *)&header->arrays[i].data += (u32)base;
""")]
REPL["base_u32"] = [(LOOP1, """        header->arrays[i].data = (void *)((u32)base + (u32)header->arrays[i].data);
""")]
