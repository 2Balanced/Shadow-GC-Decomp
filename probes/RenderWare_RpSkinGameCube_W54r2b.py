"""Wave 54 (R2): fn_8044F9E4 after the vertex-size local: the end sum, the geometry-array count's
counter and the first memcpy's operands."""
SCORE = ["fn_8044F9E4"]
END = ("    end = (u32)(instData + headerSize) + listsSize;\n", "    end = (u32)lists + listsSize;\n")
NG0 = """    if (flags & 0x84) {
        s32 count = geometry->numTexCoordSets;
        s32 i;

        for (i = 0; i < count; i++) {
            n++;
        }
    }
"""
NG = {"ic": NG0.replace("        s32 count = geometry->numTexCoordSets;\n        s32 i;\n", "        s32 i;\n        s32 count = geometry->numTexCoordSets;\n"),
      "nc": NG0.replace("        s32 count = geometry->numTexCoordSets;\n        s32 i;\n\n        for (i = 0; i < count; i++) {", "        s32 i;\n\n        for (i = 0; i < geometry->numTexCoordSets; i++) {"),
      "top": None}
MC0 = """        memcpy(skin->packedIndices, ((SkinVtxArray *)vertexData)[n].data,
               skin->maxWeights * ((SkinVtxArray *)vertexData)[n].num);
"""
MC = {"m1": """        memcpy(skin->packedIndices, *(void **)((u8 *)vertexData + n * 8),
               skin->maxWeights * ((SkinVtxArray *)vertexData)[n].num);
""",
      "m2": """        memcpy(skin->packedIndices, ((void **)vertexData)[n * 2],
               skin->maxWeights * ((SkinVtxArray *)vertexData)[n].num);
"""}
REPL = {"e": [END]}
for a, b in NG.items():
    if b: REPL["e_" + a] = [END, (NG0, b)]
for a, b in MC.items():
    REPL["e_" + a] = [END, (MC0, b)]
