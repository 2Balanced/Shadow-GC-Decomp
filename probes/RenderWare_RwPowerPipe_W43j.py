"""Wave 43 (w5): fn_8049C1E0: a counter of its own for the sort data move."""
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
LINES = DECL_OLD.splitlines(True)
LOOP_OLD = """                for (i = pipeline->numNodes - 1; i >= 0; i--) {
                    memcpy(sortDst, sortSrc, sizeof(RwDlTopSortData));
                    pipeline->nodes[i].topSortData = sortDst;
"""
LOOP_NEW = """                for (j = pipeline->numNodes - 1; j >= 0; j--) {
                    memcpy(sortDst, sortSrc, sizeof(RwDlTopSortData));
                    pipeline->nodes[j].topSortData = sortDst;
"""
REPL = {}
for pos in range(len(LINES) + 1):
    decl = "".join(LINES[:pos]) + "            RwInt32 j;" + NL + "".join(LINES[pos:])
    REPL["j%02d" % pos] = [(DECL_OLD, decl), (LOOP_OLD, LOOP_NEW)]
# the block-local counter
REPL["blk"] = [(LOOP_OLD, LOOP_NEW), ("""            {
                max = RW_PIPE_GLOBAL(RwUInt32, 0x38);
""", """            {
                RwInt32 j;
                max = RW_PIPE_GLOBAL(RwUInt32, 0x38);
""")]
