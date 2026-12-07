"""Wave 56 (R1): fn_8049C1E0, the block size's first four terms as one expression (term orders),
so that its value is an expression temporary copied into the block size."""
import itertools
NL = chr(10)
SCORE = ["fn_8049C1E0"]
BS = ("            blockSize = numClusters * 8;" + NL +
      "            blockSize += numClusters * 12;" + NL +
      "            blockSize += pipeline->numNodes * numClusters * 4;" + NL +
      "            blockSize += pipeline->numNodes * (numClusters + 1) * 4;" + NL)
CMP = "            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;" + NL
CMP2 = ("            tempSize += blockSize;" + NL +
        "            if (tempSize > lockSize) size = tempSize;" + NL)
T = ["numClusters * 8", "numClusters * 12", "pipeline->numNodes * numClusters * 4",
     "pipeline->numNodes * (numClusters + 1) * 4"]
REPL = {}
for p in itertools.permutations(range(4)):
    e = " + ".join(T[i] for i in p)
    k = "o" + "".join(str(i) for i in p)
    REPL[k] = [(BS, "            blockSize = " + e + ";" + NL), (CMP, CMP2)]
    if p[0] == 0:
        REPL[k + "_pg"] = [(BS, "            blockSize = " + "(" * 2 + T[p[0]] + " + " + T[p[1]] + ") + " + T[p[2]] + ") + " + T[p[3]] + ";" + NL), (CMP, CMP2)]
