"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock): the sort's loops (increment order, declarations)."""
import itertools
SCORE = ["fn_8049C1E0"]
L1_OLD = """    node = pipeline->nodes;
    for (i = 0; i < pipeline->numNodes; i++, node++) {
        if (node->nodeDef != NULL) {
            node->topSortData->word[0] = node->topSortData->word[1] = 0;
        }
    }
"""
L1_NEW = """    node = pipeline->nodes;
    for (i = 0; i < pipeline->numNodes; node++, i++) {
        if (node->nodeDef != NULL) {
            node->topSortData->word[0] = node->topSortData->word[1] = 0;
        }
    }
"""
L2_OLD = """    node = pipeline->nodes;
    for (i = 0; i < pipeline->numNodes; i++, node++) {
        if (node->nodeDef != NULL) {
            RwUInt32 n = node->numOutputs;
"""
L2_NEW = """    node = pipeline->nodes;
    for (i = 0; i < pipeline->numNodes; node++, i++) {
        if (node->nodeDef != NULL) {
            RwUInt32 n = node->numOutputs;
"""
D_OLD = """    RwDlTopSort sort;
    RwDlPipelineNode *node;
    RwUInt32 i;
"""
DECLS = {
    "d0": D_OLD,
    "d1": """    RwDlTopSort sort;
    RwUInt32 i;
    RwDlPipelineNode *node;
""",
    "d2": """    RwUInt32 i;
    RwDlPipelineNode *node;
    RwDlTopSort sort;
""",
    "d3": """    RwDlPipelineNode *node;
    RwUInt32 i;
    RwDlTopSort sort;
""",
}
REPL = {}
for dn, d in DECLS.items():
    for inc in ("aa", "ba", "ab", "bb"):
        pairs = [(D_OLD, d)]
        if inc[0] == "b":
            pairs.append((L1_OLD, L1_NEW))
        if inc[1] == "b":
            pairs.append((L2_OLD, L2_NEW))
        REPL[dn + inc] = pairs
