"""Wave 47 (r3): fn_8045D3A8: the strip parameter (v32, degree 119, pushed at 27 in the second pass)
has to stay above K=29 one pass longer to be coloured first (retail r31): inline getters add
coalesced return values as neighbours."""
import itertools
SCORE = ["fn_8045D3A8"]
ANCH = "u32 fn_8045D3A8(TriStripList *strip,"
HLP = """static inline u16 TriStripLastIndex(TriStripList *strip) { return strip->indices[strip->numIndices - 1]; }
static inline TriStripEdge *TriStripNextEdge(TriStripNode *node, s32 index) { return node->edges[(index + 1) % 3]; }
static inline u16 TriStripOtherVertex(TriStripEdge *e, TriStripNode *node) { return (e->node[0] == node) ? e->vertIndex[1] : e->vertIndex[0]; }
static inline u16 TriStripBeforeLast(TriStripList *strip) { return strip->indices[strip->numIndices - 2]; }
static inline u32 TriStripCount(TriStripList *strip) { return strip->numIndices; }

"""
M = {
 "last": ("strip->indices[strip->numIndices - 1], vertex);", "TriStripLastIndex(strip), vertex);"),
 "next": ("nextEdge = node->edges[(index + 1) % 3];", "nextEdge = TriStripNextEdge(node, index);"),
 "vert": ("vertex = (nextEdge->node[0] == node) ? nextEdge->vertIndex[1] : nextEdge->vertIndex[0];", "vertex = TriStripOtherVertex(nextEdge, node);"),
 "b2": ("= strip->indices[strip->numIndices - 2];", "= TriStripBeforeLast(strip);"),
 "par": ("if (strip->numIndices & 1) {", "if (TriStripCount(strip) & 1) {"),
}
REPL = {}
for n in (1, 2, 3, 4, 5):
    for c in itertools.combinations(M, n):
        REPL["+".join(c)] = [(ANCH, HLP + ANCH)] + [M[k] for k in c]
