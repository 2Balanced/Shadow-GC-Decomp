"""Wave 56 (R1): fn_8045D3A8, the turn test as two nested helpers like the dead-end test (retail
copies usable's zero into the open flag and the first free flag: `li r9,0; mr r8,r9; mr r6,r9`,
the copied zero of one expansion chain), with usable assigned from the outer helper."""
NL = chr(10)
SCORE = ["fn_8045D3A8"]
OLD = """            if (trial < 4) {
                usable = FALSE;
                if (TriStripEdgeOpenTest(alternate)) {
                    usable = TRUE;
                }
            } else {
                usable = FALSE;
                if (TriStripEdgeOpen(alternate)) {
                    usable = TRUE;
                }
            }
"""
ANCH = "/* Walks from an edge across free triangles"
H = """/* Whether the walk can turn onto an edge: something free across it. */
static inline s32 TriStripTurnTest(TriStripEdge *edge) {
    s32 usable = FALSE;
    if (TriStripEdgeOpenTest(edge)) {
        usable = TRUE;
    }
    return usable;
}

static inline s32 TriStripTurn(TriStripEdge *edge) {
    s32 usable = FALSE;
    if (TriStripEdgeOpen(edge)) {
        usable = TRUE;
    }
    return usable;
}

"""
H2 = H.replace("    s32 usable = FALSE;\n    if (TriStripEdgeOpenTest(edge)) {\n        usable = TRUE;\n    }\n    return usable;",
               "    s32 usable = FALSE;\n    if (TriStripEdgeOpenTest(edge) != FALSE) {\n        usable = TRUE;\n    }\n    return usable;")
H3 = H.replace("s32 usable = FALSE;\n    if (TriStripEdgeOpenTest(edge)) {\n        usable = TRUE;\n    }", "s32 usable = TRUE;\n    if (!TriStripEdgeOpenTest(edge)) {\n        usable = FALSE;\n    }").replace("s32 usable = FALSE;\n    if (TriStripEdgeOpen(edge)) {\n        usable = TRUE;\n    }", "s32 usable = TRUE;\n    if (!TriStripEdgeOpen(edge)) {\n        usable = FALSE;\n    }")
NEW = """            if (trial < 4) {
                usable = TriStripTurnTest(alternate);
            } else {
                usable = TriStripTurn(alternate);
            }
"""
REPL = {
 "n2": [(ANCH, H + ANCH), (OLD, NEW)],
 "n2b": [(ANCH, H2 + ANCH), (OLD, NEW)],
 "n2c": [(ANCH, H3 + ANCH), (OLD, NEW)],
}
