"""Wave 53 (R1): fn_8049C1E0 on RwDlOutputSizes (26 rows): one declaration moved to each place."""
SCORE = ["fn_8049C1E0"]
DECL = """            RwDlTopSortData *sortDst;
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
            RwUInt32 sortSize;
"""
lines = DECL.splitlines(True)
REPL = {}
for name in ("size;", "numClusters;", "max;", "lockSize;", "tempSize;", "blockSize;", "sortSize;", "i;"):
    src = [l for l in lines if l.rstrip().endswith(" " + name)][0]
    rest = [l for l in lines if l is not src]
    for k in range(len(rest) + 1):
        nl = rest[:k] + [src] + rest[k:]
        if nl == lines:
            continue
        REPL["%s%02d" % (name[:-1], k)] = [(DECL, "".join(nl))]
