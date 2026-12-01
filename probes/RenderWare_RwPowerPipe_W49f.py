"""Wave 49 (r1): fn_8049C1E0, the temporary size's second web as a variable of its own."""
SCORE = ["fn_8049C1E0"]
DECL = """            RwDlTopSortData *sortDst;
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
A1 = "            tempSize = max * sizeof(RwDlTopSortData) + tempSize;\n            tempSize = pipeline->numNodes * 20"
B1 = "            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;\n"
FORMS = {
 "t2a": [(A1, "            tempSize = max * sizeof(RwDlTopSortData) + tempSize;\n            scratch = pipeline->numNodes * 20"),
         ("                       pipeline->numNodes * numClusters * 16 + tempSize;\n", "                       pipeline->numNodes * numClusters * 16 + tempSize;\n"),
         (B1, "            if (scratch + blockSize > lockSize) size = scratch + blockSize;\n")],
 "t2b": [(A1, "            scratch = max * sizeof(RwDlTopSortData) + tempSize;\n            scratch = pipeline->numNodes * 20"),
         ("                       pipeline->numNodes * numClusters * 16 + tempSize;\n", "                       pipeline->numNodes * numClusters * 16 + scratch;\n"),
         (B1, "            if (scratch + blockSize > lockSize) size = scratch + blockSize;\n")],
}
REPL = {}
lines = DECL.splitlines(True)
for k, f in FORMS.items():
    for pos in range(len(lines) + 1):
        new = "".join(lines[:pos]) + "            RwUInt32 scratch;\n" + "".join(lines[pos:])
        REPL["%s_%d" % (k, pos)] = [(DECL, new)] + f
