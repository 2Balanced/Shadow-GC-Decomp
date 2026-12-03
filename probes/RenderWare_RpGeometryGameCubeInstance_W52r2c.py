"""Wave 52 (R2): fn_8046B79C - the mesh loop as an inline with the counter a by-value parameter
(RpSkinGameCube fn_80450938's lever)."""
SCORE = ["fn_8046B79C"]
orig = open("src/RenderWare/RpGeometryGameCubeInstance.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
A = orig.index("RwResEntry *fn_8046B79C(RpGeometry *geom, void *owner, RwResEntry **ownerRef) {\n")
B = orig.index("/* The same for a geometry drawn with its own arrays")
F = orig[A:B]
L0 = F.index("    for (i = 0; i < geom->mesh->numMeshes; i++) {\n        if (geom->flags & 1) {\n            fn_8046D8C8(*(u16 **)meshData[i], RPMESHES(geom->mesh)[i].numIndices, &numLists,\n                        &numVertices, 1);\n        } else {\n            numVertices = RPMESHES(geom->mesh)[i].numIndices;\n            numLists = 1;")
L1 = F.index("    fn_8046F208(")
BODY = """    for (%s; k < geom->mesh->numMeshes; k++) {
        if (geom->flags & 1) {
            fn_8046D8C8(*(u16 **)%s, %s, numLists, numVertices, 1);
        } else {
            *numVertices = %s;
            *numLists = 1;
        }
        *listSize = fn_8046B094(desc, *numLists, *numVertices);
        fn_8046B0E0((void **)%s, k, *listSize, *data);
        FillIndices(geom, (u16 **)%s, indices);
        fn_8046E594(desc, %s, indices, %s, geom->flags & 1,
                    fn_8046ACBC(desc), 1, primitive, NULL);
        *data += *listSize;
%s    }
"""
SIG = ("static inline void IndexedMeshLists(RpGeometry *geom, RwGameCubeVtxDesc *desc, void ***meshData, u16 **indices,\n"
       "                                    RwGameCubeDisplayList **lists, u8 **data, u32 primitive, u32 *listSize,\n"
       "                                    s32 *numLists, s32 *numVertices, u32 k) {\n")
def V(locs, init, md, mesh, lst, steps, lists_in=None):
    body = BODY % (init, md, mesh, mesh, lst, md, lst, mesh, steps)
    inl = SIG + locs + "\n" + body + "}\n\n"
    call = "    i = 0;\n    IndexedMeshLists(geom, desc, &meshData, indices, &lists, &data, primitive, &listSize, &numLists, &numVertices, i);\n"
    f = F[:L0] + call + F[L1:]
    o = orig.replace(F, f).replace("/* Instances a geometry into display lists that index each attribute array separately", inl + "/* Instances a geometry into display lists that index each attribute array separately", 1)
    return [(orig, o)]
MI = "RPMESHES(geom->mesh)[k].numIndices"
MO = "((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices"
REPL = {
 "a": V("", "", "(*meshData)[k]", MI, "&(*lists)[k]", ""),
 "b": V("", "", "(*meshData)[k]", MI, "*lists", "        (*lists)++;\n"),
 "c": V("    u32 offset;\n", "offset = 0", "(*meshData)[k]", MO, "*lists", "        offset += sizeof(RpMesh);\n        (*lists)++;\n"),
 "d": V("    u32 offset;\n    u32 moff;\n", "offset = 0, moff = 0", "*(void **)((u8 *)*meshData + moff)", MO, "*lists",
        "        offset += sizeof(RpMesh);\n        moff += sizeof(void *);\n        (*lists)++;\n"),
 "e": V("    u32 moff;\n    u32 offset;\n", "offset = 0, moff = 0", "*(void **)((u8 *)*meshData + moff)", MO, "*lists",
        "        offset += sizeof(RpMesh);\n        moff += sizeof(void *);\n        (*lists)++;\n"),
}
