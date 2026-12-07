"""Wave 54 (R1): fn_8045D3A8 (79 rows): colsim again offers the strip renumbered above the /3
constant (v87.5..160.5) or two more neighbours of the strip; `last` (W50d) gives one. Coalesced
inline results as the second: the vertex, the edge index and the node chosen by inlines."""
SCORE = ["fn_8045D3A8"]
ANCH = "/* Walks from an edge across free triangles,"
LAST0 = "        edge = TriStripNodeEdge(node, strip->indices[strip->numIndices - 1], vertex);\n"
LAST = "        {\n            u16 last = strip->indices[strip->numIndices - 1];\n            edge = TriStripNodeEdge(node, last, vertex);\n        }\n"
VX0 = """        if (nextEdge->node[0] == node) {
            vertex = nextEdge->vertIndex[1];
        } else {
            vertex = nextEdge->vertIndex[0];
        }
"""
VXI = ("static inline u16 TriStripFarVertex(TriStripEdge *e, TriStripNode *n) {\n    u16 v;\n"
       "    if (e->node[0] == n) {\n        v = e->vertIndex[1];\n    } else {\n        v = e->vertIndex[0];\n    }\n    return v;\n}\n\n")
IX0 = """        if (edge == node->edges[0]) {
            index = 0;
        } else if (edge == node->edges[1]) {
            index = 1;
        } else if (edge == node->edges[2]) {
            index = 2;
        }
"""
IXI = ("static inline s32 TriStripEdgeIndex(TriStripNode *n, TriStripEdge *e) {\n    s32 k = -1;\n"
       "    if (e == n->edges[0]) {\n        k = 0;\n    } else if (e == n->edges[1]) {\n        k = 1;\n"
       "    } else if (e == n->edges[2]) {\n        k = 2;\n    }\n    return k;\n}\n\n")
NX0 = "        nextEdge = node->edges[(index + 1) % 3];\n"
NXI = "static inline TriStripEdge *TriStripNextEdge(TriStripNode *n, s32 k) {\n    return n->edges[(k + 1) % 3];\n}\n\n"
R = {
 "vx": [(ANCH, VXI + ANCH), (VX0, "        vertex = TriStripFarVertex(nextEdge, node);\n")],
 "ix": [(ANCH, IXI + ANCH), (IX0, "        index = TriStripEdgeIndex(node, edge);\n")],
 "nx": [(ANCH, NXI + ANCH), (NX0, "        nextEdge = TriStripNextEdge(node, index);\n")],
}
REPL = {}
import itertools
for n in (1, 2, 3):
    for combo in itertools.combinations(sorted(R), n):
        for withlast in (0, 1):
            nm = "_".join(combo) + ("_last" if withlast else "")
            ch = []
            for c in combo:
                ch += R[c]
            # the anchors stack: apply inlines one by one
            if withlast:
                ch.append((LAST0, LAST))
            REPL[nm] = ch
