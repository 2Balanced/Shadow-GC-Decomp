"""Wave 56 (R1): fn_8049C1E0, the block size's first four terms as one expression: every binary
tree over every term order (W56R1b found the one-expression form gives the temporary size r7 and
the *36 product r22; the sum's association decides the rest)."""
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
def trees(xs):
    if len(xs) == 1:
        yield xs[0]
        return
    for i in range(1, len(xs)):
        for l in trees(xs[:i]):
            for r in trees(xs[i:]):
                yield "(" + l + " + " + r + ")"
REPL = {}
for p in itertools.permutations(range(4)):
    for ti, t in enumerate(trees([T[i] for i in p])):
        k = "o" + "".join(str(i) for i in p) + "t%d" % ti
        REPL[k] = [(BS, "            blockSize = " + t + ";" + NL), (CMP, CMP2)]
