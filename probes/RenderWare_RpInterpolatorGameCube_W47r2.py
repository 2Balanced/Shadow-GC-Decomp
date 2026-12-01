"""Wave 47 (r2): fn_80464814, the morph targets' base as a declared local (alloctrace: retail
colours gqr and desc before the base)."""
SYMBOLS = {"fn_80464814": "void fn_80464814(RpGeometry *geometry, RxGCInstanceHeader *header, RpInterpolator *interpolator) {"}
HEAD = """
    u32 size;
    RpMorphTarget *start;
    RpMorphTarget *end;
    u32 extra;
    f32 scale;
    void *out;
    RxGCVertexDesc *desc;
    register u32 gqr;
    RpMorphTarget *targets;
"""
POS = """
    scale = interpolator->recipTime * interpolator->position;
    desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);
    gqr = 0;
    if (desc != NULL) {
        gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
        size = lbl_805EDDE8[desc->type[0]];
    } else {
        size = 4;
    }
    SetGQR6(gqr);
    fn_804649C0(out, start->verts, end->verts, &scale, geometry->numVertices, 4, size, 0);
    DCFlushRange(header->arrays[0].data, geometry->numVertices * (size * 3));
"""
NRM = """
    if (geometry->flags & rpGEOMETRYNORMALS) {
        out = header->arrays[1].data;
        desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);
        gqr = 0;
        if (desc != NULL) {
            u32 scaleBits = NormalScale(desc->type[1]);
            size = NormalSize(desc->type[1]);
            gqr = NormalType(desc->type[1]) | (scaleBits << 8);
            extra = (size * 6) & -(desc->size[1] != 0);
        } else {
            size = 4;
            extra = 0;
        }
        SetGQR6(gqr);
        fn_804649C0(out, start->normals, end->normals, &scale, geometry->numVertices, 4, size, extra);
        DCFlushRange(header->arrays[1].data, geometry->numVertices * (extra + size * 3));
    }
    GXInvalidateVtxCache();
"""
A = """
    targets = geometry->morphTarget;
    start = &targets[interpolator->startMorphTarget];
    end = &targets[interpolator->endMorphTarget];
    out = header->arrays[0].data;
"""
B = """
    out = header->arrays[0].data;
    targets = geometry->morphTarget;
    start = &targets[interpolator->startMorphTarget];
    end = &targets[interpolator->endMorphTarget];
"""
C = """
    start = interpolator->startMorphTarget + (targets = geometry->morphTarget);
    end = &targets[interpolator->endMorphTarget];
    out = header->arrays[0].data;
"""
BODIES = {"fn_80464814": {}}
import itertools
for hn, h in (("t9", HEAD), ("t0", HEAD.replace("    RpMorphTarget *targets;\n", "").replace("    u32 size;\n", "    u32 size;\n    RpMorphTarget *targets;\n"))):
    for an, a in (("A", A), ("B", B), ("C", C)):
        BODIES["fn_80464814"][hn + an] = h + a + POS + NRM
BODIES = {"fn_80464814": {}}
POS2 = POS.replace("""        gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
        size = lbl_805EDDE8[desc->type[0]];""", """        type = desc->type[0];
        gqr = lbl_805EDDE0[type] | (desc->size[0] << 8);
        size = lbl_805EDDE8[type];""")
for tn, ty in (("u32", "u32"), ("u8", "u8"), ("s32", "s32"), ("int", "int")):
    for pn, pos in (("end", "    RpMorphTarget *targets;\n"), ("g", "    register u32 gqr;\n"), ("top", "    u32 size;\n")):
        h = HEAD.replace(pos, pos + "    %s type;\n" % ty) if pn != "top" else HEAD.replace(pos, "    %s type;\n" % ty + pos)
        BODIES["fn_80464814"][tn + pn] = h + B + POS2 + NRM
BODIES = {"fn_80464814": {}}
OLD = """        gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
        size = lbl_805EDDE8[desc->type[0]];"""
