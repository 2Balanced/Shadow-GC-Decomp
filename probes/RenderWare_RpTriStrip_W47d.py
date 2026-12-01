"""Wave 47 (r3): fn_8045D3A8: helpers whose result is a local with several definitions (coalesced,
never pushed: neighbours of the strip parameter to the end)."""
import itertools
SCORE = ["fn_8045D3A8"]
ANCH = "u32 fn_8045D3A8(TriStripList *strip,"
HLP = """static inline s32 TriStripEdgeIndex(TriStripNode *node, TriStripEdge *edge) {
    s32 index = -1;
    if (edge == node->edges[0]) {
        index = 0;
    } else if (edge == node->edges[1]) {
        index = 1;
    } else if (edge == node->edges[2]) {
        index = 2;
    }
    return index;
}

static inline u16 TriStripOtherVertex(TriStripEdge *e, TriStripNode *node) {
    u16 v;
    if (e->node[0] == node) {
        v = e->vertIndex[1];
    } else {
        v = e->vertIndex[0];
    }
    return v;
}

static inline TriStripNode *TriStripFreeNode(TriStripEdge *edge, s32 trial) {
    TriStripNode *node = NULL;
    if (trial < 4) {
        if (TRISTRIPFREE(edge->node[0], testUsed)) {
            node = edge->node[0];
        } else if (TRISTRIPFREE(edge->node[1], testUsed)) {
            node = edge->node[1];
        }
    } else {
        if (TRISTRIPFREE(edge->node[0], used)) {
            node = edge->node[0];
        } else if (TRISTRIPFREE(edge->node[1], used)) {
            node = edge->node[1];
        }
    }
    return node;
}

static inline TriStripEdge *TriStripAlternate(TriStripNode *node, TriStripEdge *previous, TriStripEdge *edge, TriStripEdge *alternate) {
    if (node->edges[0] != previous && node->edges[0] != edge) {
        alternate = node->edges[0];
    } else if (node->edges[1] != previous && node->edges[1] != edge) {
        alternate = node->edges[1];
    } else if (node->edges[2] != previous && node->edges[2] != edge) {
        alternate = node->edges[2];
    }
    return alternate;
}

"""
IDX_OLD = """        if (edge == node->edges[0]) {
            index = 0;
        } else if (edge == node->edges[1]) {
            index = 1;
        } else if (edge == node->edges[2]) {
            index = 2;
        }
"""
NODE_OLD = """        if (trial < 4) {
            if (TRISTRIPFREE(edge->node[0], testUsed)) {
                node = edge->node[0];
            } else if (TRISTRIPFREE(edge->node[1], testUsed)) {
                node = edge->node[1];
            }
        } else {
            if (TRISTRIPFREE(edge->node[0], used)) {
                node = edge->node[0];
            } else if (TRISTRIPFREE(edge->node[1], used)) {
                node = edge->node[1];
            }
        }
"""
ALT_OLD = """            if (node->edges[0] != previous && node->edges[0] != edge) {
                alternate = node->edges[0];
            } else if (node->edges[1] != previous && node->edges[1] != edge) {
                alternate = node->edges[1];
            } else if (node->edges[2] != previous && node->edges[2] != edge) {
                alternate = node->edges[2];
            }
"""
M = {
 "idx": (IDX_OLD, "        index = TriStripEdgeIndex(node, edge);\n"),
 "vert": ("        vertex = (nextEdge->node[0] == node) ? nextEdge->vertIndex[1] : nextEdge->vertIndex[0];\n", "        vertex = TriStripOtherVertex(nextEdge, node);\n"),
 "node": (NODE_OLD, "        node = TriStripFreeNode(edge, trial);\n"),
 "alt": (ALT_OLD, "            alternate = TriStripAlternate(node, previous, edge, alternate);\n"),
}
REPL = {}
for n in (1, 2, 3, 4):
    for c in itertools.combinations(M, n):
        REPL["_".join(c)] = [(ANCH, HLP + ANCH)] + [M[k] for k in c]
