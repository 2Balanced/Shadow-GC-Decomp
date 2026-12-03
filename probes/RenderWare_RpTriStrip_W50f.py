"""Wave 50 (R1): fn_8045D3A8 on the if/else vertex: inline helpers with several returns (each a
coalesced result copy, a neighbour of the strip; colsim wants two more)."""
import itertools
SCORE = ["fn_8045D3A8"]
ANCH = "u32 fn_8045D3A8(TriStripList *strip,"
HLP = """static inline u16 TriStripOtherVertex(TriStripEdge *e, TriStripNode *node) {
    if (e->node[0] == node) {
        return e->vertIndex[1];
    }
    return e->vertIndex[0];
}
static inline s32 TriStripEdgeIndex(TriStripNode *node, TriStripEdge *edge) {
    if (edge == node->edges[0]) {
        return 0;
    }
    if (edge == node->edges[1]) {
        return 1;
    }
    if (edge == node->edges[2]) {
        return 2;
    }
    return -1;
}
static inline TriStripEdge *TriStripThirdEdge(TriStripNode *node, TriStripEdge *previous, TriStripEdge *edge, TriStripEdge *alternate) {
    if (node->edges[0] != previous && node->edges[0] != edge) {
        return node->edges[0];
    }
    if (node->edges[1] != previous && node->edges[1] != edge) {
        return node->edges[1];
    }
    if (node->edges[2] != previous && node->edges[2] != edge) {
        return node->edges[2];
    }
    return alternate;
}
static inline TriStripNode *TriStripFreeNodeTest(TriStripEdge *edge) {
    if (TRISTRIPFREE(edge->node[0], testUsed)) {
        return edge->node[0];
    }
    if (TRISTRIPFREE(edge->node[1], testUsed)) {
        return edge->node[1];
    }
    return NULL;
}
static inline TriStripNode *TriStripFreeNode(TriStripEdge *edge) {
    if (TRISTRIPFREE(edge->node[0], used)) {
        return edge->node[0];
    }
    if (TRISTRIPFREE(edge->node[1], used)) {
        return edge->node[1];
    }
    return NULL;
}

"""
OLDV = "        vertex = (nextEdge->node[0] == node) ? nextEdge->vertIndex[1] : nextEdge->vertIndex[0];\n"
IFV = "        if (nextEdge->node[0] == node) {\n            vertex = nextEdge->vertIndex[1];\n        } else {\n            vertex = nextEdge->vertIndex[0];\n        }\n"
HV = "        vertex = TriStripOtherVertex(nextEdge, node);\n"
OLDI = """        if (edge == node->edges[0]) {
            index = 0;
        } else if (edge == node->edges[1]) {
            index = 1;
        } else if (edge == node->edges[2]) {
            index = 2;
        }
"""
HI = "        index = TriStripEdgeIndex(node, edge);\n"
OLDA = """            if (node->edges[0] != previous && node->edges[0] != edge) {
                alternate = node->edges[0];
            } else if (node->edges[1] != previous && node->edges[1] != edge) {
                alternate = node->edges[1];
            } else if (node->edges[2] != previous && node->edges[2] != edge) {
                alternate = node->edges[2];
            }
"""
HA = "            alternate = TriStripThirdEdge(node, previous, edge, alternate);\n"
OLDN = """        if (trial < 4) {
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
HN = """        if (trial < 4) {
            node = TriStripFreeNodeTest(edge);
        } else {
            node = TriStripFreeNode(edge);
        }
"""
REPL = {}
for v in ("if", "h"):
    for combo in itertools.product((0, 1), repeat=3):
        r = [(ANCH, HLP + ANCH), (OLDV, IFV if v == "if" else HV)]
        if combo[0]: r.append((OLDI, HI))
        if combo[1]: r.append((OLDA, HA))
        if combo[2]: r.append((OLDN, HN))
        REPL["v%s_i%d_a%d_n%d" % ((v,) + combo)] = r
