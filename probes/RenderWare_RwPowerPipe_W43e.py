"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock): the sort's input count loop, the sort data move."""
SCORE = ["fn_8049C1E0"]
L2_OLD = """            RwUInt32 *out = node->outputs;
            RwUInt32 n;
            for (n = node->numOutputs; n != 0; n--, out++) {
                if ((RwInt32)*out != -1) pipeline->nodes[*out].topSortData->word[0]++;
            }
"""
L2 = {
    "w1": """            RwUInt32 *out = node->outputs;
            RwUInt32 n = node->numOutputs;
            while (n--) {
                if ((RwInt32)*out != -1) pipeline->nodes[*out].topSortData->word[0]++;
                out++;
            }
""",
    "w2": """            RwUInt32 n = node->numOutputs;
            RwUInt32 *out = node->outputs;
            while (n--) {
                if ((RwInt32)*out != -1) pipeline->nodes[*out].topSortData->word[0]++;
                out++;
            }
""",
    "w3": """            RwUInt32 n = node->numOutputs;
            if (n != 0) {
                RwUInt32 *out = node->outputs;
                do {
                    if ((RwInt32)*out != -1) pipeline->nodes[*out].topSortData->word[0]++;
                    out++;
                } while (--n);
            }
""",
    "w4": """            RwInt32 *out = (RwInt32 *)node->outputs;
            RwUInt32 n = node->numOutputs;
            while (n--) {
                if (*out != -1) pipeline->nodes[*out].topSortData->word[0]++;
                out++;
            }
""",
    "w5": """            RwUInt32 n = node->numOutputs;
            RwInt32 *out = (RwInt32 *)node->outputs;
            while (n-- > 0) {
                if (*out != -1) pipeline->nodes[*out].topSortData->word[0]++;
                out++;
            }
""",
    "w6": """            RwInt32 *out = (RwInt32 *)node->outputs;
            RwUInt32 n = node->numOutputs;
            while (n--) {
                RwInt32 o = *out++;
                if (o != -1) pipeline->nodes[o].topSortData->word[0]++;
            }
""",
}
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
                for (i = pipeline->numNodes - 1; i >= 0; i--) {
                    sortDst--;
                    memcpy(sortDst, &sortSrc[i], sizeof(RwDlTopSortData));
                    pipeline->nodes[i].topSortData = sortDst;
                }
                sortSrc += i;
""",
    "s6": """                sortDst = (RwDlTopSortData *)((u8 *)pipeline->superBlock + size) - 1;
                sortSrc = &((RwDlTopSortData *)(outputs + max * 32))[pipeline->numNodes - 1];
                for (i = pipeline->numNodes - 1; i >= 0; i--) {
                    memcpy(sortDst, sortSrc, sizeof(RwDlTopSortData));
                    pipeline->nodes[i].topSortData = sortDst;
                    sortSrc--;
                    sortDst--;
                }
""",
}
REPL = {}
for k, v in L2.items():
    REPL[k] = [(L2_OLD, v)]
for k, v in S.items():
    REPL[k] = [(S_OLD, v)]
