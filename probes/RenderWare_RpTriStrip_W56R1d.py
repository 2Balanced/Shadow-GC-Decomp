"""Wave 56 (R1): fn_8045D3A8, the W56R1c win (0 rows) in the file's own helpers: the open-edge
helpers keep the open flag and the result (usable) as two locals of one helper, and the caller
tests a ternary of the two (no `usable` local of its own)."""
SCORE = ["fn_8045D3A8"]
OLDH = """/* Whether a triangle across an edge is free. */
static inline s32 TriStripEdgeOpenTest(TriStripEdge *edge) {
    s32 open = FALSE;
    if (edge != NULL && TRISTRIPNUMFREE(edge, testUsed) != 0) {
        open = TRUE;
    }
    return open;
}

static inline s32 TriStripEdgeOpen(TriStripEdge *edge) {
    s32 open = FALSE;
    if (edge != NULL && TRISTRIPNUMFREE(edge, used) != 0) {
        open = TRUE;
    }
    return open;
}
"""
NEWH = """/* Whether a triangle across an edge is free. */
static inline s32 TriStripEdgeOpenTest(TriStripEdge *edge) {
    s32 usable = FALSE;
    s32 open = FALSE;
    if (edge != NULL && TRISTRIPNUMFREE(edge, testUsed) != 0) {
        open = TRUE;
    }
    if (open) {
        usable = TRUE;
    }
    return usable;
}

static inline s32 TriStripEdgeOpen(TriStripEdge *edge) {
    s32 usable = FALSE;
    s32 open = FALSE;
    if (edge != NULL && TRISTRIPNUMFREE(edge, used) != 0) {
        open = TRUE;
    }
    if (open) {
        usable = TRUE;
    }
    return usable;
}
"""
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
            if (usable) {
"""
NEW = "            if (trial < 4 ? TriStripEdgeOpenTest(alternate) : TriStripEdgeOpen(alternate)) {\n"
NEW2 = "            usable = trial < 4 ? TriStripEdgeOpenTest(alternate) : TriStripEdgeOpen(alternate);\n            if (usable) {\n"
DECL = "        s32 dead;\n        s32 usable;\n"
REPL = {
 "v1": [(OLDH, NEWH), (OLD, NEW), (DECL, "        s32 dead;\n")],
 "v2": [(OLDH, NEWH), (OLD, NEW2)],
}
