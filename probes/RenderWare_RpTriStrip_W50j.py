"""Wave 50 (R1): fn_8045D3A8: copies through block temporaries (coalesced copies are neighbours
of the strip that are never pushed; colsim wants two more)."""
import itertools
SCORE = ["fn_8045D3A8"]
E = "        edge = TriStripNodeEdge(node, strip->indices[strip->numIndices - 1], vertex);\n"
PV = "        previous = edge;\n"
NE = "        nextEdge = node->edges[(index + 1) % 3];\n"
M = {
 "found": (E, "        {\n            TriStripEdge *found = TriStripNodeEdge(node, strip->indices[strip->numIndices - 1], vertex);\n            edge = found;\n        }\n"),
 "prevt": (PV, "        {\n            TriStripEdge *here = edge;\n            previous = here;\n        }\n"),
 "next": (NE, "        {\n            TriStripEdge *e = node->edges[(index + 1) % 3];\n            nextEdge = e;\n        }\n"),
 "strip": (E, "        {\n            TriStripList *s = strip;\n            edge = TriStripNodeEdge(node, s->indices[s->numIndices - 1], vertex);\n        }\n"),
}
REPL = {}
keys = list(M)
for n in range(1, 3):
    for combo in itertools.combinations(keys, n):
        if "found" in combo and "strip" in combo: continue
        REPL["_".join(combo)] = [M[k] for k in combo]
