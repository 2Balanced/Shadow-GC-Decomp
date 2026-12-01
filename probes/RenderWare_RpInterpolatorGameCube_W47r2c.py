"""Wave 47 (r2): fn_80464814's gqr zero placement."""
OLDF = """static inline u32 PositionFormat(RxGCVertexDesc *desc, u32 *gqr) {
    *gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
    return lbl_805EDDE8[desc->type[0]];
}"""
NEWF = """static inline u32 PositionFormat(RxGCVertexDesc *desc, u32 *gqr) {
    u32 type = desc->type[0];
    *gqr = lbl_805EDDE0[type] | (desc->size[0] << 8);
    return lbl_805EDDE8[type];
}"""
A = """    gqr = 0;
    if (desc != NULL) {
        size = PositionFormat(desc, &gqr);
    } else {
        size = 4;
    }"""
REPL = {
 "else": [(OLDF, NEWF), (A, """    if (desc != NULL) {
        size = PositionFormat(desc, &gqr);
    } else {
        gqr = 0;
        size = 4;
    }""")],
 "else2": [(OLDF, NEWF), (A, """    if (desc != NULL) {
        size = PositionFormat(desc, &gqr);
    } else {
        size = 4;
        gqr = 0;
    }""")],
 "tern": [(OLDF, NEWF), (A, """    size = desc != NULL ? PositionFormat(desc, &gqr) : (gqr = 0, 4);""")],
 "late": [(OLDF, NEWF), ("    gqr = 0;\n    if (desc != NULL) {\n        size = Pos", "    if (desc != NULL) {\n        size = Pos"), ("    out = header->arrays[0].data;\n", "    out = header->arrays[0].data;\n    gqr = 0;\n")],
 "early": [(OLDF, NEWF), ("    gqr = 0;\n    if (desc != NULL) {\n        size = Pos", "    if (desc != NULL) {\n        size = Pos"), ("    scale = interpolator->recipTime", "    gqr = 0;\n    scale = interpolator->recipTime")],
}
SCORE = ["fn_80464814"]
CALLO = "        size = PositionFormat(desc, &gqr);"
REPL = {
 "rs1": [(OLDF, """static inline u32 PositionFormat(RxGCVertexDesc *desc, u32 *size) {
    *size = lbl_805EDDE8[desc->type[0]];
    return lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
}"""), (CALLO, "        gqr = PositionFormat(desc, &size);")],
 "rs2": [(OLDF, """static inline u32 PositionFormat(RxGCVertexDesc *desc, u32 *size) {
    u32 gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
    *size = lbl_805EDDE8[desc->type[0]];
    return gqr;
}"""), (CALLO, "        gqr = PositionFormat(desc, &size);")],
 "rs3": [(OLDF, """static inline void PositionFormat(RxGCVertexDesc *desc, u32 *gqr, u32 *size) {
    *gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
    *size = lbl_805EDDE8[desc->type[0]];
}"""), (CALLO, "        PositionFormat(desc, &gqr, &size);")],
 "rs4": [(OLDF, """static inline void PositionFormat(RxGCVertexDesc *desc, u32 *size, u32 *gqr) {
    *gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
    *size = lbl_805EDDE8[desc->type[0]];
}"""), (CALLO, "        PositionFormat(desc, &size, &gqr);")],
}
