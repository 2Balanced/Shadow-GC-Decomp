"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock): order of the size set-up statements."""
import itertools
SCORE = ["fn_8049C1E0"]
OLD = """            numClusters = fn_8049B9A4(pipeline);
            max = RW_PIPE_GLOBAL(RwUInt32, 0x38);
            tempSize = pipeline->numNodes * sizeof(RwDlPipelineNode);
            lockSize = max * sizeof(RwDlPipelineNode) + max * 32 * sizeof(RwUInt32) +
                       max * sizeof(RwDlTopSortData);
"""
ST = {
    "c": "            numClusters = fn_8049B9A4(pipeline);\n",
    "m": "            max = RW_PIPE_GLOBAL(RwUInt32, 0x38);\n",
    "t": "            tempSize = pipeline->numNodes * sizeof(RwDlPipelineNode);\n",
    "l": "            lockSize = max * sizeof(RwDlPipelineNode) + max * 32 * sizeof(RwUInt32) +\n                       max * sizeof(RwDlTopSortData);\n",
}
REPL = {}
for perm in itertools.permutations("cmtl"):
    p = "".join(perm)
    if p.index("m") > p.index("l"):
        continue
    REPL["o_" + p] = [(OLD, "".join(ST[c] for c in perm))]
# lockSize written with the global itself
REPL["lg"] = [(OLD, OLD.replace("max * sizeof(RwDlPipelineNode) + max * 32", "RW_PIPE_GLOBAL(RwUInt32, 0x38) * sizeof(RwDlPipelineNode) + RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32"))]
