"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock): the maximum node count as a variable or not."""
SCORE = ["fn_8049C1E0"]
G = "RW_PIPE_GLOBAL(RwUInt32, 0x38)"
A_OLD = """            max = RW_PIPE_GLOBAL(RwUInt32, 0x38);
            tempSize = pipeline->numNodes * sizeof(RwDlPipelineNode);
            lockSize = max * sizeof(RwDlPipelineNode) + max * 32 * sizeof(RwUInt32) +
                       max * sizeof(RwDlTopSortData);
"""
A_NEW = """            tempSize = pipeline->numNodes * sizeof(RwDlPipelineNode);
            lockSize = %s * sizeof(RwDlPipelineNode) + %s * 32 * sizeof(RwUInt32) +
                       %s * sizeof(RwDlTopSortData);
""" % (G, G, G)
M_OLD = "            tempSize = max * sizeof(RwDlTopSortData) + tempSize;\n"
M_NEW = "            tempSize = %s * sizeof(RwDlTopSortData) + tempSize;\n" % G
S_OLD = """                max = RW_PIPE_GLOBAL(RwUInt32, 0x38);
                outputs = (RwUInt32 *)(pipeline->nodes + max);
"""
S_NEW = """                outputs = (RwUInt32 *)(pipeline->nodes + %s);
""" % G
S2_OLD = "                sortSrc = (RwDlTopSortData *)(outputs + max * 32);\n"
S2_NEW = "                sortSrc = (RwDlTopSortData *)(outputs + %s * 32);\n" % G
D_OLD = "            RwUInt32 max;\n"
REPL = {
    "nomax_a": [(A_OLD, A_NEW), (M_OLD, M_NEW)],
    "nomax_s": [(S_OLD, S_NEW), (S2_OLD, S2_NEW)],
    "nomax_both": [(A_OLD, A_NEW), (M_OLD, M_NEW), (S_OLD, S_NEW), (S2_OLD, S2_NEW), (D_OLD, "")],
    "max2": [(D_OLD, "            RwUInt32 max;\n            RwUInt32 max2;\n"), (S_OLD, S_OLD.replace("max", "max2")), (S2_OLD, S2_OLD.replace("max", "max2"))],
}
