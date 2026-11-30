"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock), declarations of the saved locals."""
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
D = {"o": "RwUInt32 numOutputs", "f": "RwBool failed", "n": "RwUInt32 numInited"}
V = {"o": "numOutputs", "f": "failed", "n": "numInited"}
REST = """            RwUInt32 numClusters;
            RwUInt32 max;
            RwUInt32 lockSize;
            RwUInt32 tempSize;
            RwUInt32 blockSize;
            RwUInt32 size;
            RwInt32 i;
"""
REPL = {}
for perm in itertools.permutations("ofn"):
    name = "".join(perm)
    body = HEAD + "".join("            %s = 0;%s" % (D[c], NL) for c in perm) + REST
    REPL["in_" + name] = [(OLD, body)]
    for aperm in ("ofn", "nfo"):
        top = "".join("    %s;%s" % (D[c], NL) for c in perm)
        body = top + HEAD + REST + "".join("            %s = 0;%s" % (V[c], NL) for c in aperm)
        REPL["top_" + name + "_" + aperm] = [(OLD, body)]
for perm in itertools.permutations("fn"):
    name = "".join(perm)
    body = "    RwUInt32 numOutputs;" + NL + HEAD + "".join("            %s = 0;%s" % (D[c], NL) for c in perm) + REST + "            numOutputs = 0;" + NL
    REPL["otop_" + name] = [(OLD, body)]
    body = "    RwUInt32 numOutputs = 0;" + NL + HEAD + "".join("            %s = 0;%s" % (D[c], NL) for c in perm) + REST
    REPL["otopi_" + name] = [(OLD, body)]