NEWS = {
 "a": """        gqr = lbl_805EDDE0[desc->type[0]];
        gqr |= desc->size[0] << 8;
        size = lbl_805EDDE8[desc->type[0]];""",
 "b": """        gqr = lbl_805EDDE0[desc->type[0]];
        size = lbl_805EDDE8[desc->type[0]];
        gqr |= desc->size[0] << 8;""",
 "c": """        size = lbl_805EDDE8[desc->type[0]];
        gqr = lbl_805EDDE0[desc->type[0]];
        gqr |= desc->size[0] << 8;""",
}
for nn, new in NEWS.items():
    BODIES["fn_80464814"]["n" + nn] = HEAD + B + POS.replace(OLD, new) + NRM
    BODIES["fn_80464814"]["o" + nn] = HEAD + A + POS.replace(OLD, new) + NRM
    BODIES["fn_80464814"]["p" + nn] = HEAD.replace("    RpMorphTarget *targets;\n", "") + """
    start = &geometry->morphTarget[interpolator->startMorphTarget];
    end = &geometry->morphTarget[interpolator->endMorphTarget];
    out = header->arrays[0].data;
""" + POS.replace(OLD, new) + NRM
BODIES = {"fn_80464814": {}}
XTRA = {}
NOLD = """            u32 scaleBits = NormalScale(desc->type[1]);
            size = NormalSize(desc->type[1]);
            gqr = NormalType(desc->type[1]) | (scaleBits << 8);"""
FMT = {
 "f1": """static inline u32 NormalFormat(u32 i, u32 *size) {
    u8 types[5] = { 4, 6, 5, 7, 0 };
    u8 sizes[5] = { 1, 1, 2, 2, 4 };
    u8 scales[5] = { 0, 6, 0, 14, 0 };
    u32 gqr = types[i] | (scales[i] << 8);
    *size = sizes[i];
    return gqr;
}
""",
 "f2": """static inline u32 NormalFormat(u32 i, u32 *size) {
    u8 types[5] = { 4, 6, 5, 7, 0 };
    u8 sizes[5] = { 1, 1, 2, 2, 4 };
    u8 scales[5] = { 0, 6, 0, 14, 0 };
    u32 scale = scales[i];
    u32 gqr = types[i] | (scale << 8);
    *size = sizes[i];
    return gqr;
}
""",
 "f3": """static inline u32 NormalFormat(u32 i, u32 *size) {
    u8 types[5] = { 4, 6, 5, 7, 0 };
    u8 sizes[5] = { 1, 1, 2, 2, 4 };
    u8 scales[5] = { 0, 6, 0, 14, 0 };
    *size = sizes[i];
    return types[i] | (scales[i] << 8);
}
""",
 "f4": """static inline u32 NormalFormat(u32 i, u32 *size) {
    u8 types[5] = { 4, 6, 5, 7, 0 };
    u8 sizes[5] = { 1, 1, 2, 2, 4 };
    u8 scales[5] = { 0, 6, 0, 14, 0 };
    u32 scale = scales[i];
    *size = sizes[i];
    return types[i] | (scale << 8);
}
""",
}
for fn, f in FMT.items():
    XTRA["fn_80464814"] = ""
    for en, e in (("x", "            extra = (size * 6) & -(desc->size[1] != 0);"), ("y", "            extra = -(desc->size[1] != 0) & (size * 6);")):
        BODIES["fn_80464814"][fn + en] = HEAD + B + POS + NRM.replace(NOLD, "            gqr = NormalFormat(desc->type[1], &size);").replace("            extra = (size * 6) & -(desc->size[1] != 0);", e)
BODIES = {"fn_80464814": {}}
XTRA = {"fn_80464814": "".join(f.replace("NormalFormat", "NormalFormat" + fn) for fn, f in FMT.items())}
for fn, f in FMT.items():
    for en, e in (("x", "            extra = (size * 6) & -(desc->size[1] != 0);"), ("y", "            extra = -(desc->size[1] != 0) & (size * 6);")):
        BODIES["fn_80464814"][fn + en] = HEAD + B + POS + NRM.replace(NOLD, "            gqr = NormalFormat%s(desc->type[1], &size);" % fn).replace("            extra = (size * 6) & -(desc->size[1] != 0);", e)
