"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock), the size expressions."""
import itertools
SCORE = ["fn_8049C1E0"]
OLD = """            tempSize += max * sizeof(RwDlTopSortData) + pipeline->numNodes * numClusters * 36 +
                        pipeline->numNodes * numClusters * 16 + pipeline->numNodes * 20;
            blockSize = numClusters * 8 + numClusters * 12 + pipeline->numNodes * numClusters * 4 +
                        pipeline->numNodes * (numClusters + 1) * 4;
"""
OLD_A = """            blockSize += (numClusters - 1) * 0x1C + 0x30;
"""
T = {
    "T0": """            tempSize += max * sizeof(RwDlTopSortData) + pipeline->numNodes * numClusters * 36 +
                        pipeline->numNodes * numClusters * 16 + pipeline->numNodes * 20;
""",
    "T1": """            tempSize += max * sizeof(RwDlTopSortData);
            tempSize += pipeline->numNodes * numClusters * 36;
            tempSize += pipeline->numNodes * numClusters * 16;
            tempSize += pipeline->numNodes * 20;
""",
    "T2": """            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + (max * sizeof(RwDlTopSortData) + tempSize);
""",
    "T3": """            tempSize = max * sizeof(RwDlTopSortData) + tempSize;
            tempSize = pipeline->numNodes * numClusters * 36 + pipeline->numNodes * numClusters * 16 + tempSize;
            tempSize = pipeline->numNodes * 20 + tempSize;
""",
    "T4": """            tempSize = tempSize + max * sizeof(RwDlTopSortData) + pipeline->numNodes * numClusters * 36 +
                        pipeline->numNodes * numClusters * 16 + pipeline->numNodes * 20;
""",
    "T5": """            tempSize += max * sizeof(RwDlTopSortData);
            tempSize += pipeline->numNodes * numClusters * 36 + pipeline->numNodes * numClusters * 16;
            tempSize += pipeline->numNodes * 20;
""",
}
B = {
    "B0": """            blockSize = numClusters * 8 + numClusters * 12 + pipeline->numNodes * numClusters * 4 +
                        pipeline->numNodes * (numClusters + 1) * 4;
""",
    "B1": """            blockSize = numClusters * 8;
            blockSize += numClusters * 12;
            blockSize += pipeline->numNodes * numClusters * 4;
            blockSize += pipeline->numNodes * (numClusters + 1) * 4;
""",
}
A = {
    "A0": OLD_A,
    "A1": """            blockSize += 0x30 + (numClusters - 1) * 0x1C;
""",
    "A2": """            blockSize = (numClusters - 1) * 0x1C + blockSize + 0x30;
""",
}
REPL = {}
for (tn, t), (bn, b), (an, a) in itertools.product(T.items(), B.items(), A.items()):
    REPL[tn + bn + an] = [(OLD, t + b), (OLD_A, a)]
    REPL[tn + bn + an + "r"] = [(OLD, b + t), (OLD_A, a)]
