"""Wave 45 (w1), RpSkinGameCube fn_80451BCC: the bone matrix address (retail scales the bone index
in place) and the mesh cursor's register."""
SCORE = ["fn_80451BCC"]
L = """        for (i = 0, id = 0; i < skin->numUsedBones; i++) {
            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i], id,
                        (node->flags >> 4) & 1);
            id += 3;
        }
"""
DECL = """        s32 id;
        u32 i;

"""
M = """    {
        R2Mesh *mesh = (R2Mesh *)(meshHeader + 1);
        s32 remaining = meshHeader->numMeshes;
"""
V = {
 "bone_u32": [(DECL, DECL.replace("        u32 i;\n", "        u32 i;\n        u32 bone;\n")), (L, L.replace("            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i], id,", "            bone = skin->usedBones[i];\n            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + bone, id,"))],
 "idx": [(L, L.replace("(R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i]", "&((R2Matrix *)SKIN_GLOBALS->matrixCache)[skin->usedBones[i]]"))],
 "rev": [(L, L.replace("(R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i]", "skin->usedBones[i] + (R2Matrix *)SKIN_GLOBALS->matrixCache"))],
 "bytes": [(L, L.replace("(R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i]", "(R2Matrix *)((u8 *)SKIN_GLOBALS->matrixCache + skin->usedBones[i] * sizeof(R2Matrix))"))],
 "mesh_top": [(M, "    {\n        s32 remaining = meshHeader->numMeshes;\n"), ("    R2Matrix *ltm;\n", "    R2Matrix *ltm;\n    R2Mesh *mesh;\n"), ("        while (remaining-- != 0) {", "        mesh = (R2Mesh *)(meshHeader + 1);\n        while (remaining-- != 0) {")],
 "mesh_first": [(M, "    {\n        s32 remaining = meshHeader->numMeshes;\n"), ("    R2DisplayList *list;\n    R2MeshHeader *meshHeader;\n", "    R2Mesh *mesh;\n    R2DisplayList *list;\n    R2MeshHeader *meshHeader;\n"), ("        while (remaining-- != 0) {", "        mesh = (R2Mesh *)(meshHeader + 1);\n        while (remaining-- != 0) {")],
 "rem_first": [(M, "    {\n        s32 remaining = meshHeader->numMeshes;\n        R2Mesh *mesh = (R2Mesh *)(meshHeader + 1);\n")],
}
REPL = V
