"""Wave 51 (R1): fn_8045D3A8: copies of the vertex and the edge index through block temporaries
(each coalesced copy is a never-pushed neighbour of the strip; colsim wants two more)."""
import itertools
SCORE = ["fn_8045D3A8"]
V = "        if (nextEdge->node[0] == node) {\n            vertex = nextEdge->vertIndex[1];\n        } else {\n            vertex = nextEdge->vertIndex[0];\n        }\n"
VV = {
 "vt": "        {\n            u16 v;\n            if (nextEdge->node[0] == node) {\n                v = nextEdge->vertIndex[1];\n            } else {\n                v = nextEdge->vertIndex[0];\n            }\n            vertex = v;\n        }\n",
 "vt32": "        {\n            u32 v;\n            if (nextEdge->node[0] == node) {\n                v = nextEdge->vertIndex[1];\n            } else {\n                v = nextEdge->vertIndex[0];\n            }\n            vertex = v;\n        }\n",
 "vt2": "        if (nextEdge->node[0] == node) {\n            u16 v = nextEdge->vertIndex[1];\n            vertex = v;\n        } else {\n            u16 v = nextEdge->vertIndex[0];\n            vertex = v;\n        }\n",
}
X = "        if (edge == node->edges[0]) {\n            index = 0;\n        } else if (edge == node->edges[1]) {\n            index = 1;\n        } else if (edge == node->edges[2]) {\n            index = 2;\n        }\n        nextEdge = node->edges[(index + 1) % 3];\n"
XV = {
 "nx": "        if (edge == node->edges[0]) {\n            index = 0;\n        } else if (edge == node->edges[1]) {\n            index = 1;\n        } else if (edge == node->edges[2]) {\n            index = 2;\n        }\n        {\n            s32 next = (index + 1) % 3;\n            nextEdge = node->edges[next];\n        }\n",
}
REPL = {}
for k, v in VV.items():
    REPL[k] = [(V, v)]
    for k2, v2 in XV.items():
        REPL[k + "_" + k2] = [(V, v), (X, v2)]
for k2, v2 in XV.items():
    REPL[k2] = [(X, v2)]
