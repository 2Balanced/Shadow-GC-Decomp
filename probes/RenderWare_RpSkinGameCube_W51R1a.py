"""Wave 51 (R1): fn_8044F740's run address: forms not tried before (fields read straight from an
indexed run list, byte index products, start/first as the RLE start index)."""
SCORE = ["fn_8044F740"]
OLD = """        u32 first = (meshes[meshIndex * 2] & 0x7F) * 2;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)((u8 *)(skin->split.meshRLE + k) + first);
            u8 start = run->start;
            u8 length = run->length;
"""
def mk(first, body):
    return OLD.replace("        u32 first = (meshes[meshIndex * 2] & 0x7F) * 2;\n", first).replace(
        "            R2SkinRLE *run = (R2SkinRLE *)((u8 *)(skin->split.meshRLE + k) + first);\n            u8 start = run->start;\n            u8 length = run->length;\n", body)
F1 = "        u32 first = meshes[meshIndex * 2] & 0x7F;\n"
F2 = "        u32 first = (meshes[meshIndex * 2] & 0x7F) * 2;\n"
V = {
 "b1": (F1, "            u8 *rle = (u8 *)skin->split.meshRLE + 2 * (first + k);\n            u8 start = rle[0];\n            u8 length = rle[1];\n"),
 "b2": (F1, "            u8 start = ((u8 *)skin->split.meshRLE)[(first + k) * 2];\n            u8 length = ((u8 *)skin->split.meshRLE)[(first + k) * 2 + 1];\n"),
 "b3": (F2, "            u8 start = ((u8 *)skin->split.meshRLE)[k * 2 + first];\n            u8 length = ((u8 *)skin->split.meshRLE)[k * 2 + first + 1];\n"),
 "b4": (F2, "            u8 start = ((u8 *)(skin->split.meshRLE + k))[first];\n            u8 length = ((u8 *)(skin->split.meshRLE + k))[first + 1];\n"),
 "b5": (F1, "            u8 start = ((R2SkinRLE *)skin->split.meshRLE)[first + k].start;\n            u8 length = ((R2SkinRLE *)skin->split.meshRLE)[first + k].length;\n"),
 "b6": (F1, "            u8 start = ((R2SkinRLE *)skin->split.meshRLE)[k + first].start;\n            u8 length = ((R2SkinRLE *)skin->split.meshRLE)[k + first].length;\n"),
 "b7": (F2, "            u8 *rle = (u8 *)&skin->split.meshRLE[k];\n            u8 start = rle[first];\n            u8 length = rle[first + 1];\n"),
 "b8": (F2, "            u8 *rle = first + (u8 *)skin->split.meshRLE;\n            u8 start = rle[k * 2];\n            u8 length = rle[k * 2 + 1];\n"),
 "b9": (F2, "            R2SkinRLE *run = (R2SkinRLE *)((u8 *)skin->split.meshRLE + first) + k;\n            u8 start = run->start;\n            u8 length = run->length;\n"),
}
REPL = {k: [(OLD, mk(*v))] for k, v in V.items()}
