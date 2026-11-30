"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock), the size statements (GC/2.7 pulls the first
term of a left-leaning sum out and adds it last: a + b + c + d -> a + ((b + c) + d))."""
import itertools
SCORE = ["fn_8049C1E0"]
OLD = """            tempSize = max * sizeof(RwDlTopSortData) + tempSize;
            tempSize = pipeline->numNodes * numClusters * 36 + pipeline->numNodes * numClusters * 16 +
                       tempSize;
            tempSize = pipeline->numNodes * 20 + tempSize;
            blockSize = numClusters * 8;
            blockSize += numClusters * 12;
            blockSize += pipeline->numNodes * numClusters * 4;
            blockSize += pipeline->numNodes * (numClusters + 1) * 4;
"""
N = "pipeline->numNodes"
C = "numClusters"
P20 = N + " * 20"
P36 = N + " * " + C + " * 36"
P16 = N + " * " + C + " * 16"
M12 = "max * sizeof(RwDlTopSortData)"
TS = {
    "a": ["tempSize = %s + tempSize;" % M12, "tempSize = %s + %s + %s + tempSize;" % (P20, P36, P16)],
    "b": ["tempSize = %s + %s + %s + (%s + tempSize);" % (P20, P36, P16, M12)],
}
BS = {
    "a": ["blockSize = numClusters * 8;", "blockSize += numClusters * 12;",
          "blockSize += pipeline->numNodes * numClusters * 4;",
          "blockSize += pipeline->numNodes * (numClusters + 1) * 4;"],
    "b": ["blockSize = numClusters * 8 + numClusters * 12;",
          "blockSize += pipeline->numNodes * numClusters * 4;",
          "blockSize += pipeline->numNodes * (numClusters + 1) * 4;"],
}
REPL = {}
for tn, ts in TS.items():
    for bn, bs in BS.items():
        n = len(ts) + len(bs)
        for pos in itertools.combinations(range(n), len(ts)):
            seq = []
            ti = bi = 0
            for k in range(n):
                if k in pos:
                    seq.append(ts[ti]); ti += 1
                else:
                    seq.append(bs[bi]); bi += 1
            REPL["o" + tn + bn + "".join(map(str, pos))] = [(OLD, "".join("            " + s + "\n" for s in seq))]
