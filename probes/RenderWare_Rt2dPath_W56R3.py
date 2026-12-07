"""Wave 56 (R3): fn_80476510 (Rt2dPathLock): the count (and the nodes) as one-expression inline
getters, so that they are coloured after every expansion's locals and parameters."""
SCORE = ["fn_80476510"]
A_DECL = "#pragma inline_depth(3)\nRt2dPath *fn_80476510(Rt2dPath *path) {"
NODES = """            if (path->numSegment == -1) {
                nodes = (Rt2dPathNode *)fn_8047DFAC(path->segments);
            } else {
                nodes = (Rt2dPathNode *)path->segments;
            }
"""
COUNT = """            count = path->numSegment;
            if (count == -1) {
                count = fn_8047E03C(path->segments);
            }
"""
GET_COUNT = """static inline s32 PathCount(Rt2dPath *path) {
    return (path->numSegment == -1) ? fn_8047E03C(path->segments) : path->numSegment;
}

"""
GET_NODES = """static inline Rt2dPathNode *PathNodes(Rt2dPath *path) {
    return (path->numSegment == -1) ? (Rt2dPathNode *)fn_8047DFAC(path->segments) : (Rt2dPathNode *)path->segments;
}

"""
REPL = {}
for d in (3, 4, 5, 6):
    P = "#pragma inline_depth(%d)\nRt2dPath *fn_80476510(Rt2dPath *path) {" % d
    REPL["count_d%d" % d] = [(A_DECL, GET_COUNT + P), (COUNT, "            count = PathCount(path);\n")]
    REPL["nodes_d%d" % d] = [(A_DECL, GET_NODES + P), (NODES, "            nodes = PathNodes(path);\n")]
    REPL["both_d%d" % d] = [(A_DECL, GET_NODES + GET_COUNT + P), (NODES, "            nodes = PathNodes(path);\n"),
                           (COUNT, "            count = PathCount(path);\n")]
REPL = {}
for d in (1, 2, 3, 4, 5, 8):
    P = "#pragma inline_depth(%d)\nRt2dPath *fn_80476510(Rt2dPath *path) {" % d
    REPL["base_d%d" % d] = [(A_DECL, P)]
REPL = {}
for prag in ("inline_max_size(2000)", "inline_max_total_size(30000)", "inline_max_size(10)", "inline_max_total_size(100)", "max_inline_depth(5)"):
    P = "#pragma %s\n#pragma inline_depth(3)\nRt2dPath *fn_80476510(Rt2dPath *path) {" % prag
    k = prag.replace("(", "_").replace(")", "")
    REPL["base_" + k] = [(A_DECL, P)]
    REPL["count_" + k] = [(A_DECL, GET_COUNT + P), (COUNT, "            count = PathCount(path);\n")]
REPL = {"count_tern": [(COUNT, "            count = (path->numSegment == -1) ? fn_8047E03C(path->segments) : path->numSegment;\n")]}
