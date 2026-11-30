"""Wave 43, RenderWare/RpSkinGameCube: fn_8044F740, run loop counter and offset types."""
SCORE = ["fn_8044F740"]
M = """        u32 first = (meshes[meshIndex * 2] & 0x7F) * 2;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)((u8 *)(skin->split.meshRLE + k) + first);
"""
V = {
 "h1": """        s32 first = (meshes[meshIndex * 2] & 0x7F) * 2;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)((u8 *)(skin->split.meshRLE + k) + first);
""",
 "h2": """        u32 first = (meshes[meshIndex * 2] & 0x7F) * 2;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            u8 *runs = (u8 *)skin->split.meshRLE;
            R2SkinRLE *run = (R2SkinRLE *)(runs + k * 2 + first);
""",
 "h3": """        u32 first = (meshes[meshIndex * 2] & 0x7F) * 2;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns * 2; k += 2) {
            R2SkinRLE *run = (R2SkinRLE *)((u8 *)skin->split.meshRLE + k + first);
""",
 "h4": """        u32 first = (meshes[meshIndex * 2] & 0x7F) * 2;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;
        u32 offset = 0;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)((u8 *)skin->split.meshRLE + offset + first);
            offset += 2;
""",
}
REPL = {k: [(M, v)] for k, v in V.items()}
