"""Wave 50 (R1): fn_8045D3A8 on the if/else vertex (W50d, register order only left): inline
getters (W47c) and TriStripNodeEdge's parameter types, for two more neighbours of the strip."""
import itertools
SCORE = ["fn_8045D3A8"]
ANCH = "u32 fn_8045D3A8(TriStripList *strip,"
HLP = """static inline u16 TriStripLastIndex(TriStripList *strip) { return strip->indices[strip->numIndices - 1]; }
static inline TriStripEdge *TriStripNextEdge(TriStripNode *node, s32 index) { return node->edges[(index + 1) % 3]; }
static inline u16 TriStripBeforeLast(TriStripList *strip) { return strip->indices[strip->numIndices - 2]; }
static inline u32 TriStripCount(TriStripList *strip) { return strip->numIndices; }

"""
OLDV = "        vertex = (nextEdge->node[0] == node) ? nextEdge->vertIndex[1] : nextEdge->vertIndex[0];\n"
IFV = "        if (nextEdge->node[0] == node) {\n            vertex = nextEdge->vertIndex[1];\n        } else {\n            vertex = nextEdge->vertIndex[0];\n        }\n"
M = {
 "last": ("strip->indices[strip->numIndices - 1], vertex);", "TriStripLastIndex(strip), vertex);"),
 "next": ("nextEdge = node->edges[(index + 1) % 3];", "nextEdge = TriStripNextEdge(node, index);"),
 "b2": ("= strip->indices[strip->numIndices - 2];", "= TriStripBeforeLast(strip);"),
 "par": ("if (strip->numIndices & 1) {", "if (TriStripCount(strip) & 1) {"),
}
SIG = "static inline TriStripEdge *TriStripNodeEdge(TriStripNode *node, u16 first, u16 second) {"
TYPES = {"u16": SIG, "u32": SIG.replace("u16 first, u16 second", "u32 first, u32 second"),
         "int": SIG.replace("u16 first, u16 second", "int first, int second"),
         "s32": SIG.replace("u16 first, u16 second", "s32 first, s32 second"),
         "u16u32": SIG.replace("u16 first, u16 second", "u16 first, u32 second"),
         "u32u16": SIG.replace("u16 first, u16 second", "u32 first, u16 second")}
REPL = {}
keys = list(M)
for n in range(len(keys) + 1):
    for combo in itertools.combinations(keys, n):
        for tn, t in TYPES.items():
            r = [(OLDV, IFV), (ANCH, HLP + ANCH), (SIG, t)] + [M[k] for k in combo]
            REPL["_".join(combo) + "__" + tn] = r
