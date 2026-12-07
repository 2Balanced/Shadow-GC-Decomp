"""Wave 54 (R2): fn_8044F9E4 (d1's end sum, counter by pointer), the first memcpy's operands
evaluated apart."""
exec(open("probes/RenderWare_RpSkinGameCube_W54r2g.py").read())
BASE = [(L0, L1), (NG0, NG1), C1, C2, DECLS["first"]]
MC0 = """        memcpy(skin->packedIndices, ((SkinVtxArray *)vertexData)[n].data,
               skin->maxWeights * ((SkinVtxArray *)vertexData)[n].num);
"""
MC = {"s1": """        {
            u32 bytes = skin->maxWeights * ((SkinVtxArray *)vertexData)[n].num;
            memcpy(skin->packedIndices, ((SkinVtxArray *)vertexData)[n].data, bytes);
        }
""", "s2": """        {
            void *src = ((SkinVtxArray *)vertexData)[n].data;
            memcpy(skin->packedIndices, src, skin->maxWeights * ((SkinVtxArray *)vertexData)[n].num);
        }
""", "s3": """        memcpy(skin->packedIndices, ((SkinVtxArray *)vertexData)[n].data,
               ((SkinVtxArray *)vertexData)[n].num * skin->maxWeights);
""", "s4": """        memcpy(skin->packedIndices, (&((SkinVtxArray *)vertexData)[n])->data,
               skin->maxWeights * (&((SkinVtxArray *)vertexData)[n])->num);
""", "s5": """        {
            SkinVtxArray *a = (SkinVtxArray *)vertexData;
            memcpy(skin->packedIndices, a[n].data, skin->maxWeights * a[n].num);
            memcpy(skin->packedWeights, a[n + 1].data, skin->maxWeights * a[n + 1].num);
        }
"""}
MC2 = """        memcpy(skin->packedWeights, ((SkinVtxArray *)vertexData)[n + 1].data,
               skin->maxWeights * ((SkinVtxArray *)vertexData)[n + 1].num);
"""
REPL = {k: BASE + [(MC0, v)] for k, v in MC.items()}
REPL["s5"].append((MC2, ""))
MC.update({"s6": """        {
            SkinVtxArray *a = (SkinVtxArray *)vertexData;
            memcpy(skin->packedIndices, a[n].data, skin->maxWeights * a[n].num);
        }
""", "s7": """        memcpy(skin->packedIndices, ((SkinVtxArray *)vertexData)[n].data,
               skin->maxWeights * ((SkinVtxArray *)vertexData)[n].num);
        vertexData = vertexData;
"""})
REPL = {k: BASE + [(MC0, MC[k])] for k in ("s6",)}
REPL = {"nc_s6": [(L0, L1), (NG0, NG2), C1, C2, DECLS["first"], (MC0, MC["s6"])]}
REPL["s6"] = BASE + [(MC0, MC["s6"])]
