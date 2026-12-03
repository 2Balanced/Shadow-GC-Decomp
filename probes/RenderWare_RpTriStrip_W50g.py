"""Wave 50 (R1): fn_8045D3A8 on the if/else vertex: the free tests as inline functions (their
parameter copies may be coalesced neighbours of the strip)."""
import itertools
SCORE = ["fn_8045D3A8"]
ANCH = "/* Whether no triangle across an edge is free, in the strip being tried (Test) or for good. */"
HLP = """static inline s32 TriStripFreeTest(TriStripNode *node) {
    return node != NULL && node->testUsed == 0;
}
static inline s32 TriStripFree(TriStripNode *node) {
    return node != NULL && node->used == 0;
}
static inline s32 TriStripNumFreeTest(TriStripEdge *edge) {
    return TriStripFreeTest(edge->node[0]) + TriStripFreeTest(edge->node[1]);
}
static inline s32 TriStripNumFree(TriStripEdge *edge) {
    return TriStripFree(edge->node[0]) + TriStripFree(edge->node[1]);
}
static inline s32 TriStripNumFreeTestM(TriStripEdge *edge) {
    return TRISTRIPNUMFREE(edge, testUsed);
}
static inline s32 TriStripNumFreeM(TriStripEdge *edge) {
    return TRISTRIPNUMFREE(edge, used);
}

"""
OLDV = "        vertex = (nextEdge->node[0] == node) ? nextEdge->vertIndex[1] : nextEdge->vertIndex[0];\n"
IFV = "        if (nextEdge->node[0] == node) {\n            vertex = nextEdge->vertIndex[1];\n        } else {\n            vertex = nextEdge->vertIndex[0];\n        }\n"
SEL = [("            if (TRISTRIPFREE(edge->node[0], testUsed)) {", "            if (TriStripFreeTest(edge->node[0])) {"),
       ("            } else if (TRISTRIPFREE(edge->node[1], testUsed)) {", "            } else if (TriStripFreeTest(edge->node[1])) {"),
       ("            if (TRISTRIPFREE(edge->node[0], used)) {", "            if (TriStripFree(edge->node[0])) {"),
       ("            } else if (TRISTRIPFREE(edge->node[1], used)) {", "            } else if (TriStripFree(edge->node[1])) {")]
FULLT = "    if (edge != NULL && TRISTRIPNUMFREE(edge, testUsed) != 0) {\n        full = FALSE;"
FULL = "    if (edge != NULL && TRISTRIPNUMFREE(edge, used) != 0) {\n        full = FALSE;"
OPENT = "    if (edge != NULL && TRISTRIPNUMFREE(edge, testUsed) != 0) {\n        open = TRUE;"
OPEN = "    if (edge != NULL && TRISTRIPNUMFREE(edge, used) != 0) {\n        open = TRUE;"
def sub(s, f): return s.replace("TRISTRIPNUMFREE(edge, testUsed)", f + "Test" + ("M" if f.endswith("M") else "") + "(edge)").replace("TRISTRIPNUMFREE(edge, used)", f + "(edge)")
REPL = {}
for sel in (0, 1):
    for full in ("", "TriStripNumFree", "TriStripNumFreeM"):
        for opn in ("", "TriStripNumFree", "TriStripNumFreeM"):
            r = [(ANCH, HLP + ANCH), (OLDV, IFV)]
            if sel: r += SEL
            def nm(f, t):
                return (f + "Test(edge)") if (f and t) else (f + "(edge)")
            if full:
                r += [(FULLT, FULLT.replace("TRISTRIPNUMFREE(edge, testUsed)", ("TriStripNumFreeTestM" if full.endswith("M") else "TriStripNumFreeTest") + "(edge)")),
                      (FULL, FULL.replace("TRISTRIPNUMFREE(edge, used)", full + "(edge)"))]
            if opn:
                r += [(OPENT, OPENT.replace("TRISTRIPNUMFREE(edge, testUsed)", ("TriStripNumFreeTestM" if opn.endswith("M") else "TriStripNumFreeTest") + "(edge)")),
                      (OPEN, OPEN.replace("TRISTRIPNUMFREE(edge, used)", opn + "(edge)"))]
            REPL["s%d_f%s_o%s" % (sel, full[-1:] or "0", opn[-1:] or "0")] = r
