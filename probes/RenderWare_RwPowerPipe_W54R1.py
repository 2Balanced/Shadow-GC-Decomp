"""Wave 54 (R1): fn_8049C1E0 (19 rows): the temporary size's later web and the block size as
locals of one expansion (an inline's locals are numbered with the expansion, above the caller's)."""
SCORE = ["fn_8049C1E0"]
ANCH = "RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {\n"
OLD = """            tempSize = sortSize + tempSize;
            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
            blockSize = numClusters * 8;
            blockSize += numClusters * 12;
            blockSize += pipeline->numNodes * numClusters * 4;
            blockSize += pipeline->numNodes * (numClusters + 1) * 4;
            for (i = 0; i < pipeline->numNodes; i++) {
                RwDlNodeDefinition *def = pipeline->nodes[i].nodeDef;
                if (def->pipelineNodePrivateDataSize != 0) {
                    blockSize += def->pipelineNodePrivateDataSize;
                }
                blockSize += def->numClustersOfInterest * sizeof(RwUInt32);
            }
            blockSize += (numClusters - 1) * 0x1C + 0x30;
            size = lockSize;
            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;
"""
BODY_T = """    t = sortSize + t;
    t = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
        pipeline->numNodes * numClusters * 16 + t;
"""
BODY_B = """    b = numClusters * 8;
    b += numClusters * 12;
    b += pipeline->numNodes * numClusters * 4;
    b += pipeline->numNodes * (numClusters + 1) * 4;
    for (k = 0; k < pipeline->numNodes; k++) {
        RwDlNodeDefinition *def = pipeline->nodes[k].nodeDef;
        if (def->pipelineNodePrivateDataSize != 0) {
            b += def->pipelineNodePrivateDataSize;
        }
        b += def->numClustersOfInterest * sizeof(RwUInt32);
    }
    b += (numClusters - 1) * 0x1C + 0x30;
"""
def whole(decl, ret):
    return ("static inline RwUInt32 RwDlUnlockSize(RwDlPipeline *pipeline, RwUInt32 numClusters, RwUInt32 sortSize,\n"
            "                                      RwUInt32 t, RwUInt32 lockSize) {\n" + decl +
            BODY_T + BODY_B + ret + "}\n\n")
R1 = "    if (t + b > lockSize) return t + b;\n    return lockSize;\n"
R2 = "    {\n        RwUInt32 s = lockSize;\n        if (t + b > lockSize) s = t + b;\n        return s;\n    }\n"
CALL = "            size = RwDlUnlockSize(pipeline, numClusters, sortSize, tempSize, lockSize);\n"
D1 = "    RwUInt32 b;\n    RwInt32 k;\n"
D2 = "    RwInt32 k;\n    RwUInt32 b;\n"
D3 = "    RwUInt32 b;\n    RwInt32 k;\n    RwUInt32 u;\n"
TI = ("static inline RwUInt32 RwDlTempSize(RwDlPipeline *pipeline, RwUInt32 numClusters, RwUInt32 sortSize, RwUInt32 size) {\n"
      "    RwUInt32 t = sortSize + size;\n    t = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +\n"
      "        pipeline->numNodes * numClusters * 16 + t;\n    return t;\n}\n\n")
TI2 = ("static inline RwUInt32 RwDlTempSize(RwDlPipeline *pipeline, RwUInt32 numClusters, RwUInt32 sortSize, RwUInt32 t) {\n"
      "    t = sortSize + t;\n    t = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +\n"
      "        pipeline->numNodes * numClusters * 16 + t;\n    return t;\n}\n\n")
OLDT = """            tempSize = sortSize + tempSize;
            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
REPL = {
 "w1": [(ANCH, whole(D1, R1) + ANCH), (OLD, CALL)],
 "w2": [(ANCH, whole(D2, R1) + ANCH), (OLD, CALL)],
 "w3": [(ANCH, whole(D1, R2) + ANCH), (OLD, CALL)],
 "w4": [(ANCH, whole(D2, R2) + ANCH), (OLD, CALL)],
 "t1": [(ANCH, TI + ANCH), (OLDT, "            tempSize = RwDlTempSize(pipeline, numClusters, sortSize, tempSize);\n")],
 "t2": [(ANCH, TI2 + ANCH), (OLDT, "            tempSize = RwDlTempSize(pipeline, numClusters, sortSize, tempSize);\n")],
}
