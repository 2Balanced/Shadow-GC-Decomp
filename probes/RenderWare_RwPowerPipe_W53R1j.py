"""Wave 53 (R1): fn_8049C1E0 on sortSize: the first size loop in an inline (its counter an
expansion local; retail colours the unroll remainder before the counter)."""
SCORE = ["fn_8049C1E0"]
ANCH = "RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {\n"
L = "            for (i = 0; i < pipeline->numNodes; i++) {\n                tempSize += pipeline->nodes->numOutputs * sizeof(RwUInt32);\n            }\n"
T0 = "            tempSize = pipeline->numNodes * sizeof(RwDlPipelineNode);\n"
I1 = """static inline void RwDlAddOutputSizes(RwDlPipeline *pipeline, RwUInt32 *size) {
    RwInt32 k;
    for (k = 0; k < pipeline->numNodes; k++) {
        *size += pipeline->nodes->numOutputs * sizeof(RwUInt32);
    }
}

"""
I2 = """static inline RwUInt32 RwDlOutputSizes(RwDlPipeline *pipeline, RwUInt32 size) {
    RwInt32 k;
    for (k = 0; k < pipeline->numNodes; k++) {
        size += pipeline->nodes->numOutputs * sizeof(RwUInt32);
    }
    return size;
}

"""
I3 = """static inline void RwDlAddOutputSizesI(RwDlPipeline *pipeline, RwUInt32 *size, RwInt32 *pi) {
    for (*pi = 0; *pi < pipeline->numNodes; (*pi)++) {
        *size += pipeline->nodes->numOutputs * sizeof(RwUInt32);
    }
}

"""
I4 = """static inline RwUInt32 RwDlNodeSizes(RwDlPipeline *pipeline) {
    RwUInt32 size = pipeline->numNodes * sizeof(RwDlPipelineNode);
    RwInt32 k;
    for (k = 0; k < pipeline->numNodes; k++) {
        size += pipeline->nodes->numOutputs * sizeof(RwUInt32);
    }
    return size;
}

"""
I5 = I1.replace("RwInt32 k;", "RwUInt32 k;")
REPL = {
 "i1": [(ANCH, I1 + ANCH), (L, "            RwDlAddOutputSizes(pipeline, &tempSize);\n")],
 "i2": [(ANCH, I2 + ANCH), (L, "            tempSize = RwDlOutputSizes(pipeline, tempSize);\n")],
 "i3": [(ANCH, I3 + ANCH), (L, "            RwDlAddOutputSizesI(pipeline, &tempSize, &i);\n")],
 "i4": [(ANCH, I4 + ANCH), (L, ""), (T0, "            tempSize = RwDlNodeSizes(pipeline);\n")],
 "i5": [(ANCH, I5 + ANCH), (L, "            RwDlAddOutputSizes(pipeline, &tempSize);\n")],
}
