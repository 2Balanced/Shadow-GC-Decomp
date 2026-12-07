"""Wave 55 (R1): fn_8049C1E0: the temporary size's two statements interleaved with the block size's
four (statement order numbers the back end's temporaries; all are in one block before the loop)."""
import itertools
SCORE = ["fn_8049C1E0"]
NL = chr(10)
T = ["            tempSize = sortSize + tempSize;" + NL,
     "            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +" + NL +
     "                       pipeline->numNodes * numClusters * 16 + tempSize;" + NL]
B = ["            blockSize = numClusters * 8;" + NL,
     "            blockSize += numClusters * 12;" + NL,
     "            blockSize += pipeline->numNodes * numClusters * 4;" + NL,
     "            blockSize += pipeline->numNodes * (numClusters + 1) * 4;" + NL]
OLD = "".join(T) + "".join(B)
REPL = {}
for pos in itertools.combinations(range(6), 2):
    out, ti, bi = [], 0, 0
    for k in range(6):
        if k in pos:
            out.append(T[ti]); ti += 1
        else:
            out.append(B[bi]); bi += 1
    REPL["p%d%d" % pos] = [(OLD, "".join(out))]
