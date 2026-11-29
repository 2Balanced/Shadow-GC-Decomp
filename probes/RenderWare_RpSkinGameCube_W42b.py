"""Wave 42, RenderWare/RpSkinGameCube: fn_80451BCC statement orders."""
SCORE = ["fn_80451BCC"]
TOP = """    R2SkinInstance *instance = &node->resEntry->instance;

    node->resEntry->instance.token = lbl_805EDF40;
    list = (R2DisplayList *)&instance->normals + (instance->numArrays - 1);
"""
LOOPV = """        u32 i;
        s32 id = 0;
"""
LOOPV2 = """        s32 id = 0;
        u32 i;
"""
V = {
 "t1": """    R2SkinInstance *instance = &node->resEntry->instance;

    list = (R2DisplayList *)&instance->normals + (instance->numArrays - 1);
    node->resEntry->instance.token = lbl_805EDF40;
""",
 "t2": """    R2SkinInstance *instance = &node->resEntry->instance;
    u16 token = lbl_805EDF40;

    list = (R2DisplayList *)&instance->normals + (instance->numArrays - 1);
    instance->token = token;
""",
 "t3": """    R2SkinInstance *instance;

    instance = &node->resEntry->instance;
    instance->token = lbl_805EDF40;
    list = (R2DisplayList *)&instance->normals + (instance->numArrays - 1);
""",
}
REPL = {}
for k, v in V.items():
    REPL[k] = [(TOP, v)]
    REPL[k + "_l"] = [(TOP, v), (LOOPV, LOOPV2)]
REPL["l"] = [(LOOPV, LOOPV2)]
T1 = REPL["t1"][0]
LOOP_OLD = """        u32 i;
        s32 id = 0;

        for (i = 0; i < skin->numUsedBones; i++) {"""
LOOPS = {
 "a": """        s32 id;
        u32 i;

        for (i = 0, id = 0; i < skin->numUsedBones; i++) {""",
 "b": """        s32 id;
        u32 i;

        i = 0;
        id = 0;
        for (; i < skin->numUsedBones; i++) {""",
 "c": """        s32 id = 0;
        u32 i;

        for (i = 0; i < skin->numUsedBones; i++) {""",
}
MESH_OLD = """        R2Mesh *mesh = (R2Mesh *)(meshHeader + 1);
        s32 remaining = meshHeader->numMeshes;
"""
MESHES = {
 "m0": MESH_OLD,
 "m1": """        s32 remaining = meshHeader->numMeshes;
        R2Mesh *mesh = (R2Mesh *)(meshHeader + 1);
""",
 "m2": """        R2Mesh *mesh;
        s32 remaining;

        remaining = meshHeader->numMeshes;
        mesh = (R2Mesh *)(meshHeader + 1);
""",
}
REPL = {}
for ln, lv in LOOPS.items():
    for mn, mv in MESHES.items():
        REPL[ln + mn] = [T1, (LOOP_OLD, lv), (MESH_OLD, mv)]
BASEB = [T1, (LOOP_OLD, LOOPS["a"])]
ARG_OLD = "            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i], id,"
ARGS = {
 "x1": "            fn_8044DC4C(&((R2Matrix *)SKIN_GLOBALS->matrixCache)[skin->usedBones[i]], id,",
 "x2": "            fn_8044DC4C((R2Matrix *)((u8 *)SKIN_GLOBALS->matrixCache + (skin->usedBones[i] << 6)), id,",
 "x3": "            fn_8044DC4C((R2Matrix *)((u8 *)SKIN_GLOBALS->matrixCache + skin->usedBones[i] * sizeof(R2Matrix)), id,",
 "x4": "            fn_8044DC4C(skin->usedBones[i] + (R2Matrix *)SKIN_GLOBALS->matrixCache, id,",
}
REPL = {}
for k, v in ARGS.items():
    REPL[k] = BASEB + [(ARG_OLD, v)]
REPL = {"am0": BASEB}
