"""Wave 53 (R1): fn_8049C1E0 on sortSize (W53R1e d7a, 33 rows): the second temporary-size web,
the comparison and declaration places."""
SCORE = ["fn_8049C1E0"]
CMP = "            size = lockSize;\n            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;\n"
S2 = """            tempSize = sortSize + tempSize;
            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
D = "            RwUInt32 sortSize;\n"
REPL = {
 "c1": [(CMP, "            tempSize += blockSize;\n            size = lockSize;\n            if (tempSize > lockSize) size = tempSize;\n")],
 "c2": [(CMP, "            blockSize += tempSize;\n            size = lockSize;\n            if (blockSize > lockSize) size = blockSize;\n")],
 "c3": [(CMP, "            size = lockSize;\n            if (blockSize + tempSize > lockSize) size = blockSize + tempSize;\n")],
 "s1": [(S2, "            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +\n                       pipeline->numNodes * numClusters * 16 + (sortSize + tempSize);\n")],
 "s2": [(D, ""), ("            RwUInt32 *outputs;\n", "            RwUInt32 *outputs;\n" + D)],
 "s3": [(D, ""), ("            RwUInt32 blockSize;\n", "            RwUInt32 blockSize;\n" + D)],
}
