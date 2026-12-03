"""Wave 50 (R1): fn_8045D3A8: the vertex as a declared local assigned in an if/else (colsim: the
ternary's temporary must be numbered among the locals), with the strip's last index in a block
local (one neighbour more for the strip, wave 49)."""
SCORE = ["fn_8045D3A8"]
OLDV = "        vertex = (nextEdge->node[0] == node) ? nextEdge->vertIndex[1] : nextEdge->vertIndex[0];\n"
IFV = "        if (nextEdge->node[0] == node) {\n            vertex = nextEdge->vertIndex[1];\n        } else {\n            vertex = nextEdge->vertIndex[0];\n        }\n"
IFV2 = "        if (nextEdge->node[0] != node) {\n            vertex = nextEdge->vertIndex[0];\n        } else {\n            vertex = nextEdge->vertIndex[1];\n        }\n"
OLDE = "        edge = TriStripNodeEdge(node, strip->indices[strip->numIndices - 1], vertex);\n"
LAST = "        {\n            u16 last = strip->indices[strip->numIndices - 1];\n            edge = TriStripNodeEdge(node, last, vertex);\n        }\n"
REPL = {}
for vn, v in (("old", OLDV), ("if", IFV), ("if2", IFV2)):
    for en, e in (("old", OLDE), ("last", LAST)):
        REPL[vn + "_" + en] = [(OLDV, v), (OLDE, e)]
