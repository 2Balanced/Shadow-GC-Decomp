"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock): declaration order of the size variables."""
import itertools
SCORE = ["fn_8049C1E0"]
NL = "\n"
DECL_OLD = """            RwDlTopSortData *sortDst;
            RwUInt32 size;
            RwDlTopSortData *sortSrc;
            RwUInt32 *packed;
            RwUInt32 numOutputs = 0;
            RwBool failed = 0;
            RwUInt32 numInited = 0;
            RwUInt32 numClusters;
            RwUInt32 max;
            RwUInt32 lockSize;
            RwUInt32 tempSize;
            RwUInt32 blockSize;
            RwUInt32 *outputs;
            RwInt32 i;
"""
D = {"c": "RwUInt32 numClusters;", "m": "RwUInt32 max;", "l": "RwUInt32 lockSize;",
     "t": "RwUInt32 tempSize;", "b": "RwUInt32 blockSize;"}
HEAD = """            RwDlTopSortData *sortDst;
            RwUInt32 size;
            RwDlTopSortData *sortSrc;
            RwUInt32 *packed;
            RwUInt32 numOutputs = 0;
            RwBool failed = 0;
            RwUInt32 numInited = 0;
"""
TAIL = """            RwUInt32 *outputs;
            RwInt32 i;
"""
REPL = {}
for perm in itertools.permutations("cmltb"):
    body = HEAD + "".join("            %s%s" % (D[c], NL) for c in perm) + TAIL
    REPL["q_" + "".join(perm)] = [(DECL_OLD, body)]
    body = HEAD + TAIL + "".join("            %s%s" % (D[c], NL) for c in perm)
    REPL["r_" + "".join(perm)] = [(DECL_OLD, body)]
