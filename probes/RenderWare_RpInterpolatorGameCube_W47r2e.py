"""Wave 47 (r2): fn_80464814 - gqr as a second web (coalesces the lookup) plus a declared type index
coloured last (alloctrace)."""
SCORE = ["fn_80464814"]
S1 = "    start = &targets[interpolator->startMorphTarget];\n"
R1 = "    gqr = interpolator->startMorphTarget;\n    start = &targets[gqr];\n"
CALL = "        size = PositionFormat(desc, &gqr);\n"
PF = """static inline u32 PositionFormat(RxGCVertexDesc *desc, u32 *gqr) {
    *gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
    return lbl_805EDDE8[desc->type[0]];
}"""
PF2 = """static inline u32 PositionFormat(u32 type, u32 scale, u32 *gqr) {
    *gqr = lbl_805EDDE0[type] | (scale << 8);
    return lbl_805EDDE8[type];
}"""
DT = "    RpMorphTarget *targets;\n"
REPL = {}
for tn in ("u32", "u8", "int"):
    REPL["a" + tn] = [(S1, R1), (DT, DT + "    %s type;\n" % tn), (PF, PF2), (CALL, "        type = desc->type[0];\n        size = PositionFormat(type, desc->size[0], &gqr);\n")]
    REPL["b" + tn] = [(S1, R1), (DT, DT + "    %s type;\n" % tn), (PF, PF2), (CALL, "        size = PositionFormat(type = desc->type[0], desc->size[0], &gqr);\n")]
    REPL["c" + tn] = [(S1, R1), (DT, DT + "    %s type;\n" % tn), (CALL, "        type = desc->type[0];\n        gqr = lbl_805EDDE0[type] | (desc->size[0] << 8);\n        size = lbl_805EDDE8[type];\n")]
    REPL["d" + tn] = [(S1, R1), (DT, "    %s type;\n" % tn + DT), (CALL, "        type = desc->type[0];\n        gqr = lbl_805EDDE0[type] | (desc->size[0] << 8);\n        size = lbl_805EDDE8[type];\n")]
