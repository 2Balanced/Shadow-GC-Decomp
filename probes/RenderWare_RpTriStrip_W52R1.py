"""Wave 52 (R1), RpTriStrip fn_8045D3A8: the strip needs two more neighbours (colsim); the
strip's appends through inline helpers that take the strip (coalesced copies), some writing to
their parameters."""
SCORE = ["fn_8045D3A8"]
A1 = "/* Walks from an edge across free triangles,"
H = {
 "h1": "static inline void TriStripAppend(TriStripList *strip, u16 vertex) {\n    strip->indices[strip->numIndices] = vertex;\n    strip->numIndices++;\n}\n\n",
 "h2": "static inline void TriStripAppend(TriStripList *list, u16 vertex) {\n    TriStripList *s = list;\n    s->indices[s->numIndices] = vertex;\n    s->numIndices++;\n}\n\n",
 "h3": "static inline void TriStripAppend(TriStripList *strip, u16 vertex) {\n    strip->indices[strip->numIndices++] = vertex;\n}\n\n",
}
E1 = "                    strip->indices[strip->numIndices] = vertex;\n                    edge = NULL;\n                    strip->numIndices++;\n"
E2 = "                    strip->indices[strip->numIndices] = strip->indices[strip->numIndices - 2];\n                    edge = alternate;\n                    strip->numIndices++;\n                    strip->indices[strip->numIndices] = vertex;\n                    strip->numIndices++;\n"
E3 = "                strip->indices[strip->numIndices] = vertex;\n                edge = NULL;\n                strip->numIndices++;\n"
E4 = "            strip->indices[strip->numIndices] = vertex;\n            strip->numIndices++;\n"
def subs(which):
    r = []
    if 1 in which: r.append((E1, "                    TriStripAppend(strip, vertex);\n                    edge = NULL;\n"))
    if 2 in which: r.append((E2, "                    TriStripAppend(strip, strip->indices[strip->numIndices - 2]);\n                    edge = alternate;\n                    TriStripAppend(strip, vertex);\n"))
    if 3 in which: r.append((E3, "                TriStripAppend(strip, vertex);\n                edge = NULL;\n"))
    if 4 in which: r.append((E4, "            TriStripAppend(strip, vertex);\n"))
    return r
SETS = {"all": (1, 2, 3, 4), "e4": (4,), "e34": (3, 4), "e2": (2,), "e1234n2": (1, 3, 4)}
REPL = {}
for hk, h in H.items():
    for sk, s in SETS.items():
        REPL[hk + "_" + sk] = [(A1, h + A1)] + subs(s)