FMT2 = {
 "g1": """static inline u32 NormalFormat(u32 i, u32 *gqr) {
    u8 types[5] = { 4, 6, 5, 7, 0 };
    u8 sizes[5] = { 1, 1, 2, 2, 4 };
    u8 scales[5] = { 0, 6, 0, 14, 0 };
    u32 scale = scales[i];
    *gqr = types[i] | (scale << 8);
    return sizes[i];
}
""",
 "g2": """static inline u32 NormalFormat(u32 i, u32 *gqr) {
    u8 types[5] = { 4, 6, 5, 7, 0 };
    u8 sizes[5] = { 1, 1, 2, 2, 4 };
    u8 scales[5] = { 0, 6, 0, 14, 0 };
    *gqr = types[i] | (scales[i] << 8);
    return sizes[i];
}
""",
 "g3": """static inline void NormalFormat(u32 i, u32 *gqr, u32 *size) {
    u8 types[5] = { 4, 6, 5, 7, 0 };
    u8 sizes[5] = { 1, 1, 2, 2, 4 };
    u8 scales[5] = { 0, 6, 0, 14, 0 };
    u32 scale = scales[i];
    *gqr = types[i] | (scale << 8);
    *size = sizes[i];
}
""",
}
BODIES = {"fn_80464814": {}}
XTRA = {"fn_80464814": "".join(f.replace("NormalFormat", "NormalFormat" + fn) for fn, f in list(FMT.items()) + list(FMT2.items()))}
H2 = HEAD.replace("register u32 gqr", "u32 gqr")
for fn in FMT:
    BODIES["fn_80464814"][fn + "r"] = H2 + B + POS + NRM.replace(NOLD, "            gqr = NormalFormat%s(desc->type[1], &size);" % fn)
BODIES["fn_80464814"]["g1"] = H2 + B + POS + NRM.replace(NOLD, "            size = NormalFormatg1(desc->type[1], &gqr);")
BODIES["fn_80464814"]["g2"] = H2 + B + POS + NRM.replace(NOLD, "            size = NormalFormatg2(desc->type[1], &gqr);")
BODIES["fn_80464814"]["g3"] = H2 + B + POS + NRM.replace(NOLD, "            NormalFormatg3(desc->type[1], &gqr, &size);")
PF = {
 "p1": """static inline u32 PositionFormat(RxGCVertexDesc *desc, u32 *gqr) {
    *gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
    return lbl_805EDDE8[desc->type[0]];
}
""",
 "p2": """static inline u32 PositionFormat(u32 i, u32 scale, u32 *gqr) {
    *gqr = lbl_805EDDE0[i] | (scale << 8);
    return lbl_805EDDE8[i];
}
""",
 "p3": """static inline u32 PositionFormat(u32 i, u32 *gqr) {
    *gqr = lbl_805EDDE0[i];
    return lbl_805EDDE8[i];
}
""",
}
XTRA = {"fn_80464814": XTRA["fn_80464814"] + "".join(f.replace("PositionFormat", "PositionFormat" + fn) for fn, f in PF.items())}
BODIES = {"fn_80464814": {}}
CALLS = {
 "p1": "        size = PositionFormatp1(desc, &gqr);",
 "p2": "        size = PositionFormatp2(desc->type[0], desc->size[0], &gqr);",
 "p3": "        size = PositionFormatp3(desc->type[0], &gqr);\n        gqr |= desc->size[0] << 8;",
}
N1 = NRM.replace(NOLD, "            size = NormalFormatg1(desc->type[1], &gqr);")
for cn, c in CALLS.items():
    for en, e in (("x", "            extra = (size * 6) & -(desc->size[1] != 0);"), ("y", "            extra = -(desc->size[1] != 0) & (size * 6);")):
        BODIES["fn_80464814"][cn + en] = H2 + B + POS.replace(OLD, c) + N1.replace("            extra = (size * 6) & -(desc->size[1] != 0);", e)
BODIES["fn_80464814"]["g1y"] = H2 + B + POS + N1.replace("            extra = (size * 6) & -(desc->size[1] != 0);", "            extra = -(desc->size[1] != 0) & (size * 6);")
BODIES = {"fn_80464814": {}}
EX = "            extra = (size * 6) & -(desc->size[1] != 0);"
for n, e in (("s1", "            extra = desc->size[1] ? size * 6 : 0;"), ("s2", "            extra = (desc->size[1] != 0) ? size * 6 : 0;"), ("s3", "            extra = desc->size[1] ? size * 3 * 2 : 0;"), ("s4", "            extra = (size * 6) & -(s32)(desc->size[1] != 0);"), ("s5", "            extra = (size * 6) & (u32)-(desc->size[1] != 0);"), ("s6", "            extra = desc->size[1] != 0 ? (size * 6) : 0;")):
    BODIES["fn_80464814"][n] = H2 + B + POS.replace(OLD, CALLS["p1"]) + N1.replace(EX, e)
