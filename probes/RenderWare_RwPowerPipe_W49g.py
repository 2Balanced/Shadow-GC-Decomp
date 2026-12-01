"""Wave 49 (r1): fn_8049C1E0, where the temporary size's last sums are made (colsim: the second
web of tempSize is a back-end temporary in retail)."""
SCORE = ["fn_8049C1E0"]
CMP = "            size = lockSize;\n            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;\n"
S2 = """            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
E2 = "(pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 + pipeline->numNodes * numClusters * 16 + tempSize)"
REPL = {
 "v1": [(CMP, "            tempSize += blockSize;\n            size = lockSize;\n            if (tempSize > lockSize) size = tempSize;\n")],
 "v1b": [(CMP, "            tempSize = tempSize + blockSize;\n            size = lockSize;\n            if (tempSize > lockSize) size = tempSize;\n")],
 "v1c": [(CMP, "            tempSize = blockSize + tempSize;\n            size = lockSize;\n            if (tempSize > lockSize) size = tempSize;\n")],
 "v2": [(CMP, "            tempSize += blockSize;\n            size = tempSize > lockSize ? tempSize : lockSize;\n")],
 "v3": [(S2, ""), ("            blockSize += (numClusters - 1) * 0x1C + 0x30;\n", "            blockSize += (numClusters - 1) * 0x1C + 0x30;\n" + S2)],
 "v4": [(S2, ""), (CMP, "            size = lockSize;\n            if (%s + blockSize > lockSize) size = %s + blockSize;\n" % (E2, E2))],
 "v5": [(S2, ""), (CMP, "            tempSize = %s + blockSize;\n            size = lockSize;\n            if (tempSize > lockSize) size = tempSize;\n" % E2)],
 "v6": [(CMP, "            blockSize += tempSize;\n            size = lockSize;\n            if (blockSize > lockSize) size = blockSize;\n")],
}
