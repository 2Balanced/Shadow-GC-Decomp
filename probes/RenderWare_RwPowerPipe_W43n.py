"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock), the size statements: types and casts."""
import itertools
SCORE = ["fn_8049C1E0"]
OLD = """            tempSize += max * sizeof(RwDlTopSortData) + pipeline->numNodes * numClusters * 36 +
                        pipeline->numNodes * numClusters * 16 + pipeline->numNodes * 20;
            blockSize = numClusters * 8 + numClusters * 12 + pipeline->numNodes * numClusters * 4 +
                        pipeline->numNodes * (numClusters + 1) * 4;
"""
N = "pipeline->numNodes"
C = "numClusters"
M12 = "max * sizeof(RwDlTopSortData)"
B1 = """            blockSize = numClusters * 8;
            blockSize += numClusters * 12;
            blockSize += pipeline->numNodes * numClusters * 4;
            blockSize += pipeline->numNodes * (numClusters + 1) * 4;
"""
REPL = {}
for suf in ("", "UL", "U"):
    P20 = N + " * 20" + suf
    P36 = N + " * " + C + " * 36" + suf
    P16 = N + " * " + C + " * 16" + suf
    T2S = {
        "a": "tempSize = (RwUInt32)(%s + %s) + tempSize;" % (P36, P16),
        "b": "tempSize = (RwUInt32)(%s) + (RwUInt32)(%s) + tempSize;" % (P36, P16),
        "c": "tempSize = %s + %s + tempSize;" % (P36, P16),
        "d": "tempSize += (RwUInt32)(%s + %s);" % (P36, P16),
        "e": "tempSize = (RwUInt32)(%s + %s + tempSize);" % (P36, P16),
    }
    T3S = {"a": "tempSize = %s + tempSize;" % P20, "b": "tempSize += %s;" % P20, "c": "tempSize = (RwUInt32)(%s) + tempSize;" % P20}
    for t2n, t2 in T2S.items():
        for t3n, t3 in T3S.items():
            for t1n, t1 in (("a", "tempSize = %s + tempSize;" % M12), ("b", "tempSize = (RwUInt32)(%s) + tempSize;" % M12)):
                body = "            %s\n            %s\n            %s\n" % (t1, t2, t3) + B1
                REPL["c" + (suf or "N") + t1n + t2n + t3n] = [(OLD, body)]
                body = B1 + "            %s\n            %s\n            %s\n" % (t1, t2, t3)
                REPL["d" + (suf or "N") + t1n + t2n + t3n] = [(OLD, body)]
