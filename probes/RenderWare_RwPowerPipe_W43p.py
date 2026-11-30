"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock): the node and output size in a variable of its own."""
SCORE = ["fn_8049C1E0"]
NL = "\n"
DECL_OLD = """            RwDlTopSortData *sortDst;
            RwUInt32 size;
            RwDlTopSortData *sortSrc;
            RwUInt32 *packed;
            RwUInt32 numOutputs = 0;
            RwBool failed = 0;
            RwUInt32 numInited = 0;
            RwUInt32 numClusters;
            RwUInt32 max;
            RwUInt32 lockSize;
            RwUInt32 tempSize;
            RwUInt32 blockSize;
            RwUInt32 *outputs;
            RwInt32 i;
"""
LINES = DECL_OLD.splitlines(True)
OLD = """            tempSize = pipeline->numNodes * sizeof(RwDlPipelineNode);
            lockSize = max * sizeof(RwDlPipelineNode) + max * 32 * sizeof(RwUInt32) +
                       max * sizeof(RwDlTopSortData);
            for (i = 0; i < pipeline->numNodes; i++) {
                tempSize += pipeline->nodes->numOutputs * sizeof(RwUInt32);
            }
"""
NEW = """            nodesSize = pipeline->numNodes * sizeof(RwDlPipelineNode);
            lockSize = max * sizeof(RwDlPipelineNode) + max * 32 * sizeof(RwUInt32) +
                       max * sizeof(RwDlTopSortData);
            for (i = 0; i < pipeline->numNodes; i++) {
                nodesSize += pipeline->nodes->numOutputs * sizeof(RwUInt32);
            }
"""
T_OLD = """            tempSize = max * sizeof(RwDlTopSortData) + tempSize;
"""
T_NEW = """            tempSize = max * sizeof(RwDlTopSortData) + nodesSize;
"""
REPL = {}
for pos in range(len(LINES) + 1):
    decl = "".join(LINES[:pos]) + "            RwUInt32 nodesSize;" + NL + "".join(LINES[pos:])
    REPL["n%02d" % pos] = [(DECL_OLD, decl), (OLD, NEW), (T_OLD, T_NEW)]
