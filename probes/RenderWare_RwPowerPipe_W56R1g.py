"""Wave 56 (R1): fn_8049C1E0, the temporary size's later terms as one flat sum (every term order),
with the final sum written into the temporary size."""
import itertools
NL = chr(10)
SCORE = ["fn_8049C1E0"]
TS = ("            tempSize = sortSize + tempSize;" + NL +
      "            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +" + NL +
      "                       pipeline->numNodes * numClusters * 16 + tempSize;" + NL)
CMP = "            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;" + NL
CMP2 = ("            tempSize += blockSize;" + NL +
        "            if (tempSize > lockSize) size = tempSize;" + NL)
T = ["pipeline->numNodes * 20", "pipeline->numNodes * numClusters * 36",
     "pipeline->numNodes * numClusters * 16", "sortSize", "tempSize"]
REPL = {}
for p in itertools.permutations(range(5)):
    e = " + ".join(T[i] for i in p)
    REPL["o" + "".join(map(str, p))] = [(TS, "            tempSize = " + e + ";" + NL), (CMP, CMP2)]
