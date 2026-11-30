"""Wave 43, RenderWare/RpSkinGameCube: fn_8044F740, the mesh's first run read in the loop."""
SCORE = ["fn_8044F740"]
M = """        u8 *meshes = (u8 *)skin->split.meshRLECount;
        u32 first = (meshes[meshIndex * 2] & 0x7F) * 2;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)((u8 *)(skin->split.meshRLE + k) + first);
"""
V = {
 "j1": """        u8 *meshes = (u8 *)skin->split.meshRLECount;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)skin->split.meshRLE + k + (meshes[meshIndex * 2] & 0x7F);
""",
 "j2": """        u8 *meshes = (u8 *)skin->split.meshRLECount;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)((u8 *)(skin->split.meshRLE + k) + (meshes[meshIndex * 2] & 0x7F) * 2);
""",
 "j3": """        u8 *meshes = (u8 *)skin->split.meshRLECount;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = &((R2SkinRLE *)skin->split.meshRLE)[(meshes[meshIndex * 2] & 0x7F) + k];
""",
}
REPL = {k: [(M, v)] for k, v in V.items()}
