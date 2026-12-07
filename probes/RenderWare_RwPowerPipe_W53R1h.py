"""Wave 53 (R1): fn_8049C1E0 on sortSize (33 rows): the temporary size's second web as a variable
of its own (chaseSize), at every declaration place; and tempSize/blockSize declaration orders."""
SCORE = ["fn_8049C1E0"]
S2 = """            tempSize = sortSize + tempSize;
            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
CMP = "            size = lockSize;\n            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;\n"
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
            RwUInt32 sortSize;
"""
lines = DECL.splitlines(True)
REPL = {}
FORMS = {
 "A": [(S2, "            chase = sortSize + tempSize;\n            chase = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +\n                       pipeline->numNodes * numClusters * 16 + chase;\n"),
       (CMP, CMP.replace("tempSize", "chase"))],
 "B": [(S2, "            tempSize = sortSize + tempSize;\n            chase = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +\n                       pipeline->numNodes * numClusters * 16 + tempSize;\n"),
       (CMP, CMP.replace("tempSize", "chase"))],
}
for f, rr in FORMS.items():
    for k in range(len(lines) + 1):
        nl = lines[:k] + ["            RwUInt32 chase;\n"] + lines[k:]
        REPL["%s%02d" % (f, k)] = [(DECL, "".join(nl))] + rr
# swap tempSize/blockSize
sw = DECL.replace("            RwUInt32 tempSize;\n            RwUInt32 blockSize;\n", "            RwUInt32 blockSize;\n            RwUInt32 tempSize;\n")
REPL["swap"] = [(DECL, sw)]
