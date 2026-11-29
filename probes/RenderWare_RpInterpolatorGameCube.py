"""RenderWare/RpInterpolatorGameCube.c (wave 42): fn_80464814, the morph-target interpolation into
the instanced arrays. Retail keeps the component size in r31 above start/end and the parameters;
GC/2.7 puts a single size variable below the parameters."""
SYMBOLS = {"fn_80464814": "void fn_80464814(RpGeometry *geometry, RxGCInstanceHeader *header, RpInterpolator *interpolator) {"}
TOP = """
    u32 size;
    RpMorphTarget *start;
    RpMorphTarget *end;
    u32 extra;
    f32 scale;
    void *out;
    RxGCVertexDesc *desc;
    register u32 gqr;

    scale = interpolator->recipTime * interpolator->position;
    start = &geometry->morphTarget[interpolator->startMorphTarget];
    end = &geometry->morphTarget[interpolator->endMorphTarget];
    out = header->arrays[0].data;
    desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);
"""
POS = """    gqr = 0;
    if (desc != NULL) {
        gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
        size = lbl_805EDDE8[desc->type[0]];
    } else {
        size = 4;
    }
    asm { mtspr 918, gqr }
    fn_804649C0(out, start->verts, end->verts, &scale, geometry->numVertices, 4, size, 0);
    DCFlushRange(header->arrays[0].data, geometry->numVertices * (size * 3));
"""
NRM = """    if (geometry->flags & rpGEOMETRYNORMALS) {
        out = header->arrays[1].data;
        desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);
        gqr = 0;
        if (desc != NULL) {
            u8 scales[5] = { 0, 6, 0, 14, 0 };
            u8 sizes[5] = { 1, 1, 2, 2, 4 };
            u8 types[5] = { 4, 6, 5, 7, 0 };
            size = sizes[desc->type[1]];
            extra = (size * 6) & -(desc->size[1] != 0);
            gqr = types[desc->type[1]] | (scales[desc->type[1]] << 8);
        } else {
            size = 4;
            extra = 0;
        }
        asm { mtspr 918, gqr }
        fn_804649C0(out, start->normals, end->normals, &scale, geometry->numVertices, 4, size, extra);
        DCFlushRange(header->arrays[1].data, geometry->numVertices * (extra + size * 3));
    }
    GXInvalidateVtxCache();
"""
B = TOP + POS + NRM
BODIES = {"fn_80464814": {
    "base": B,
    "two_sizes": B.replace("    u32 size;\n", "    u32 size;\n    u32 nrmSize;\n").replace(
        "            size = sizes[desc->type[1]];\n            extra = (size * 6)", "            nrmSize = sizes[desc->type[1]];\n            extra = (nrmSize * 6)").replace(
        "        } else {\n            size = 4;\n            extra = 0;", "        } else {\n            nrmSize = 4;\n            extra = 0;").replace(
        "4, size, extra);", "4, nrmSize, extra);").replace("(extra + size * 3)", "(extra + nrmSize * 3)"),
    "ternary": B.replace("""    gqr = 0;
    if (desc != NULL) {
        gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
        size = lbl_805EDDE8[desc->type[0]];
    } else {
        size = 4;
    }
""", """    gqr = 0;
    size = 4;
    if (desc != NULL) {
        gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
        size = lbl_805EDDE8[desc->type[0]];
    }
"""),
    "and_swap": B.replace("extra = (size * 6) & -(desc->size[1] != 0);", "extra = -(desc->size[1] != 0) & (size * 6);"),
    "out_first": B.replace("""    scale = interpolator->recipTime * interpolator->position;
    start = &geometry->morphTarget[interpolator->startMorphTarget];
    end = &geometry->morphTarget[interpolator->endMorphTarget];
    out = header->arrays[0].data;
""", """    out = header->arrays[0].data;
    scale = interpolator->recipTime * interpolator->position;
    start = &geometry->morphTarget[interpolator->startMorphTarget];
    end = &geometry->morphTarget[interpolator->endMorphTarget];
"""),
    "scale_late": B.replace("""    scale = interpolator->recipTime * interpolator->position;
    start = &geometry->morphTarget[interpolator->startMorphTarget];
    end = &geometry->morphTarget[interpolator->endMorphTarget];
    out = header->arrays[0].data;
""", """    start = &geometry->morphTarget[interpolator->startMorphTarget];
    end = &geometry->morphTarget[interpolator->endMorphTarget];
    out = header->arrays[0].data;
    scale = interpolator->recipTime * interpolator->position;
"""),
    "decl_size_param_after": B.replace("""    u32 size;
    RpMorphTarget *start;
    RpMorphTarget *end;
""", """    RpMorphTarget *start;
    RpMorphTarget *end;
    u32 size;
"""),
}}

# Round 2: declaration orders and scopes on top of scale_late.
SL = BODIES["fn_80464814"]["scale_late"]
DECLTXT = """    u32 size;
    RpMorphTarget *start;
    RpMorphTarget *end;
    u32 extra;
    f32 scale;
    void *out;
    RxGCVertexDesc *desc;
    register u32 gqr;
"""
D = {
    "size": "    u32 size;\n", "start": "    RpMorphTarget *start;\n", "end": "    RpMorphTarget *end;\n",
    "extra": "    u32 extra;\n", "scale": "    f32 scale;\n", "out": "    void *out;\n",
    "desc": "    RxGCVertexDesc *desc;\n", "gqr": "    register u32 gqr;\n",
}
ORD = {
    "o1": ["scale", "out", "desc", "gqr", "size", "start", "end", "extra"],
    "o2": ["desc", "gqr", "size", "start", "end", "scale", "out", "extra"],
    "o3": ["gqr", "size", "start", "end", "extra", "scale", "out", "desc"],
    "o4": ["out", "desc", "size", "start", "end", "extra", "scale", "gqr"],
    "o5": ["size", "start", "end", "scale", "out", "desc", "gqr", "extra"],
    "o6": ["scale", "size", "start", "end", "out", "desc", "gqr", "extra"],
}
for on, ol in ORD.items():
    BODIES["fn_80464814"]["d_" + on] = SL.replace(DECLTXT, "".join(D[o] for o in ol))
# extra declared in the normals block
SLX = SL.replace("    u32 extra;\n", "").replace("    if (geometry->flags & rpGEOMETRYNORMALS) {\n",
                                                  "    if (geometry->flags & rpGEOMETRYNORMALS) {\n        u32 extra;\n")
BODIES["fn_80464814"]["x_inner"] = SLX
BODIES["fn_80464814"]["x_inner_o1"] = SLX.replace(DECLTXT.replace("    u32 extra;\n", ""),
    "    f32 scale;\n    void *out;\n    RxGCVertexDesc *desc;\n    register u32 gqr;\n    u32 size;\n    RpMorphTarget *start;\n    RpMorphTarget *end;\n")
