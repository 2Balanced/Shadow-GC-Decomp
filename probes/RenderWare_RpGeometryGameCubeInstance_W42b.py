r'''Wave 42: fn_8046C0D4 with its attribute arrays set up by an inline helper (its loop's counter and
walker are numbered after the caller's variables).'''
SCORE = ["fn_8046C0D4"]
OLD = r'''    morph = geom->morphTarget;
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
'''
HELP = r'''/* The attribute arrays of a geometry, by GX attribute. */
static inline void GeometryArrays(RpGeometry *geom, RwGameCubeArrays *arrays) {
    RpMorphTarget *morph = geom->morphTarget;
    s32 j;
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

'''
ANCH = "RwResEntry *fn_8046C0D4(RpGeometry *geom, void *owner, RwResEntry **ownerRef) {\n"
REPL = {
    "base": [],
    "helper": [(ANCH, HELP + ANCH), (OLD, "    GeometryArrays(geom, &arrays);\n")],
}
import importlib.util, os
_spec = importlib.util.spec_from_file_location("w42", os.path.join(os.path.dirname(os.path.abspath(__file__)), "RenderWare_RpGeometryGameCubeInstance_W42.py"))
_w42 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_w42)
REPL["helper_alpha"] = [(ANCH, HELP + ANCH), (OLD, "    GeometryArrays(geom, &arrays);\n")] + _w42.REPL["inline_fn"]
HDR_OLD = "    instSize = size;\n    instData = (u8 *)(entry + 1);\n    memset(instData, 0, size);\n    header = (RwGameCubeInstHeader *)instData;\n"
L_OLD = "    lists = (RwGameCubeDisplayList *)((u8 *)header + headerSize);\n"
REPL["helper_alpha_l1"] = REPL["helper_alpha"] + [(L_OLD, "    lists = (RwGameCubeDisplayList *)(instData + headerSize);\n")]
