"""Wave 50 (R1): fn_8045D3A8 on the if/else vertex: the walk as an inline function expanded in a
wrapper (its parameters become an expansion's locals, numbered above the declared locals)."""
SCORE = ["fn_8045D3A8"]
OLDV = "        vertex = (nextEdge->node[0] == node) ? nextEdge->vertIndex[1] : nextEdge->vertIndex[0];\n"
IFV = "        if (nextEdge->node[0] == node) {\n            vertex = nextEdge->vertIndex[1];\n        } else {\n            vertex = nextEdge->vertIndex[0];\n        }\n"
HEAD = "u32 fn_8045D3A8(TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets,\n                RpBuildMeshTriangle *triangles, s32 trial) {\n"
TAIL = "    return count;\n}\n\n/* Builds the strips of one material's triangles into *strips"
NEWH = "static inline u32 TriStripWalk(TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets,\n                RpBuildMeshTriangle *triangles, s32 trial) {\n"
REPL = {
 "base": [(OLDV, IFV)],
 "wrap": [(OLDV, IFV), (HEAD, NEWH), (TAIL, "    return count;\n}\n\nu32 fn_8045D3A8(TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets,\n                RpBuildMeshTriangle *triangles, s32 trial) {\n    return TriStripWalk(strip, edge, buckets, triangles, trial);\n}\n\n/* Builds the strips of one material's triangles into *strips")],
}
