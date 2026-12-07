"""Wave 56 (R1): fn_8045D3A8. Retail's turn test copies usable's zero into the open flag and the
first free flag (`li r9,0; mr r8,r9; mr r6,r9`), as the dead-end test copies the outer helper's
TRUE: so `usable` would be an inline's local too. The whole turn test (both trial branches) as one
helper tested directly by the caller's if, or a ternary of two helpers as the condition."""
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
T1 = """/* Whether the walk can turn onto an edge: something free across it. */
static inline s32 TriStripTurn(TriStripEdge *edge, s32 trial) {
    s32 usable;
    if (trial < 4) {
        usable = FALSE;
        if (TriStripEdgeOpenTest(edge)) {
            usable = TRUE;
        }
    } else {
        usable = FALSE;
        if (TriStripEdgeOpen(edge)) {
            usable = TRUE;
        }
    }
    return usable;
}

"""
T2 = T1.replace("    s32 usable;\n", "    s32 usable = FALSE;\n").replace("        usable = FALSE;\n", "")
T3 = T1.replace("s32 trial)", "s32 trial, TriStripNode *unused)")
H = """/* Whether the walk can turn onto an edge: something free across it. */
static inline s32 TriStripTurnTest(TriStripEdge *edge) {
    s32 usable = FALSE;
    if (TriStripEdgeOpenTest(edge)) {
        usable = TRUE;
    }
    return usable;
}

static inline s32 TriStripTurnUsed(TriStripEdge *edge) {
    s32 usable = FALSE;
    if (TriStripEdgeOpen(edge)) {
        usable = TRUE;
    }
    return usable;
}

"""
NEW1 = "            if (TriStripTurn(alternate, trial)) {\n"
NEW3 = "            if (trial < 4 ? TriStripTurnTest(alternate) : TriStripTurnUsed(alternate)) {\n"
NEW4 = "            usable = trial < 4 ? TriStripTurnTest(alternate) : TriStripTurnUsed(alternate);\n            if (usable) {\n"
NEW5 = "            usable = TriStripTurn(alternate, trial);\n            if (usable) {\n"
REPL = {
 "t1": [(ANCH, T1 + ANCH), (OLD, NEW1)],
 "t2": [(ANCH, T2 + ANCH), (OLD, NEW1)],
 "t3": [(ANCH, H + ANCH), (OLD, NEW3)],
 "t4": [(ANCH, H + ANCH), (OLD, NEW4)],
 "t5": [(ANCH, T1 + ANCH), (OLD, NEW5)],
}
