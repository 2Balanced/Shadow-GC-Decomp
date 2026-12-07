"""Wave 53 (R1): fn_8049C1E0: the sort data's size (max * 12, shared by the lock size and the
temporary size) as a declared local: retail's first temporary sum takes it as first operand."""
SCORE = ["fn_8049C1E0"]
M1 = "            tempSize = max * sizeof(RwDlTopSortData) + tempSize;\n"
L1 = """            lockSize = max * sizeof(RwDlPipelineNode) + max * 32 * sizeof(RwUInt32) +
                       max * sizeof(RwDlTopSortData);
"""
L1s = """            lockSize = max * sizeof(RwDlPipelineNode) + max * 32 * sizeof(RwUInt32) +
                       sortSize;
"""
MX = "            max = RW_PIPE_GLOBAL(RwUInt32, 0x38);\n"
DECLS = ["            RwDlTopSortData *sortDst;\n", "            RwUInt32 size;\n", "            RwUInt32 numClusters;\n",
         "            RwUInt32 max;\n", "            RwUInt32 lockSize;\n", "            RwUInt32 tempSize;\n",
         "            RwUInt32 blockSize;\n", "            RwInt32 i;\n"]
REPL = {}
for di, d in enumerate(DECLS):
    for form in ("a", "b", "c"):
        r = [(d, d + "            RwUInt32 sortSize;\n")]
        if form == "a":
            r += [(MX, MX + "            sortSize = max * sizeof(RwDlTopSortData);\n"), (L1, L1s),
                  (M1, "            tempSize = sortSize + tempSize;\n")]
        elif form == "b":
            r += [(MX, MX + "            sortSize = max * sizeof(RwDlTopSortData);\n"), (L1, L1s),
                  (M1, "            tempSize = tempSize + sortSize;\n")]
        else:
            r += [(M1, "            sortSize = max * sizeof(RwDlTopSortData);\n            tempSize = sortSize + tempSize;\n")]
        REPL["d%d%s" % (di, form)] = r
