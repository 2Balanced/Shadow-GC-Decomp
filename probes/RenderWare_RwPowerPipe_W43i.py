"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock): declaration orders (registers of the sort move)."""
import itertools, random
SCORE = ["fn_8049C1E0"]
NL = "\n"
HEAD = "    if (pipeline != NULL && pipeline->locked) {" + NL + "        if (pipeline->numNodes != 0) {" + NL
D = {
    "o": "RwUInt32 numOutputs = 0;", "f": "RwBool failed = 0;", "n": "RwUInt32 numInited = 0;",
    "c": "RwUInt32 numClusters;", "m": "RwUInt32 max;", "l": "RwUInt32 lockSize;",
    "t": "RwUInt32 tempSize;", "b": "RwUInt32 blockSize;", "s": "RwUInt32 size;", "i": "RwInt32 i;",
    "O": "RwUInt32 *outputs;", "P": "RwUInt32 *packed;", "S": "RwDlTopSortData *sortSrc;",
    "D": "RwDlTopSortData *sortDst;",
}
CUR = "OPSDofncmltbsi"
OLD = HEAD + "".join("            %s%s" % (D[c], NL) for c in CUR)
random.seed(43)
orders = set()
movers = "OPSDsi"
for perm in itertools.permutations(movers):
    p = "".join(perm)
    for k in (4,):
        orders.add(p[:k] + "ofncmltb" + p[k:])
orders = sorted(orders)
REPL = {}
for order in orders:
    body = HEAD + "".join("            %s%s" % (D[c], NL) for c in order)
    REPL["x_" + order] = [(OLD, body)]
