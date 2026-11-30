"""Wave 44 (w3): fn_8046C0D4 with its index and array set-up through inline helpers (their
parameters are compiler temporaries, which GC/1.3.2 colours ahead of the caller's locals: retail
holds the mesh's indices in r28, above the loop's offset r27 and counter r25)."""
SCORE = ["fn_8046C0D4"]
ANCH = "RwResEntry *fn_8046C0D4(RpGeometry *geom, void *owner, RwResEntry **ownerRef) {\n"
IDX_OLD = """        meshIndices = RPMESHES(geom->mesh)[i].indices;
        if (RWGAMECUBEGEOMFORMAT(geom) == NULL) {
            fn_80462E1C();
        }
        indices[GX_VA_POS] = meshIndices;
        if (geom->flags & 0x10) {
            indices[GX_VA_NRM] = meshIndices;
        }
        if (geom->flags & 8) {
            indices[GX_VA_CLR0] = meshIndices;
        }
        if (geom->flags & 0x84) {
            for (j = 0; j < geom->numTexCoordSets; j++) {
                indices[GX_VA_TEX0 + j] = meshIndices;
            }
        }
"""
IDX_FN = """/* One index list for every attribute array a geometry has. */
static inline void GeometryIndices(RpGeometry *geom, u16 **indices, u16 *meshIndices) {
    s32 j;

    if (RWGAMECUBEGEOMFORMAT(geom) == NULL) {
        fn_80462E1C();
    }
    indices[GX_VA_POS] = meshIndices;
    if (geom->flags & 0x10) {
        indices[GX_VA_NRM] = meshIndices;
    }
    if (geom->flags & 8) {
        indices[GX_VA_CLR0] = meshIndices;
    }
    if (geom->flags & 0x84) {
        for (j = 0; j < geom->numTexCoordSets; j++) {
            indices[GX_VA_TEX0 + j] = meshIndices;
        }
    }
}

"""
ARR_OLD = """    if (RWGAMECUBEGEOMFORMAT(geom) == NULL) {
        fn_80462E1C();
    }
    morph = geom->morphTarget;
    arrays.num[GX_VA_POS] = geom->numVertices;
    arrays.data[GX_VA_POS] = morph->verts;
    if (geom->flags & 0x10) {
        arrays.num[GX_VA_NRM] = geom->numVertices;
        arrays.data[GX_VA_NRM] = morph->normals;
    }
    if (geom->flags & 8) {
        arrays.num[GX_VA_CLR0] = geom->numVertices;
        arrays.data[GX_VA_CLR0] = geom->preLitLum;
    }
    if (geom->flags & 0x84) {
        for (j = 0; j < geom->numTexCoordSets; j++) {
            arrays.num[GX_VA_TEX0 + j] = geom->numVertices;
            arrays.data[GX_VA_TEX0 + j] = geom->texCoords[j];
        }
    }

    headerSize = fn_8046EE8C(desc);
    listsSize = geom->mesh->numMeshes * 8;
    size = headerSize + listsSize;
    size += 31;
    primitive = (geom->flags & 1) ? 0x98 : 0x90;
    for (i = 0; i < geom->mesh->numMeshes; i++) {
        size += fn_8046B094(desc, 1, RPMESHES(geom->mesh)[i].numIndices);
    }
    size += fn_8046EEA0(desc, &arrays);
"""
ARR_FN = """/* The attribute arrays of a geometry, by GX attribute. */
static inline void GeometryArrays(RpGeometry *geom, RwGameCubeArrays *arrays) {
    RpMorphTarget *morph;
    s32 j;

    if (RWGAMECUBEGEOMFORMAT(geom) == NULL) {
        fn_80462E1C();
    }
    morph = geom->morphTarget;
    arrays->num[GX_VA_POS] = geom->numVertices;
    arrays->data[GX_VA_POS] = morph->verts;
    if (geom->flags & 0x10) {
        arrays->num[GX_VA_NRM] = geom->numVertices;
        arrays->data[GX_VA_NRM] = morph->normals;
    }
    if (geom->flags & 8) {
        arrays->num[GX_VA_CLR0] = geom->numVertices;
        arrays->data[GX_VA_CLR0] = geom->preLitLum;
    }
    if (geom->flags & 0x84) {
        for (j = 0; j < geom->numTexCoordSets; j++) {
            arrays->num[GX_VA_TEX0 + j] = geom->numVertices;
            arrays->data[GX_VA_TEX0 + j] = geom->texCoords[j];
        }
    }
}

"""
ARR_NEW = "    GeometryArrays(geom, &arrays);\n" + ARR_OLD[ARR_OLD.index("\n    headerSize = fn_8046EE8C(desc);"):]
DM = "    u16 *meshIndices;\n"
DJ = "    s32 j;\n"
DMO = "    RpMorphTarget *morph;\n"
REPL = {
    "cur": [],
    "idx": [(ANCH, IDX_FN + ANCH), (IDX_OLD, "        GeometryIndices(geom, indices, RPMESHES(geom->mesh)[i].indices);\n"), (DM, "")],
    "idx_var": [(ANCH, IDX_FN + ANCH), (IDX_OLD, "        meshIndices = RPMESHES(geom->mesh)[i].indices;\n        GeometryIndices(geom, indices, meshIndices);\n")],
    "arr": [(ANCH, ARR_FN + ANCH), (ARR_OLD, ARR_NEW), (DMO, "")],
    "both": [(ANCH, ARR_FN + IDX_FN + ANCH), (ARR_OLD, ARR_NEW), (IDX_OLD, "        GeometryIndices(geom, indices, RPMESHES(geom->mesh)[i].indices);\n"), (DM, ""), (DJ, ""), (DMO, "")],
}

# anchored in fn_8046C0D4 (fn_8046B79C has the same lines first)
CA = "    desc = fn_8046BEC4(geom);\n"
ARRC = [(CA + ARR_OLD, CA + ARR_NEW)]
DM = ("    s32 instSize;\n    u16 *meshIndices;\n", "    s32 instSize;\n")
DMO = ("    u8 *data;\n    RpMorphTarget *morph;\n    RwGameCubeDisplayList *lists;\n", "    u8 *data;\n    RwGameCubeDisplayList *lists;\n")
DJ = ("    u32 headerSize;\n    s32 j;\n", "    u32 headerSize;\n")
IDXC = (IDX_OLD, "        GeometryIndices(geom, indices, RPMESHES(geom->mesh)[i].indices);\n")
IDXV = (IDX_OLD, "        meshIndices = RPMESHES(geom->mesh)[i].indices;\n        GeometryIndices(geom, indices, meshIndices);\n")
REPL = {
    "cur": [],
    "idx": [(ANCH, IDX_FN + ANCH), IDXC, DM],
    "idx_var": [(ANCH, IDX_FN + ANCH), IDXV],
    "arr": [(ANCH, ARR_FN + ANCH)] + ARRC + [DMO],
    "both": [(ANCH, ARR_FN + IDX_FN + ANCH)] + ARRC + [IDXC, DM, DJ, DMO],
    "both_var": [(ANCH, ARR_FN + IDX_FN + ANCH)] + ARRC + [IDXV, DJ, DMO],
}
