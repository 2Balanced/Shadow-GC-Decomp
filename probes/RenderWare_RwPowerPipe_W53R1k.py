"""Wave 53 (R1): fn_8049C1E0 on RwDlOutputSizes (26 rows): the temporary size's second web
(colsim: numbered after the cluster products) through inline results and chained assignments."""
SCORE = ["fn_8049C1E0"]
ANCH = "static inline RwUInt32 RwDlOutputSizes("
S1 = "            tempSize = RwDlOutputSizes(pipeline, tempSize);\n"
M1 = "            tempSize = sortSize + tempSize;\n"
S2 = """            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
CH = """static inline RwUInt32 RwDlChaseSize(RwDlPipeline *pipeline, RwUInt32 numClusters, RwUInt32 t) {
    return pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
           pipeline->numNodes * numClusters * 16 + t;
}

"""
CH2 = """static inline RwUInt32 RwDlChaseSize(RwDlPipeline *pipeline, RwUInt32 numClusters, RwUInt32 t) {
    t = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
        pipeline->numNodes * numClusters * 16 + t;
    return t;
}

"""
CMP = "            size = lockSize;\n            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;\n"
REPL = {
 "a": [(S1 + M1 if False else M1, ""), (S1, "            tempSize = sortSize + RwDlOutputSizes(pipeline, tempSize);\n")],
 "b": [(ANCH, CH + ANCH), (M1 + "", ""), (S2, "            tempSize = RwDlChaseSize(pipeline, numClusters, sortSize + tempSize);\n")],
 "c": [(ANCH, CH + ANCH), (S2, "            tempSize = RwDlChaseSize(pipeline, numClusters, tempSize);\n")],
 "d": [(ANCH, CH2 + ANCH), (S2, "            tempSize = RwDlChaseSize(pipeline, numClusters, tempSize);\n")],
 "e": [(ANCH, CH2 + ANCH), (M1, ""), (S2, "            tempSize = RwDlChaseSize(pipeline, numClusters, sortSize + tempSize);\n")],
 "f": [(ANCH, CH + ANCH), (M1, ""), (S2, ""), (S1, "            tempSize = RwDlChaseSize(pipeline, numClusters, sortSize + RwDlOutputSizes(pipeline, tempSize));\n")],
 "g": [(ANCH, CH + ANCH), (S2, ""), (CMP, "            size = lockSize;\n            if (RwDlChaseSize(pipeline, numClusters, tempSize) + blockSize > lockSize) size = RwDlChaseSize(pipeline, numClusters, tempSize) + blockSize;\n")],
}
