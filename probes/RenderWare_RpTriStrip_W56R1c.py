"""Wave 56 (R1): fn_8045D3A8 after W56R1b t3/t4 (18 rows: every saved register right, the turn
test's usable and open flags swapped, r8/r9). The helpers' locals are numbered breadth-first and
in reverse creation order, so the inner helper's open flag is numbered below the outer usable and
coloured after it; retail colours the open flag first. Both flags as locals of one helper, the
open flag declared first (a higher index) but set after usable (so it still copies its zero)."""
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
            if (usable) {
"""
ANCH = "/* Walks from an edge across free triangles"
U1 = """/* Whether the walk can turn onto an edge: something free across it. */
static inline s32 TriStripTurnTest(TriStripEdge *edge) {
    s32 open;
    s32 usable = FALSE;
    open = FALSE;
    if (edge != NULL && TRISTRIPNUMFREE(edge, testUsed) != 0) {
        open = TRUE;
    }
    if (open) {
        usable = TRUE;
    }
    return usable;
}

static inline s32 TriStripTurnUsed(TriStripEdge *edge) {
    s32 open;
    s32 usable = FALSE;
    open = FALSE;
    if (edge != NULL && TRISTRIPNUMFREE(edge, used) != 0) {
        open = TRUE;
    }
    if (open) {
        usable = TRUE;
    }
    return usable;
}

"""
U2 = U1.replace("    s32 open;\n    s32 usable = FALSE;\n    open = FALSE;\n", "    s32 open;\n    s32 usable;\n    usable = FALSE;\n    open = FALSE;\n")
U3 = U1.replace("    s32 open;\n    s32 usable = FALSE;\n    open = FALSE;\n", "    s32 usable = FALSE;\n    s32 open = FALSE;\n")
NEW4 = "            usable = trial < 4 ? TriStripTurnTest(alternate) : TriStripTurnUsed(alternate);\n            if (usable) {\n"
NEW3 = "            if (trial < 4 ? TriStripTurnTest(alternate) : TriStripTurnUsed(alternate)) {\n"
NEWI = """            if (trial < 4) {
                usable = TriStripTurnTest(alternate);
            } else {
                usable = TriStripTurnUsed(alternate);
            }
            if (usable) {
"""
REPL = {
 "u1": [(ANCH, U1 + ANCH), (OLD, NEW4)],
 "u1c": [(ANCH, U1 + ANCH), (OLD, NEW3)],
 "u1i": [(ANCH, U1 + ANCH), (OLD, NEWI)],
 "u2": [(ANCH, U2 + ANCH), (OLD, NEW4)],
 "u3": [(ANCH, U3 + ANCH), (OLD, NEW4)],
}
