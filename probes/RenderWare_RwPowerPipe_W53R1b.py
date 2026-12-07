"""Wave 53 (R1): fn_8049C1E0: the temporary size's later sums as locals of an inline expansion
(an expansion's locals are numbered above the caller's and the back end's temporaries, colsim
wants the second web after v184)."""
SCORE = ["fn_8049C1E0"]
ANCH = "RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {\n"
S2 = """            tempSize = max * sizeof(RwDlTopSortData) + tempSize;
            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
CMP = "            size = lockSize;\n            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;\n"
INL1 = """static inline RwUInt32 RwDlTempSize(RwDlPipeline *pipeline, RwUInt32 numClusters, RwUInt32 max, RwUInt32 nodeSize) {
    RwUInt32 t = max * sizeof(RwDlTopSortData) + nodeSize;
    t = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
        pipeline->numNodes * numClusters * 16 + t;
    return t;
}

"""
INL2 = """static inline void RwDlTempSizeP(RwDlPipeline *pipeline, RwUInt32 numClusters, RwUInt32 max, RwUInt32 *size) {
    RwUInt32 t = max * sizeof(RwDlTopSortData) + *size;
    t = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
        pipeline->numNodes * numClusters * 16 + t;
    *size = t;
}

"""
INL3 = """static inline RwUInt32 RwDlTempSize(RwDlPipeline *pipeline, RwUInt32 numClusters, RwUInt32 max, RwUInt32 t) {
    t = max * sizeof(RwDlTopSortData) + t;
    t = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
        pipeline->numNodes * numClusters * 16 + t;
    return t;
}

"""
INL4 = """static inline RwUInt32 RwDlTempSize(RwDlPipeline *pipeline, RwUInt32 numClusters, RwUInt32 max, RwUInt32 nodeSize) {
    RwUInt32 t;
    t = max * sizeof(RwDlTopSortData) + nodeSize;
    t = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
        pipeline->numNodes * numClusters * 16 + t;
    return t;
}

"""
CALL = "            tempSize = RwDlTempSize(pipeline, numClusters, max, tempSize);\n"
REPL = {
 "i1": [(ANCH, INL1 + ANCH), (S2, CALL)],
 "i2": [(ANCH, INL2 + ANCH), (S2, "            RwDlTempSizeP(pipeline, numClusters, max, &tempSize);\n")],
 "i3": [(ANCH, INL3 + ANCH), (S2, CALL)],
 "i4": [(ANCH, INL4 + ANCH), (S2, CALL)],
 "i1c": [(ANCH, INL1 + ANCH), (S2, ""), (CMP, "            tempSize = RwDlTempSize(pipeline, numClusters, max, tempSize);\n" + CMP)],
}
