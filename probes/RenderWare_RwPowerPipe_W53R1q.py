"""Wave 53 (R1): fn_8049C1E0 (19 rows): the temporary size's second web through one-expression
inline results (RpCollision's axis lever)."""
SCORE = ["fn_8049C1E0"]
ANCH = "static inline RwUInt32 RwDlOutputSizes("
M1 = "            tempSize = sortSize + tempSize;\n"
S2 = """            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
CMP = "            size = lockSize;\n            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;\n"
ADD = "static inline RwUInt32 RwDlSum(RwUInt32 a, RwUInt32 b) {\n    return a + b;\n}\n\n"
REPL = {
 "m1": [(ANCH, ADD + ANCH), (M1, "            tempSize = RwDlSum(sortSize, tempSize);\n")],
 "cmp": [(ANCH, ADD + ANCH), (CMP, "            size = lockSize;\n            if (RwDlSum(tempSize, blockSize) > lockSize) size = RwDlSum(tempSize, blockSize);\n")],
 "m1cmp": [(ANCH, ADD + ANCH), (M1, "            tempSize = RwDlSum(sortSize, tempSize);\n"), (CMP, "            size = lockSize;\n            if (RwDlSum(tempSize, blockSize) > lockSize) size = RwDlSum(tempSize, blockSize);\n")],
 "s2": [(ANCH, ADD + ANCH), (S2, "            tempSize = RwDlSum(pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +\n                       pipeline->numNodes * numClusters * 16, tempSize);\n")],
 "s2b": [(ANCH, ADD + ANCH), (S2, "            tempSize = pipeline->numNodes * 20 + RwDlSum(pipeline->numNodes * numClusters * 36 +\n                       pipeline->numNodes * numClusters * 16, tempSize);\n")],
 "outer": [(ANCH, ADD + ANCH), (M1 + S2, "            tempSize = RwDlSum(pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +\n                       pipeline->numNodes * numClusters * 16, RwDlSum(sortSize, tempSize));\n")],
}
