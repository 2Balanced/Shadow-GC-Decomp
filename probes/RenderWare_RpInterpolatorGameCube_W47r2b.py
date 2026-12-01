"""Wave 47 (r2): fn_80464814's position format inline (the type index's register)."""
OLD = """static inline u32 PositionFormat(RxGCVertexDesc *desc, u32 *gqr) {
    *gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
    return lbl_805EDDE8[desc->type[0]];
}"""
NEW = {
 "a": """static inline u32 PositionFormat(RxGCVertexDesc *desc, u32 *gqr) {
    u32 scale = desc->size[0];
    *gqr = lbl_805EDDE0[desc->type[0]] | (scale << 8);
    return lbl_805EDDE8[desc->type[0]];
}""",
 "b": """static inline u32 PositionFormat(RxGCVertexDesc *desc, u32 *gqr) {
    u32 type = desc->type[0];
    u32 scale = desc->size[0];
    *gqr = lbl_805EDDE0[type] | (scale << 8);
    return lbl_805EDDE8[type];
}""",
 "c": """static inline u32 PositionFormat(RxGCVertexDesc *desc, u32 *gqr) {
    u32 scale = desc->size[0];
    u32 type = desc->type[0];
    *gqr = lbl_805EDDE0[type] | (scale << 8);
    return lbl_805EDDE8[type];
}""",
 "d": """static inline u32 PositionFormat(u32 type, u32 scale, u32 *gqr) {
    *gqr = lbl_805EDDE0[type] | (scale << 8);
    return lbl_805EDDE8[type];
}""",
 "e": """static inline u32 PositionFormat(u32 scale, u32 type, u32 *gqr) {
    *gqr = lbl_805EDDE0[type] | (scale << 8);
    return lbl_805EDDE8[type];
}""",
 "f": """static inline u32 PositionFormat(RxGCVertexDesc *desc, u32 *gqr) {
    u32 type = desc->type[0];
    *gqr = lbl_805EDDE0[type] | (desc->size[0] << 8);
    return lbl_805EDDE8[type];
}""",
 "g": """static inline u32 PositionFormat(u32 type, u32 *gqr, u32 scale) {
    *gqr = lbl_805EDDE0[type] | (scale << 8);
    return lbl_805EDDE8[type];
}""",
}
CALL = "        size = PositionFormat(desc, &gqr);"
CALLS = {"d": "        size = PositionFormat(desc->type[0], desc->size[0], &gqr);",
         "e": "        size = PositionFormat(desc->size[0], desc->type[0], &gqr);",
         "g": "        size = PositionFormat(desc->type[0], &gqr, desc->size[0]);"}
REPL = {}
for n, new in NEW.items():
    REPL[n] = [(OLD, new)] + ([(CALL, CALLS[n])] if n in CALLS else [])
    REPL[n + "P"] = REPL[n] + [("#pragma opt_propagation off\n", ""), ("#pragma opt_propagation reset\n", "")]
REPL["P"] = [("#pragma opt_propagation off\n", ""), ("#pragma opt_propagation reset\n", "")]
SCORE = ["fn_80464814"]
