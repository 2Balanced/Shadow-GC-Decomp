"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock), the size statements interleaved."""
import itertools
SCORE = ["fn_8049C1E0"]
OLD = """            tempSize += max * sizeof(RwDlTopSortData) + pipeline->numNodes * numClusters * 36 +
                        pipeline->numNodes * numClusters * 16 + pipeline->numNodes * 20;
            blockSize = numClusters * 8 + numClusters * 12 + pipeline->numNodes * numClusters * 4 +
                        pipeline->numNodes * (numClusters + 1) * 4;
"""
N = "pipeline->numNodes"
C = "numClusters"
P20 = N + " * 20"
P36 = N + " * " + C + " * 36"
P16 = N + " * " + C + " * 16"
M12 = "max * sizeof(RwDlTopSortData)"
BS = ["blockSize = numClusters * 8;", "blockSize += numClusters * 12;",
      "blockSize += pipeline->numNodes * numClusters * 4;",
      "blockSize += pipeline->numNodes * (numClusters + 1) * 4;"]
T1 = {"a": "tempSize = %s + tempSize;" % M12, "b": "tempSize += %s;" % M12}
T2 = {"a": "tempSize = %s + %s + tempSize;" % (P36, P16), "b": "tempSize += %s + %s;" % (P36, P16),
      "c": "tempSize = (%s + %s) + tempSize;" % (P36, P16)}
T3 = {"a": "tempSize = %s + tempSize;" % P20, "b": "tempSize += %s;" % P20}
REPL = {}
for t1n, t1 in T1.items():
    for t2n, t2 in T2.items():
        for t3n, t3 in T3.items():
            ts = [t1, t2, t3]
            for pos in itertools.combinations(range(7), 3):
                seq = []
                ti = bi = 0
                for k in range(7):
                    if k in pos:
                        seq.append(ts[ti]); ti += 1
                    else:
                        seq.append(BS[bi]); bi += 1
                body = "".join("            " + s + "\n" for s in seq)
                REPL["m" + t1n + t2n + t3n + "".join(map(str, pos))] = [(OLD, body)]
