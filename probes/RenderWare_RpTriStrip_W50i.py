"""Wave 50 (R1): fn_8045D3A8 on the if/else vertex: the strip's last index in locals of several
types and places (wave 49: a block-local u16 gives the strip one neighbour more)."""
SCORE = ["fn_8045D3A8"]
OLDV = "        vertex = (nextEdge->node[0] == node) ? nextEdge->vertIndex[1] : nextEdge->vertIndex[0];\n"
IFV = "        if (nextEdge->node[0] == node) {\n            vertex = nextEdge->vertIndex[1];\n        } else {\n            vertex = nextEdge->vertIndex[0];\n        }\n"
OLDE = "        edge = TriStripNodeEdge(node, strip->indices[strip->numIndices - 1], vertex);\n"
DECL = "        s32 usable;\n"
REPL = {}
for t in ("u16", "u32", "s32", "int", "RwUInt16"):
    REPL["blk_" + t] = [(OLDV, IFV), (OLDE, "        {\n            %s last = strip->indices[strip->numIndices - 1];\n            edge = TriStripNodeEdge(node, last, vertex);\n        }\n" % t)]
    REPL["top_" + t] = [(OLDV, IFV), (DECL, DECL + "        %s last;\n" % t), (OLDE, "        last = strip->indices[strip->numIndices - 1];\n        edge = TriStripNodeEdge(node, last, vertex);\n")]
    REPL["first_" + t] = [(OLDV, IFV), ("        TriStripNode *node = NULL;\n", "        %s last;\n        TriStripNode *node = NULL;\n" % t), (OLDE, "        last = strip->indices[strip->numIndices - 1];\n        edge = TriStripNodeEdge(node, last, vertex);\n")]
REPL["ptr"] = [(OLDV, IFV), (OLDE, "        {\n            u16 *indices = strip->indices;\n            edge = TriStripNodeEdge(node, indices[strip->numIndices - 1], vertex);\n        }\n")]
REPL["num"] = [(OLDV, IFV), (OLDE, "        {\n            u32 n = strip->numIndices;\n            edge = TriStripNodeEdge(node, strip->indices[n - 1], vertex);\n        }\n")]
REPL["prevfirst"] = [(OLDV, IFV), ("        previous = edge;\n", ""), ("        nextEdge = node->edges[(index + 1) % 3];\n", "        previous = edge;\n        nextEdge = node->edges[(index + 1) % 3];\n")]
