"""Wave 53 (R1): fn_8049C1E0 after size02: the temporary size as a common subexpression (a back
end temporary, numbered after the cluster products): computed before the block-size loop and
written out again in the comparison."""
SCORE = ["fn_8049C1E0"]
OLD = """            tempSize = sortSize + tempSize;
            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
CMP = "            size = lockSize;\n            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;\n"
E = "(pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 + pipeline->numNodes * numClusters * 16 + (sortSize + outSize))"
E2 = "(pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 + pipeline->numNodes * numClusters * 16 + chase)"
T1 = "            tempSize = RwDlOutputSizes(pipeline, tempSize);\n"
DT = "            RwUInt32 tempSize;\n"
REPL = {
 "cse1": [(DT, DT + "            RwUInt32 outSize;\n"), (T1, "            outSize = RwDlOutputSizes(pipeline, tempSize);\n"),
          (OLD, "            tempSize = %s;\n" % E), (CMP, "            size = lockSize;\n            if (%s + blockSize > lockSize) size = %s + blockSize;\n" % (E, E))],
 "cse2": [(DT, DT + "            RwUInt32 chase;\n"),
          (OLD, "            chase = sortSize + tempSize;\n            tempSize = %s;\n" % E2), (CMP, "            size = lockSize;\n            if (%s + blockSize > lockSize) size = %s + blockSize;\n" % (E2, E2))],
 "cse3": [(DT, DT + "            RwUInt32 chase;\n"),
          (OLD, "            chase = sortSize + tempSize;\n            tempSize = %s;\n" % E2), (CMP, "            size = lockSize;\n            if (%s + blockSize > lockSize) size = tempSize + blockSize;\n" % E2)],
 "cse4": [(DT, DT + "            RwUInt32 chase;\n"),
          (OLD, "            chase = sortSize + tempSize;\n            tempSize = %s;\n" % E2), (CMP, "            size = lockSize;\n            if (tempSize + blockSize > lockSize) size = %s + blockSize;\n" % E2)],
}
