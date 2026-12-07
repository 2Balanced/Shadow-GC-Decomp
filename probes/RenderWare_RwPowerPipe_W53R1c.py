"""Wave 53 (R1): fn_8049C1E0: the temporary size's later sums as one-expression inline results."""
SCORE = ["fn_8049C1E0"]
ANCH = "RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {\n"
S2 = """            tempSize = max * sizeof(RwDlTopSortData) + tempSize;
            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
S2b = """            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
CMP = "            size = lockSize;\n            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;\n"
INNER = """static inline RwUInt32 RwDlSortSize(RwUInt32 max, RwUInt32 t) {
    return max * sizeof(RwDlTopSortData) + t;
}

"""
OUTER = """static inline RwUInt32 RwDlChaseSize(RwDlPipeline *pipeline, RwUInt32 numClusters, RwUInt32 t) {
    return pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
           pipeline->numNodes * numClusters * 16 + t;
}

"""
BOTH = """static inline RwUInt32 RwDlTempSize(RwDlPipeline *pipeline, RwUInt32 numClusters, RwUInt32 max, RwUInt32 t) {
    return pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
           pipeline->numNodes * numClusters * 16 + RwDlSortSize(max, t);
}

"""
REPL = {
 "o1": [(ANCH, OUTER + ANCH), (S2b, "            tempSize = RwDlChaseSize(pipeline, numClusters, tempSize);\n")],
 "o2": [(ANCH, INNER + OUTER + ANCH), (S2, "            tempSize = RwDlChaseSize(pipeline, numClusters, RwDlSortSize(max, tempSize));\n")],
 "o3": [(ANCH, INNER + BOTH + ANCH), (S2, "            tempSize = RwDlTempSize(pipeline, numClusters, max, tempSize);\n")],
 "o4": [(ANCH, INNER + ANCH), (S2, "            tempSize = RwDlSortSize(max, tempSize);\n" + S2b)],
 "o5": [(ANCH, OUTER + ANCH), (S2b, ""), (CMP, "            size = lockSize;\n            if (RwDlChaseSize(pipeline, numClusters, tempSize) + blockSize > lockSize) size = RwDlChaseSize(pipeline, numClusters, tempSize) + blockSize;\n")],
 "o6": [(ANCH, INNER + OUTER + ANCH), (S2, ""), (CMP, "            tempSize = RwDlChaseSize(pipeline, numClusters, RwDlSortSize(max, tempSize));\n" + CMP)],
}
