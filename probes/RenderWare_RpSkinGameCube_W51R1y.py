"""Wave 51 (R1): fn_8044F9E4: the copies of the skin's optimised arrays (retail reads the first
array's data with lwzx before its count) and the stream count's flags (reloaded in retail)."""
import itertools
SCORE = ["fn_8044F9E4"]
M = """        memcpy(skin->packedIndices, ((SkinVtxArray *)vertexData)[n].data,
               skin->maxWeights * ((SkinVtxArray *)vertexData)[n].num);
"""
MV = {
 "cur": M,
 "swapmul": "        memcpy(skin->packedIndices, ((SkinVtxArray *)vertexData)[n].data,\n               ((SkinVtxArray *)vertexData)[n].num * skin->maxWeights);\n",
 "ptrs": "        memcpy(skin->packedIndices, ((void **)vertexData)[n * 2],\n               skin->maxWeights * ((u32 *)vertexData)[n * 2 + 1]);\n",
 "src": "        {\n            void *src = ((SkinVtxArray *)vertexData)[n].data;\n            memcpy(skin->packedIndices, src, skin->maxWeights * ((SkinVtxArray *)vertexData)[n].num);\n        }\n",
 "len": "        {\n            u32 length = skin->maxWeights * ((SkinVtxArray *)vertexData)[n].num;\n            memcpy(skin->packedIndices, ((SkinVtxArray *)vertexData)[n].data, length);\n        }\n",
}
C = "static inline u32 SkinNumGeometryArrays(R2Geometry *geometry) {\n    u32 flags = geometry->flags;\n    u32 n = 1;\n    s32 i;\n\n    if (flags & 0x10) {\n        n++;\n    }\n    if (flags & 8) {\n        n++;\n    }\n    if (flags & 0x84) {\n"
CV = {
 "cur": C,
 "direct": "static inline u32 SkinNumGeometryArrays(R2Geometry *geometry) {\n    u32 n = 1;\n    s32 i;\n\n    if (geometry->flags & 0x10) {\n        n++;\n    }\n    if (geometry->flags & 8) {\n        n++;\n    }\n    if (geometry->flags & 0x84) {\n",
}
REPL = {}
for (mk, mv), (ck, cv) in itertools.product(MV.items(), CV.items()):
    REPL[mk + "_" + ck] = [(M, mv), (C, cv)]
