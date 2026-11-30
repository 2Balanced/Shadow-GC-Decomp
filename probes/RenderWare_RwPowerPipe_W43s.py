"""Wave 43 (w5): fn_8049C1E0 / fn_8049CCB8: the node block grow's locals."""
SCORE = ["fn_8049C1E0", "fn_8049CCB8"]
OLD = """static inline RwBool RwDlPipelineGrow(RwDlPipeline *pipeline, RwUInt32 size) {
    void *old = pipeline->superBlock;
    void *block = lbl_805F15B4->realloc(old, size, 0x1040409);
"""
V = {
    "g1": """static inline RwBool RwDlPipelineGrow(RwDlPipeline *pipeline, RwUInt32 size) {
    void *block;
    void *old = pipeline->superBlock;
    block = lbl_805F15B4->realloc(old, size, 0x1040409);
""",
    "g2": """static inline RwBool RwDlPipelineGrow(RwDlPipeline *pipeline, RwUInt32 size) {
    void *block = lbl_805F15B4->realloc(pipeline->superBlock, size, 0x1040409);
    void *old = pipeline->superBlock;
""",
    "g3": """static inline RwBool RwDlPipelineGrow(RwDlPipeline *pipeline, RwUInt32 size) {
    RwUInt32 newSize = size;
    void *old = pipeline->superBlock;
    void *block = lbl_805F15B4->realloc(old, newSize, 0x1040409);
""",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
C2_OLD = "            if (!RwDlPipelineGrow(pipeline, lbl_805EDF58[1] - (u8 *)pipeline->superBlock)) goto fail;\n"
REPL["c1"] = [(C2_OLD, "            size = lbl_805EDF58[1] - (u8 *)pipeline->superBlock;\n            if (!RwDlPipelineGrow(pipeline, size)) goto fail;\n")]
REPL["c2"] = [(C2_OLD, "            if (!RwDlPipelineGrow(pipeline, (RwUInt32)(lbl_805EDF58[1] - (u8 *)pipeline->superBlock))) goto fail;\n")]
REPL["c3"] = [(C2_OLD, "            if (!RwDlPipelineGrow(pipeline, (RwUInt32)lbl_805EDF58[1] - (RwUInt32)pipeline->superBlock)) goto fail;\n")]
