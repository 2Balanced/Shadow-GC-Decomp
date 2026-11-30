"""Wave 43, RenderWare/RpSkinGameCube: fn_8044F740, the mesh's run list."""
SCORE = ["fn_8044F740"]
M = """        R2SkinRLE *mesh = &((R2SkinRLE *)skin->split.meshRLECount)[meshIndex];
        u32 first = mesh->start & 0x7F;
        s32 numRuns = mesh->length;
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = &((R2SkinRLE *)skin->split.meshRLE)[first + k];
"""
V = {
 "a": """        u8 *meshes = (u8 *)skin->split.meshRLECount;
        u32 first = meshes[meshIndex * 2] & 0x7F;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)skin->split.meshRLE + k + first;
""",
 "b": """        u8 *meshes = (u8 *)skin->split.meshRLECount;
        u32 first = meshes[meshIndex * 2] & 0x7F;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = &((R2SkinRLE *)skin->split.meshRLE)[first + k];
""",
 "c": """        u8 *meshes = (u8 *)skin->split.meshRLECount;
        u32 first = meshes[meshIndex * 2] & 0x7F;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = &((R2SkinRLE *)skin->split.meshRLE)[k] + first;
""",
 "d": """        u32 first = ((u8 *)skin->split.meshRLECount)[meshIndex * 2] & 0x7F;
        s32 numRuns = ((u8 *)skin->split.meshRLECount)[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)skin->split.meshRLE + k + first;
""",
}
REPL = {k: [(M, v)] for k, v in V.items()}
