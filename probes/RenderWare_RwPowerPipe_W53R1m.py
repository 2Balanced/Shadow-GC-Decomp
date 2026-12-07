"""Wave 53 (R1): fn_8049C1E0 after size02 (19 rows): every declaration moved to each place."""
SCORE = ["fn_8049C1E0"]
DECL = """            RwDlTopSortData *sortDst;
            RwDlTopSortData *sortSrc;
            RwUInt32 size;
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
            RwUInt32 sortSize;
"""
lines = DECL.splitlines(True)
REPL = {}
for si, src in enumerate(lines):
    rest = lines[:si] + lines[si + 1:]
    for k in range(len(rest) + 1):
        nl = rest[:k] + [src] + rest[k:]
        if nl == lines:
            continue
        REPL["m%02d_%02d" % (si, k)] = [(DECL, "".join(nl))]
