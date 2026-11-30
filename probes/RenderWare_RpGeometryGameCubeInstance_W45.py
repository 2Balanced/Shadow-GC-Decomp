"""Wave 45 (w1): fn_8046C0D4's mesh loop in an inline helper (the copied zero of a second
induction variable comes from an inlined loop)."""
SCORE = ["fn_8046C0D4"]
OLD = """    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);
    for (k = 0, offset = 0; k < geom->mesh->numMeshes; k++) {
        listSize = fn_8046B094(desc, 1, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices);
        fn_8046B0E0((void **)lists, k, listSize, data);
        GeometryIndices(geom, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->indices);
        fn_8046E594(desc, lists, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices, 0, fn_8046ACBC(desc), 1,
                    primitive, NULL);
        data += listSize;
        offset += sizeof(RpMesh);
        lists++;
    }
"""
ANCH = "RwResEntry *fn_8046C0D4(RpGeometry *geom, void *owner, RwResEntry **ownerRef) {"
BODY = """        listSize = fn_8046B094(desc, 1, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices);
        fn_8046B0E0((void **)lists, k, listSize, data);
        GeometryIndices(geom, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->indices);
        fn_8046E594(desc, lists, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices, 0, fn_8046ACBC(desc), 1,
                    primitive, NULL);
        data += listSize;
        offset += sizeof(RpMesh);
        lists++;
    }
"""
def helper(decls, params, call, align_inside):
    h = "static inline u8 *BuildMeshLists(%s) {\n%s\n" % (params, decls)
    if align_inside:
        h += "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n"
    h += "    for (k = 0, offset = 0; k < geom->mesh->numMeshes; k++) {\n" + BODY + "    return data;\n}\n\n"
    return [(ANCH, h + ANCH), (OLD, call)]
REPL = {}
P1 = "RpGeometry *geom, RwGameCubeVtxDesc *desc, RwGameCubeDisplayList *lists, u8 *data, u16 **indices, u32 primitive"
P2 = "RpGeometry *geom, RwGameCubeVtxDesc *desc, RwGameCubeDisplayList *lists, u32 listsSize, u16 **indices, u32 primitive"
D = {"kol": "    u32 k;\n    u32 offset;\n    u32 listSize;\n", "okl": "    u32 offset;\n    u32 k;\n    u32 listSize;\n",
     "lko": "    u32 listSize;\n    u32 k;\n    u32 offset;\n", "lok": "    u32 listSize;\n    u32 offset;\n    u32 k;\n",
     "klo": "    u32 k;\n    u32 listSize;\n    u32 offset;\n", "olk": "    u32 offset;\n    u32 listSize;\n    u32 k;\n"}
for dk, dv in D.items():
    REPL["h1_" + dk] = helper(dv, P1, "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n    data = BuildMeshLists(geom, desc, lists, data, indices, primitive);\n", False)
    REPL["h2_" + dk] = helper(dv + "    u8 *data;\n", P2, "    data = BuildMeshLists(geom, desc, lists, listsSize, indices, primitive);\n", True)
    REPL["h3_" + dk] = helper(dv.replace("    u32 offset;\n", "") + "    u8 *data;\n    u32 offset;\n", P2, "    data = BuildMeshLists(geom, desc, lists, listsSize, indices, primitive);\n", True)
BODYK = """        listSize = fn_8046B094(desc, 1, RPMESHES(geom->mesh)[k].numIndices);
        fn_8046B0E0((void **)lists, k, listSize, data);
        GeometryIndices(geom, indices, RPMESHES(geom->mesh)[k].indices);
        fn_8046E594(desc, lists, indices, RPMESHES(geom->mesh)[k].numIndices, 0, fn_8046ACBC(desc), 1,
                    primitive, NULL);
        data += listSize;
        lists++;
    }
"""
def helperk(decls, params, call, align_inside, step="lists++"):
    h = "static inline u8 *BuildMeshLists(%s) {\n%s\n" % (params, decls)
    if align_inside:
        h += "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n"
    b = BODYK
    if step != "lists++":
        b = b.replace("        data += listSize;\n        lists++;\n", step)
    h += "    for (k = 0; k < geom->mesh->numMeshes; k++) {\n" + b + "    return data;\n}\n\n"
    return [(ANCH, h + ANCH), (OLD, call)]
for dk, dv in {"kl": "    u32 k;\n    u32 listSize;\n", "lk": "    u32 listSize;\n    u32 k;\n"}.items():
    REPL["k1_" + dk] = helperk(dv, P1, "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n    data = BuildMeshLists(geom, desc, lists, data, indices, primitive);\n", False)
    REPL["k2_" + dk] = helperk(dv + "    u8 *data;\n", P2, "    data = BuildMeshLists(geom, desc, lists, listsSize, indices, primitive);\n", True)
    REPL["k2l_" + dk] = helperk(dv + "    u8 *data;\n", P2, "    data = BuildMeshLists(geom, desc, lists, listsSize, indices, primitive);\n", True, "        lists++;\n        data += listSize;\n")
