"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock), the temporary size expression."""
import itertools
SCORE = ["fn_8049C1E0"]
OLD = """            tempSize += max * sizeof(RwDlTopSortData) + pipeline->numNodes * numClusters * 36 +
                        pipeline->numNodes * numClusters * 16 + pipeline->numNodes * 20;
            blockSize = numClusters * 8 + numClusters * 12 + pipeline->numNodes * numClusters * 4 +
                        pipeline->numNodes * (numClusters + 1) * 4;
"""
B1 = """            blockSize = numClusters * 8;
            blockSize += numClusters * 12;
            blockSize += pipeline->numNodes * numClusters * 4;
            blockSize += pipeline->numNodes * (numClusters + 1) * 4;
"""
N = "pipeline->numNodes"
C = "numClusters"
M12 = "max * sizeof(RwDlTopSortData)"
P36 = N + " * " + C + " * 36"
P16 = N + " * " + C + " * 16"
P20 = N + " * 20"
T = {
    "E1": "            tempSize = %s + (%s + %s) + (%s + tempSize);\n" % (P20, P36, P16, M12),
    "E2": "            tempSize = %s + %s + %s + %s + tempSize;\n" % (P20, P36, P16, M12),
    "E3": "            tempSize = %s + (%s + %s) + %s + tempSize;\n" % (P20, P36, P16, M12),
    "E4": "            tempSize = %s + (%s + %s + (%s + tempSize));\n" % (P20, P36, P16, M12),
    "E5": "            tempSize = (%s + tempSize) + (%s + %s) + %s;\n" % (M12, P36, P16, P20),
    "E6": "            tempSize = %s + tempSize + (%s + %s) + %s;\n" % (M12, P36, P16, P20),
    "E7": "            tempSize = tempSize + %s + (%s + %s) + %s;\n" % (M12, P36, P16, P20),
    "S1": "            tempSize = %s + tempSize;\n            tempSize = %s + %s + tempSize;\n            tempSize = %s + tempSize;\n" % (M12, P36, P16, P20),
    "S2": "            tempSize = %s + tempSize;\n            tempSize = (%s + %s) + tempSize;\n            tempSize = tempSize + %s;\n" % (M12, P36, P16, P20),
    "S3": "            tempSize = %s + tempSize;\n            tempSize += %s + %s;\n            tempSize += %s;\n" % (M12, P36, P16, P20),
    "S4": "            tempSize = %s + tempSize;\n            tempSize = %s + (%s + %s + tempSize);\n" % (M12, P20, P36, P16),
    "S5": "            tempSize = %s + tempSize;\n            tempSize = %s + (%s + %s) + tempSize;\n" % (M12, P20, P36, P16),
}
REPL = {}
for (tn, t) in T.items():
    REPL[tn + "_tb"] = [(OLD, t + B1)]
    REPL[tn + "_bt"] = [(OLD, B1 + t)]
