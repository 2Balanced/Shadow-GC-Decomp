"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock), the temporary size expression: tree shapes."""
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
LEAVES = {"A": N + " * 20", "B": N + " * " + C + " * 36", "C": N + " * " + C + " * 16"}
DS = {"d": "(max * sizeof(RwDlTopSortData) + tempSize)", "e": "(tempSize + max * sizeof(RwDlTopSortData))"}

def shapes(xs):
    if len(xs) == 1:
        yield xs[0]
        return
    for k in range(1, len(xs)):
        for l in shapes(xs[:k]):
            for r in shapes(xs[k:]):
                yield "(" + l + " + " + r + ")"

REPL = {}
n = 0
for dn, d in DS.items():
    leaves = dict(LEAVES)
    leaves["D"] = d
    for perm in itertools.permutations("ABCD"):
        for si, shp in enumerate(shapes(list(perm))):
            expr = shp
            for k, v in leaves.items():
                expr = expr.replace(k, "\0" + k)
            for k, v in leaves.items():
                expr = expr.replace("\0" + k, v)
            t = "            tempSize = %s;\n" % expr
            name = dn + "".join(perm) + str(si)
            REPL[name + "t"] = [(OLD, t + B1)]
            REPL[name + "b"] = [(OLD, B1 + t)]
