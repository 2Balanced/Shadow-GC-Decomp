"""Wave 54 (R1): fn_8049C1E0: colsim on the getter form (W54R1f g1, 39 rows, 13 wrong nodes) asks
for the block size numbered after the cluster products (v42 -> 184.5, 3 wrong): the block size
computed whole in an inline whose local it is."""
SCORE = ["fn_8049C1E0"]
ANCH = "RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {\n"
OLD = """            blockSize = numClusters * 8;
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
"""
G1 = ("static inline RwDlNodeDefinition *RwDlNodeDef(RwDlPipeline *pipeline, RwInt32 i) {\n"
      "    return pipeline->nodes[i].nodeDef;\n}\n\n")
def blk(getter, decl_k_first, final_in):
    d = "    RwInt32 k;\n    RwUInt32 b;\n" if decl_k_first else "    RwUInt32 b;\n    RwInt32 k;\n"
    defl = "        RwDlNodeDefinition *def = RwDlNodeDef(pipeline, k);\n" if getter else "        RwDlNodeDefinition *def = pipeline->nodes[k].nodeDef;\n"
    s = ("static inline RwUInt32 RwDlBlockSize(RwDlPipeline *pipeline, RwUInt32 numClusters) {\n" + d +
         "    b = numClusters * 8;\n    b += numClusters * 12;\n    b += pipeline->numNodes * numClusters * 4;\n"
         "    b += pipeline->numNodes * (numClusters + 1) * 4;\n"
         "    for (k = 0; k < pipeline->numNodes; k++) {\n" + defl +
         "        if (def->pipelineNodePrivateDataSize != 0) {\n            b += def->pipelineNodePrivateDataSize;\n        }\n"
         "        b += def->numClustersOfInterest * sizeof(RwUInt32);\n    }\n")
    if final_in:
        s += "    b += (numClusters - 1) * 0x1C + 0x30;\n"
    s += "    return b;\n}\n\n"
    return s
REPL = {}
for g in (0, 1):
    for kf in (0, 1):
        for fi in (0, 1):
            nm = "b%d%d%d" % (g, kf, fi)
            call = "            blockSize = RwDlBlockSize(pipeline, numClusters);\n"
            if not fi:
                call += "            blockSize += (numClusters - 1) * 0x1C + 0x30;\n"
            REPL[nm] = [(ANCH, (G1 if g else "") + blk(g, kf, fi) + ANCH), (OLD, call)]
