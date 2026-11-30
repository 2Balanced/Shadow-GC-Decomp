r'''RenderWare/RpTriStrip.c (wave 43): fn_8045D3A8 (the strip walk): where the "next edge" (the
`% 3`) and the third vertex are computed, against the strip's register (retail r31).'''
OLD = '''        if (edge == node->edges[0]) {
            index = 0;
        } else if (edge == node->edges[1]) {
            index = 1;
        } else if (edge == node->edges[2]) {
            index = 2;
        }
        nextEdge = node->edges[(index + 1) % 3];
        vertex = (nextEdge->node[0] == node) ? nextEdge->vertIndex[1] : nextEdge->vertIndex[0];
'''
HELP = '''static inline TriStripEdge *TriStripNextEdge(TriStripNode *node, s32 index) {
    return node->edges[(index + 1) % 3];
}

static inline u16 TriStripThirdVertex(TriStripNode *node, TriStripEdge *edge) {
    s32 index = -1;
    TriStripEdge *nextEdge;
    if (edge == node->edges[0]) {
        index = 0;
    } else if (edge == node->edges[1]) {
        index = 1;
    } else if (edge == node->edges[2]) {
        index = 2;
    }
    nextEdge = node->edges[(index + 1) % 3];
    return (nextEdge->node[0] == node) ? nextEdge->vertIndex[1] : nextEdge->vertIndex[0];
}

'''
ANCH = "/* Walks from an edge across free triangles"
REPL = {
    "next_inline": [(ANCH, HELP + ANCH), (OLD, OLD.replace("nextEdge = node->edges[(index + 1) % 3];", "nextEdge = TriStripNextEdge(node, index);"))],
    "third_inline": [(ANCH, HELP + ANCH), (OLD, "        vertex = TriStripThirdVertex(node, edge);\n"),
                     ("        TriStripNode *node = NULL;\n        s32 index = -1;\n", "        TriStripNode *node = NULL;\n")],
}
SCORE = ["fn_8045D3A8"]
