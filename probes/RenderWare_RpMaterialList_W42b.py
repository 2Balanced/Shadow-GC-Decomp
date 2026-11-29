"""Wave 42, RenderWare/RpMaterialList: fn_8045B924, the parameters held in const locals."""
SCORE = ["fn_8045B924"]
SIG = """RpMaterialList *fn_8045B924(RwStream *stream, RpMaterialList *matList) {
    s32 count;"""
V = {
 "c1": """RpMaterialList *fn_8045B924(RwStream *streamArg, RpMaterialList *matListArg) {
    RpMaterialList *const matList = matListArg;
    RwStream *const stream = streamArg;
    s32 count;""",
 "c2": """RpMaterialList *fn_8045B924(RwStream *streamArg, RpMaterialList *matListArg) {
    RwStream *const stream = streamArg;
    RpMaterialList *const matList = matListArg;
    s32 count;""",
}
REPL = {k: [(SIG, v)] for k, v in V.items()}
REPL["base"] = []
