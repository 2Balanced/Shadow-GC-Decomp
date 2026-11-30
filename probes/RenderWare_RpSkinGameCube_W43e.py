"""Wave 43, RenderWare/RpSkinGameCube: fn_8044F740, a byte offset of its own for the runs."""
SCORE = ["fn_8044F740"]
M = """        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)((u8 *)(skin->split.meshRLE + k) + first);
            u8 start = run->start;
            u8 length = run->length;
            u8 j;

            for (j = 0; j < length; j++) {
                *cursor++ = start + j;
            }
        }
"""
V = {
 "i1": """        s32 k;
        u32 offset = 0;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)((u8 *)skin->split.meshRLE + offset + first);
            u8 start = run->start;
            u8 length = run->length;
            u8 j;

            for (j = 0; j < length; j++) {
                *cursor++ = start + j;
            }
            offset += 2;
        }
""",
 "i2": """        s32 k;
        u32 offset = 0;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)(first + ((u8 *)skin->split.meshRLE + offset));
            u8 start = run->start;
            u8 length = run->length;
            u8 j;

            for (j = 0; j < length; j++) {
                *cursor++ = start + j;
            }
            offset += 2;
        }
""",
 "i3": """        s32 k;
        u32 offset;

        for (k = 0, offset = 0; k < numRuns; k++, offset += 2) {
            R2SkinRLE *run = (R2SkinRLE *)((u8 *)skin->split.meshRLE + offset + first);
            u8 start = run->start;
            u8 length = run->length;
            u8 j;

            for (j = 0; j < length; j++) {
                *cursor++ = start + j;
            }
        }
""",
}
REPL = {k: [(M, v)] for k, v in V.items()}