BODIES = {"fn_80464814": {}}
N2 = N1.replace(EX, "            extra = desc->size[1] ? size * 6 : 0;")
for tn in ("u32", "u8", "int", "RwUInt8"):
    for hn, hp in (("e", "    RpMorphTarget *targets;\n"),):
        h = H2.replace(hp, hp + "    %s type;\n" % tn)
        BODIES["fn_80464814"][tn + "a"] = h + B + POS.replace(OLD, "        type = desc->type[0];\n        size = PositionFormatp2(type, desc->size[0], &gqr);") + N2
        BODIES["fn_80464814"][tn + "b"] = h + B + POS.replace(OLD, "        type = desc->type[0];\n        gqr = lbl_805EDDE0[type] | (desc->size[0] << 8);\n        size = lbl_805EDDE8[type];") + N2
        BODIES["fn_80464814"][tn + "c"] = h + B + POS.replace(OLD, "        size = PositionFormatp2(type = desc->type[0], desc->size[0], &gqr);") + N2
BODIES = {"fn_80464814": {}}
DECL = {"o": "    void *out;\n", "d": "    RxGCVertexDesc *desc;\n", "g": "    u32 gqr;\n", "t": "    RpMorphTarget *targets;\n", "y": "    u32 type;\n", "s": "    u32 size;\n"}
BASEH = """
    RpMorphTarget *start;
    RpMorphTarget *end;
    u32 extra;
    f32 scale;
"""
for perm in itertools.permutations("odgtys"):
    h = BASEH + "".join(DECL[c] for c in perm)
    BODIES["fn_80464814"]["P" + "".join(perm)] = h + B + POS.replace(OLD, "        size = PositionFormatp2(type = desc->type[0], desc->size[0], &gqr);") + N2
BODIES = {"fn_80464814": {}}
for perm in itertools.permutations("odgty"):
    h = "\n    u32 size;" + BASEH + "".join(DECL[c] for c in perm)
    BODIES["fn_80464814"]["Q" + "".join(perm)] = h + B + POS.replace(OLD, "        size = PositionFormatp2(type = desc->type[0], desc->size[0], &gqr);") + N2
BODIES = {"fn_80464814": {}}
H3 = H2.replace("    RpMorphTarget *targets;\n", "    RpMorphTarget *targets;\n    u32 type;\n")
VV = {
 "v1": "        type = desc->type[0];\n        gqr = lbl_805EDDE0[type];\n        gqr |= (desc->size[0] << 8) & 0xFF00;\n        size = lbl_805EDDE8[type];",
 "v2": "        type = desc->type[0];\n        gqr = lbl_805EDDE0[type];\n        size = lbl_805EDDE8[type];\n        gqr = gqr | (desc->size[0] << 8);",
 "v3": "        type = desc->type[0];\n        gqr = (desc->size[0] << 8) | lbl_805EDDE0[type];\n        size = lbl_805EDDE8[type];",
 "v4": "        type = desc->type[0];\n        gqr = lbl_805EDDE0[type] + (desc->size[0] << 8);\n        size = lbl_805EDDE8[type];",
 "v5": "        type = desc->type[0];\n        gqr = lbl_805EDDE0[type] | ((u32)desc->size[0] << 8);\n        size = lbl_805EDDE8[type];",
 "v6": "        gqr |= lbl_805EDDE0[type = desc->type[0]] | (desc->size[0] << 8);\n        size = lbl_805EDDE8[type];",
 "v7": "        type = desc->type[0];\n        size = lbl_805EDDE8[type];\n        gqr = lbl_805EDDE0[type] | (desc->size[0] << 8);",
}
for n, v in VV.items():
    BODIES["fn_80464814"][n] = H3 + B + POS.replace(OLD, v) + N2
