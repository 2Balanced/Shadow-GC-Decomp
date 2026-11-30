"""Wave 43, RenderWare/RpSkinGameCube: fn_8044F740, the run address and the cursor."""
SCORE = ["fn_8044F740"]
M = """        u8 bones[10];
        u8 *cursor = bones;
        u8 *meshes = (u8 *)skin->split.meshRLECount;
        u32 first = meshes[meshIndex * 2] & 0x7F;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)skin->split.meshRLE + k + first;
"""
V = {
 "f1": """        u8 bones[10];
        u8 *meshes = (u8 *)skin->split.meshRLECount;
        u32 first = meshes[meshIndex * 2] & 0x7F;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        u8 *cursor = bones;
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)skin->split.meshRLE + k + first;
""",
 "f2": """        u8 bones[10];
        u8 *cursor = bones;
        u8 *meshes = (u8 *)skin->split.meshRLECount;
        u32 first = meshes[meshIndex * 2] & 0x7F;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)skin->split.meshRLE + k;
            run += first;
""",
 "f3": """        u8 bones[10];
        u8 *meshes = (u8 *)skin->split.meshRLECount;
        u32 first = meshes[meshIndex * 2] & 0x7F;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        u8 *cursor = bones;
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)skin->split.meshRLE + k;
            run += first;
""",
 "f5": """        u8 bones[10];
        u8 *cursor = bones;
        u8 *meshes = (u8 *)skin->split.meshRLECount;
        u32 first = (meshes[meshIndex * 2] & 0x7F) * 2;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)((u8 *)(skin->split.meshRLE + k) + first);
""",
}
REPL = {}
for k, v in V.items():
    REPL[k] = [(M, v)]
