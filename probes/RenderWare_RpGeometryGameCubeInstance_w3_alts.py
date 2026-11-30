"""Wave 44 (w3): fn_8046C0D4, alternative spellings for tools/shapesearch.py (the list placement
and the second loop). Retail: lists = instance data + headerSize in r23, then lists + listsSize
in r3, + 31, masked into r24; the loop holds the mesh's indices in r28, its offset in r27 and
the counter in r25."""
T = "    for (i = 0; i < geom->mesh->numMeshes; i++) {\n        listSize = fn_8046B094(desc, 1, RPMESHES(geom->mesh)[i].numIndices);\n        fn_8046B0E0((void **)lists, i, listSize, data);\n"
ALTS = {
    "place": ("    lists = (RwGameCubeDisplayList *)((u8 *)header + headerSize);\n    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n" + T, [
        "    lists = (RwGameCubeDisplayList *)(instData + headerSize);\n    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n" + T,
        "    lists = (RwGameCubeDisplayList *)(instData + headerSize);\n    data = (u8 *)lists + listsSize;\n    data = (u8 *)(((u32)data + 31) & ~31);\n" + T,
        "    lists = (RwGameCubeDisplayList *)(instData + headerSize);\n    data = (u8 *)((u32)((u8 *)lists + listsSize + 31) & ~31);\n" + T,
        "    lists = (RwGameCubeDisplayList *)(instData + headerSize);\n    data = (u8 *)(((u32)((u8 *)lists + listsSize) + 31) & ~31);\n" + T,
        "    lists = (RwGameCubeDisplayList *)(instData + headerSize);\n    data = (u8 *)(((u32)lists + listsSize + 31) & 0xFFFFFFE0);\n" + T,
        "    lists = (RwGameCubeDisplayList *)((u8 *)header + headerSize);\n    data = (u8 *)lists + listsSize;\n    data = (u8 *)(((u32)data + 31) & ~31);\n" + T,
    ]),
    "idx": ("        meshIndices = RPMESHES(geom->mesh)[i].indices;\n        GeometryIndices(geom, indices, meshIndices);\n", [
        "        GeometryIndices(geom, indices, RPMESHES(geom->mesh)[i].indices);\n",
    ]),
    "step": ("        data += listSize;\n        lists++;\n    }\n    fn_8046F208(desc, header, &arrays, data);\n", [
        "        lists++;\n        data += listSize;\n    }\n    fn_8046F208(desc, header, &arrays, data);\n",
    ]),
}
ALTS_MODE = "cross"
