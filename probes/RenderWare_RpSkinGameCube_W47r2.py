"""Wave 47 (r2): fn_80451BCC - mesh and remaining coloured before the first loop's id and i (alloctrace)."""
SCORE = ["fn_80451BCC"]
TOP = "    R2SkinInstance *instance = &node->resEntry->instance;\n\n    list = (R2DisplayList *)&instance->normals"
BLK = """    {
        R2Mesh *mesh = (R2Mesh *)(meshHeader + 1);
        s32 remaining = meshHeader->numMeshes;

        while (remaining-- != 0) {"""
NEWBLK = """    {
        mesh = (R2Mesh *)(meshHeader + 1);
        remaining = meshHeader->numMeshes;

        while (remaining-- != 0) {"""
L1 = "        s32 id;\n        u32 i;\n\n        for (i = 0, id = 0;"
REPL = {}
for n, decl in {"mr": "    R2Mesh *mesh;\n    s32 remaining;\n", "rm": "    s32 remaining;\n    R2Mesh *mesh;\n"}.items():
    for pos in ("after", "before"):
        top = TOP.replace("    R2SkinInstance *instance = &node->resEntry->instance;\n", "    R2SkinInstance *instance = &node->resEntry->instance;\n" + decl) if pos == "after" else decl + TOP
        REPL[n + pos] = [(TOP, top), (BLK, NEWBLK)]
        for idn, idd in {"ii": "    s32 id;\n    u32 i;\n", "iu": "    u32 i;\n    s32 id;\n"}.items():
            top2 = top.replace(decl, decl + idd)
            REPL[n + pos + idn] = [(TOP, top2), (BLK, NEWBLK), (L1, "        for (i = 0, id = 0;")]
BASE = REPL["mrafter"]
C = "            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i], id,\n"
REPL = {}
for n, e in {
  "a": "            fn_8044DC4C(&((R2Matrix *)SKIN_GLOBALS->matrixCache)[skin->usedBones[i]], id,\n",
  "b": "            fn_8044DC4C((R2Matrix *)((u8 *)SKIN_GLOBALS->matrixCache + skin->usedBones[i] * sizeof(R2Matrix)), id,\n",
  "c": "            fn_8044DC4C((R2Matrix *)((u8 *)SKIN_GLOBALS->matrixCache + (skin->usedBones[i] << 6)), id,\n",
  "d": "            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + (u32)skin->usedBones[i], id,\n",
  "e": "            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + (s32)skin->usedBones[i], id,\n",
  "f": "            fn_8044DC4C(skin->usedBones[i] + (R2Matrix *)SKIN_GLOBALS->matrixCache, id,\n",
  "g": "            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,\n",
}.items():
    REPL[n] = BASE + [(C, e)]
REPL = {}
L1B = "        for (i = 0, id = 0; i < skin->numUsedBones; i++) {\n" + C
for n, e in {
  "ip1": "        for (i = 0, id = 0; i < skin->numUsedBones; i++) {\n            u32 bone = skin->usedBones[i];\n            bone <<= 6;\n            fn_8044DC4C((R2Matrix *)((u8 *)SKIN_GLOBALS->matrixCache + bone), id,\n",
  "ip2": "        for (i = 0, id = 0; i < skin->numUsedBones; i++) {\n            u32 bone = skin->usedBones[i];\n            bone *= sizeof(R2Matrix);\n            fn_8044DC4C((R2Matrix *)((u8 *)SKIN_GLOBALS->matrixCache + bone), id,\n",
  "ip3": "        for (i = 0, id = 0; i < skin->numUsedBones; i++) {\n            u32 bone = skin->usedBones[i];\n            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + bone, id,\n",
  "ip4": "        for (i = 0, id = 0; i < skin->numUsedBones; i++) {\n            R2Matrix *m = (R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i];\n            fn_8044DC4C(m, id,\n",
  "ip5": "        for (i = 0, id = 0; i < skin->numUsedBones; i++) {\n            R2Matrix *m = (R2Matrix *)SKIN_GLOBALS->matrixCache;\n            fn_8044DC4C(m + skin->usedBones[i], id,\n",
  "ip6": "        for (i = 0, id = 0; i < skin->numUsedBones; i++) {\n            u32 off = skin->usedBones[i] << 6;\n            fn_8044DC4C((R2Matrix *)((u8 *)SKIN_GLOBALS->matrixCache + off), id,\n",
}.items():
    REPL[n] = BASE + [(L1B, e)]
REPL = {}
P1 = "void fn_8044DC4C(R2Matrix *matrix, s32 id, s32 normals)"
for n, sig in {"uu": "void fn_8044DC4C(R2Matrix *matrix, u32 id, u32 normals)", "su": "void fn_8044DC4C(R2Matrix *matrix, s32 id, u32 normals)",
               "us": "void fn_8044DC4C(R2Matrix *matrix, u32 id, s32 normals)", "ii": "void fn_8044DC4C(R2Matrix *matrix, int id, int normals)",
               "vp": "void fn_8044DC4C(void *matrix, s32 id, s32 normals)", "si": "void fn_8044DC4C(R2Matrix *matrix, s32 id, int normals)",
               "ui8": "void fn_8044DC4C(R2Matrix *matrix, s32 id, u8 normals)", "b": "void fn_8044DC4C(R2Matrix *matrix, s32 id, RwBool normals)"}.items():
    REPL[n] = BASE + [(P1, sig), (P1, sig)]
SCORE = ["fn_80451BCC", "fn_8044DE74", "fn_8044DC4C"]
