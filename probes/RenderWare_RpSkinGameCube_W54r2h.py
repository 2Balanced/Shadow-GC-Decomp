"""Wave 54 (R2): fn_8044F9E4 (d1's end sum, counter by pointer), the first memcpy's operands as
word-array reads (retail reads the data with lwzx and the count off a separate sum)."""
exec(open("probes/RenderWare_RpSkinGameCube_W54r2g.py").read())
BASE = [(L0, L1), (NG0, NG1), C1, C2, DECLS["first"]]
MC0 = """        memcpy(skin->packedIndices, ((SkinVtxArray *)vertexData)[n].data,
               skin->maxWeights * ((SkinVtxArray *)vertexData)[n].num);
"""
MC = {"w1": """        memcpy(skin->packedIndices, ((void **)vertexData)[n * 2],
               skin->maxWeights * ((u32 *)vertexData)[n * 2 + 1]);
""", "w2": """        memcpy(skin->packedIndices, *(void **)((u8 *)vertexData + n * 8),
               skin->maxWeights * *(u32 *)((u8 *)vertexData + n * 8 + 4));
""", "w3": """        memcpy(skin->packedIndices, ((SkinVtxArray *)vertexData)[n].data,
               skin->maxWeights * ((u32 *)vertexData)[n * 2 + 1]);
""", "w4": """        memcpy(skin->packedIndices, ((void **)vertexData)[n * 2],
               skin->maxWeights * ((SkinVtxArray *)vertexData)[n].num);
"""}
REPL = {k: BASE + [(MC0, v)] for k, v in MC.items()}
