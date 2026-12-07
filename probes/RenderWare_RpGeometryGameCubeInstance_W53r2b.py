"""Wave 53 (R2): fn_8046B79C without the tail inline (a plain mesh loop also copies the counter's
zero): the end sum (opt_dead_assignments off) and an s32 size copy before the allocation."""
SCORE = ["fn_8046B79C"]
orig = open("build/t/geo_orig.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
cur = open("src/RenderWare/RpGeometryGameCubeInstance.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
A = orig.index("/* Instances a geometry into display lists that index each attribute array separately")
B = orig.index("/* The same for a geometry drawn with its own arrays")
F = orig[A:B]
def V(*pairs, pragma=True, decl=None):
    f = F
    for a, b in pairs:
        assert a in f, a
        f = f.replace(a, b, 1)
    if decl is not None:
        d0 = f.index("{\n", f.index("RwResEntry *fn_8046B79C(")) + 2
        d1 = f.index("\n\n", d0)
        f = f[:d0] + decl + f[d1:]
    if pragma:
        f = f.replace("RwResEntry *fn_8046B79C(", "#pragma opt_dead_assignments off\nRwResEntry *fn_8046B79C(").rstrip("\n") + "\n#pragma opt_dead_assignments reset\n\n"
    return [(cur, orig[:A] + f + orig[B:])]
END = ("    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n", "    end = (u32)lists + listsSize;\n    data = (u8 *)((end + 31) & ~31);\n")
DECL = ("    s32 numVertices;\n", "    s32 numVertices;\n    u32 end;\n    s32 instSize;\n")
CP = ("    entry = (RwResEntry *)RwMalloc(", "    instSize = size;\n    entry = (RwResEntry *)RwMalloc(")
FL = ("    DCFlushRange(header, size);\n", "    DCFlushRange(header, instSize);\n")
REPL = {"e": V(END, DECL), "es": V(END, DECL, CP, FL), "s": V(DECL, CP, FL, pragma=False),
        "es_u": V(END, ("    s32 numVertices;\n", "    s32 numVertices;\n    u32 end;\n    u32 instSize;\n"), CP, FL)}
LI = ("    lists = (RwGameCubeDisplayList *)((u8 *)header + headerSize);\n", "    lists = (RwGameCubeDisplayList *)(instData + headerSize);\n")
REPL = {"esi": V(END, DECL, CP, FL, LI), "ei": V(END, DECL, LI), "si": V(DECL, CP, FL, LI, pragma=False),
        "esi_u": V(END, ("    s32 numVertices;\n", "    s32 numVertices;\n    u32 end;\n    u32 instSize;\n"), CP, FL, LI)}
L0 = F[F.index("    for (i = 0; i < geom->mesh->numMeshes; i++) {\n        if (geom->flags & 1) {\n            fn_8046D8C8(*(u16 **)meshData[i], RPMESHES(geom->mesh)[i].numIndices, &numLists,\n                        &numVertices, 1);\n        } else {\n            numVertices = RPMESHES(geom->mesh)[i].numIndices;\n            numLists = 1;"):F.index("    fn_8046F208(")]
MO = "((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices"
MD = "*(void **)((u8 *)meshData + moff)"
LX = """    for (i = 0, offset = 0, moff = 0; i < geom->mesh->numMeshes; i++) {
        if (geom->flags & 1) {
            fn_8046D8C8(*(u16 **)%s, %s, &numLists, &numVertices, 1);
        } else {
            numVertices = %s;
            numLists = 1;
        }
        listSize = fn_8046B094(desc, numLists, numVertices);
        fn_8046B0E0((void **)lists, i, listSize, data);
        FillIndices(geom, (u16 **)%s, indices);
        fn_8046E594(desc, lists, indices, %s, geom->flags & 1,
                    fn_8046ACBC(desc), 1, primitive, NULL);
        data += listSize;
        offset += sizeof(RpMesh);
        moff += sizeof(void *);
        lists++;
    }
""" % (MD, MO, MO, MD, MO)
DECL2 = ("    s32 numVertices;\n", "    s32 numVertices;\n    u32 end;\n    s32 instSize;\n    u32 offset;\n    u32 moff;\n")
REPL = {"x": V(END, DECL2, CP, FL, (L0, LX)), "x_u": V(END, ("    s32 numVertices;\n", "    s32 numVertices;\n    u32 end;\n    u32 instSize;\n    u32 offset;\n    u32 moff;\n"), CP, FL, (L0, LX)),
        "x_noc": V(END, DECL2, (L0, LX))}
INLS = """static inline void IndexedMeshLists(RpGeometry *geom, RwGameCubeVtxDesc *desc, void ***meshData, u16 **indices,
                                    RwGameCubeDisplayList **lists, u8 **data, u32 primitive, u32 *listSize,
                                    s32 *numLists, s32 *numVertices, u32 k) {
@@L@@
    for (@@I@@; k < geom->mesh->numMeshes; k++) {
        if (geom->flags & 1) {
            fn_8046D8C8(*(u16 **)%s, %s, numLists, numVertices, 1);
        } else {
            *numVertices = %s;
            *numLists = 1;
        }
        *listSize = fn_8046B094(desc, *numLists, *numVertices);
        fn_8046B0E0((void **)*lists, k, *listSize, *data);
        FillIndices(geom, (u16 **)%s, indices);
        fn_8046E594(desc, *lists, indices, %s, geom->flags & 1,
                    fn_8046ACBC(desc), 1, primitive, NULL);
        *data += *listSize;
        offset += sizeof(RpMesh);
        moff += sizeof(void *);
        (*lists)++;
    }
}

""" % ("*(void **)((u8 *)*meshData + moff)", MO, MO, "*(void **)((u8 *)*meshData + moff)", MO)
CALL = "    i = 0;\n    IndexedMeshLists(geom, desc, &meshData, indices, &lists, &data, primitive, &listSize, &numLists, &numVertices, i);\n"
HOOK = "/* Instances a geometry into display lists that index each attribute array separately"
def XI(locs, init, decl=DECL, extra=()):
    inl = INLS.replace("@@L@@\n", locs).replace("@@I@@", init)
    r = V(END, decl, CP, FL, (L0, CALL), *extra)
    (o, f), = r
    f = f.replace(HOOK, inl + HOOK, 1)
    return [(o, f)]
REPL = {
 "xi_om": XI("    u32 offset;\n    u32 moff;\n", "offset = 0, moff = 0"),
 "xi_mo": XI("    u32 moff;\n    u32 offset;\n", "offset = 0, moff = 0"),
 "xi_om2": XI("    u32 offset;\n    u32 moff;\n", "moff = 0, offset = 0"),
}
