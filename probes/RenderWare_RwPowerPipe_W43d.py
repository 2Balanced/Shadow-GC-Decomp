"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock), declarations with the inner block hoisted."""
import itertools
SCORE = ["fn_8049C1E0"]
NL = "\n"
HEAD = "    if (pipeline != NULL && pipeline->locked) {" + NL + "        if (pipeline->numNodes != 0) {" + NL
OLD = HEAD + """            RwUInt32 numOutputs = 0;
            RwBool failed = 0;
            RwUInt32 numInited = 0;
            RwUInt32 numClusters;
            RwUInt32 max;
            RwUInt32 lockSize;
            RwUInt32 tempSize;
            RwUInt32 blockSize;
            RwUInt32 size;
            RwInt32 i;
"""
INNER_OLD = """            {
                RwUInt32 *outputs;
                RwUInt32 *packed;
                RwDlTopSortData *sortSrc;
                RwDlTopSortData *sortDst;
                max = RW_PIPE_GLOBAL(RwUInt32, 0x38);
"""
INNER_NEW = """            {
                max = RW_PIPE_GLOBAL(RwUInt32, 0x38);
"""
D = {
    "o": "RwUInt32 numOutputs = 0;", "f": "RwBool failed = 0;", "n": "RwUInt32 numInited = 0;",
    "c": "RwUInt32 numClusters;", "m": "RwUInt32 max;", "l": "RwUInt32 lockSize;",
    "t": "RwUInt32 tempSize;", "b": "RwUInt32 blockSize;", "s": "RwUInt32 size;", "i": "RwInt32 i;",
    "O": "RwUInt32 *outputs;", "P": "RwUInt32 *packed;", "S": "RwDlTopSortData *sortSrc;",
    "D": "RwDlTopSortData *sortDst;",
}
ORDERS = [
    "ofncmltbsiOPSD", "ofnOPSDcmltbsi", "ofniOPSDcmltbs", "ofnicmltbsOPSD", "ofnsiDSOPcmltb",
    "ofnsDiSOPcmltb", "iofncmltbsOPSD", "ofnicmltbsDSPO", "ofnisDSOPcmltb", "ofnsicmltbDSOP",
    "OPSDofncmltbsi", "ofnDSOPicmltbs", "ofniDSOPcmltbs", "ofnsiOSDPcmltb", "ofnisOPSDcmltb",
]
REPL = {}
for order in ORDERS:
    body = HEAD + "".join("            %s%s" % (D[c], NL) for c in order)
    REPL["h_" + order] = [(OLD, body), (INNER_OLD, INNER_NEW)]
