"""Wave 53 (R1): fn_8049C1E0 on sortSize (33 rows): the temporary size's second web (degree 29)
is pushed in the first pass at 28, before the block size; one or two more neighbours (coalesced
inline results live across the block-size sums) keep it for the second pass."""
SCORE = ["fn_8049C1E0"]
ANCH = "RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {\n"
INL = """static inline RwDlNodeDefinition *RwDlNodeDef(RwDlPipeline *p, RwInt32 i) {
    return p->nodes[i].nodeDef;
}

static inline RwUInt32 RwDlNumNodes(RwDlPipeline *p) {
    return p->numNodes;
}

static inline RwUInt32 RwDlPrivSize(RwDlNodeDefinition *def) {
    return def->pipelineNodePrivateDataSize;
}

static inline RwUInt32 RwDlPacketSize(RwUInt32 n) {
    return (n - 1) * 0x1C + 0x30;
}

"""
DEF = "                RwDlNodeDefinition *def = pipeline->nodes[i].nodeDef;\n"
PRIV = "                if (def->pipelineNodePrivateDataSize != 0) {\n                    blockSize += def->pipelineNodePrivateDataSize;\n"
PKT = "            blockSize += (numClusters - 1) * 0x1C + 0x30;\n"
B3 = "            blockSize += pipeline->numNodes * numClusters * 4;\n"
B4 = "            blockSize += pipeline->numNodes * (numClusters + 1) * 4;\n"
LP = "            for (i = 0; i < pipeline->numNodes; i++) {\n                RwDlNodeDefinition *def"
base = [(ANCH, INL + ANCH)]
REPL = {
 "def": base + [(DEF, "                RwDlNodeDefinition *def = RwDlNodeDef(pipeline, i);\n")],
 "priv": base + [(PRIV, "                if (RwDlPrivSize(def) != 0) {\n                    blockSize += RwDlPrivSize(def);\n")],
 "priv2": base + [(PRIV, "                if (def->pipelineNodePrivateDataSize != 0) {\n                    blockSize += RwDlPrivSize(def);\n")],
 "pkt": base + [(PKT, "            blockSize += RwDlPacketSize(numClusters);\n")],
 "b3": base + [(B3, "            blockSize += RwDlNumNodes(pipeline) * numClusters * 4;\n")],
 "b4": base + [(B4, "            blockSize += RwDlNumNodes(pipeline) * (numClusters + 1) * 4;\n")],
 "b34": base + [(B3, "            blockSize += RwDlNumNodes(pipeline) * numClusters * 4;\n"), (B4, "            blockSize += RwDlNumNodes(pipeline) * (numClusters + 1) * 4;\n")],
 "lp": base + [(LP, "            for (i = 0; i < RwDlNumNodes(pipeline); i++) {\n                RwDlNodeDefinition *def")],
 "def_pkt": base + [(DEF, "                RwDlNodeDefinition *def = RwDlNodeDef(pipeline, i);\n"), (PKT, "            blockSize += RwDlPacketSize(numClusters);\n")],
 "def_b3": base + [(DEF, "                RwDlNodeDefinition *def = RwDlNodeDef(pipeline, i);\n"), (B3, "            blockSize += RwDlNumNodes(pipeline) * numClusters * 4;\n")],
}
