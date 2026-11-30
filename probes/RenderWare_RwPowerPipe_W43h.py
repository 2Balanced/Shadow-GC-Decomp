"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock): loop 2 increments, the sort data move."""
import itertools
SCORE = ["fn_8049C1E0"]
L2_OLD = """    for (i = 0; i < pipeline->numNodes; i++, node++) {
        if (node->nodeDef != NULL) {
            RwUInt32 n = node->numOutputs;
"""
L2_NEW = """    for (i = 0; i < pipeline->numNodes; node++, i++) {
        if (node->nodeDef != NULL) {
            RwUInt32 n = node->numOutputs;
"""
S_OLD = """                sortDst = (RwDlTopSortData *)((u8 *)pipeline->superBlock + size) - 1;
                sortSrc = (RwDlTopSortData *)(outputs + max * 32) + (pipeline->numNodes - 1);
                for (i = pipeline->numNodes - 1; i >= 0; i--) {
                    memcpy(sortDst, sortSrc, sizeof(RwDlTopSortData));
                    pipeline->nodes[i].topSortData = sortDst;
                    sortSrc--;
                    sortDst--;
                }
"""
S = {
    "s0": S_OLD,
    "s1": """                sortDst = (RwDlTopSortData *)((u8 *)pipeline->superBlock + size);
                sortSrc = (RwDlTopSortData *)(outputs + max * 32) + (pipeline->numNodes - 1);
                for (i = pipeline->numNodes - 1; i >= 0; i--) {
                    sortDst--;
                    memcpy(sortDst, sortSrc, sizeof(RwDlTopSortData));
                    pipeline->nodes[i].topSortData = sortDst;
                    sortSrc--;
                }
""",
    "s2": """                sortDst = (RwDlTopSortData *)((u8 *)pipeline->superBlock + size);
                sortSrc = (RwDlTopSortData *)(outputs + max * 32);
                sortSrc += pipeline->numNodes - 1;
                for (i = pipeline->numNodes - 1; i >= 0; i--) {
                    sortDst--;
                    memcpy(sortDst, sortSrc, sizeof(RwDlTopSortData));
                    pipeline->nodes[i].topSortData = sortDst;
                    sortSrc--;
                }
""",
    "s3": """                sortDst = (RwDlTopSortData *)((u8 *)pipeline->superBlock + size) - 1;
                sortSrc = (RwDlTopSortData *)(outputs + max * 32);
                sortSrc += pipeline->numNodes - 1;
                for (i = pipeline->numNodes - 1; i >= 0; i--) {
                    memcpy(sortDst, sortSrc, sizeof(RwDlTopSortData));
                    pipeline->nodes[i].topSortData = sortDst;
                    sortSrc--;
                    sortDst--;
                }
""",
    "s4": """                sortDst = (RwDlTopSortData *)((u8 *)pipeline->superBlock + size);
                sortDst--;
                sortSrc = (RwDlTopSortData *)(outputs + max * 32);
                sortSrc += pipeline->numNodes - 1;
                for (i = pipeline->numNodes - 1; i >= 0; i--) {
                    memcpy(sortDst, sortSrc, sizeof(RwDlTopSortData));
                    pipeline->nodes[i].topSortData = sortDst;
                    sortSrc--;
                    sortDst--;
                }
""",
    "s5": """                sortDst = (RwDlTopSortData *)((u8 *)pipeline->superBlock + size);
                sortSrc = (RwDlTopSortData *)(outputs + max * 32);
                sortSrc += pipeline->numNodes - 1;
                for (i = pipeline->numNodes - 1; i >= 0; i--) {
                    memcpy(--sortDst, sortSrc, sizeof(RwDlTopSortData));
                    pipeline->nodes[i].topSortData = sortDst;
                    sortSrc--;
                }
""",
    "s6": """                sortSrc = (RwDlTopSortData *)(outputs + max * 32);
                sortSrc += pipeline->numNodes - 1;
                sortDst = (RwDlTopSortData *)((u8 *)pipeline->superBlock + size);
                for (i = pipeline->numNodes - 1; i >= 0; i--) {
                    sortDst--;
                    memcpy(sortDst, sortSrc, sizeof(RwDlTopSortData));
                    pipeline->nodes[i].topSortData = sortDst;
                    sortSrc--;
                }
""",
    "s7": """                sortDst = (RwDlTopSortData *)((u8 *)pipeline->superBlock + size);
                sortSrc = (RwDlTopSortData *)(outputs + max * 32);
                sortSrc += pipeline->numNodes - 1;
                for (i = pipeline->numNodes - 1; i >= 0; i--) {
                    sortDst--;
                    memcpy(sortDst, sortSrc, sizeof(RwDlTopSortData));
                    sortSrc--;
                    pipeline->nodes[i].topSortData = sortDst;
                }
""",
}
REPL = {}
for (sn, s), l2 in itertools.product(S.items(), ("a", "b")):
    pairs = [(S_OLD, s)]
    if l2 == "b":
        pairs.append((L2_OLD, L2_NEW))
    REPL[sn + l2] = pairs
