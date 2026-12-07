"""Wave 55 (R1): fn_8045D3A8: the full tests' parameter written with a value the code computes
anyway (the free count), so the expansion keeps its own copy of the edge without new code."""
SCORE = ["fn_8045D3A8"]
NL = chr(10)
def full(nm, flag, form):
    old = ("static inline s32 %s(TriStripEdge *edge) {" % nm + NL + "    s32 full = TRUE;" + NL +
           "    if (edge != NULL && TRISTRIPNUMFREE(edge, %s) != 0) {" % flag + NL)
    if form == "a":
        new = ("static inline s32 %s(TriStripEdge *edge) {" % nm + NL + "    s32 full = TRUE;" + NL +
               "    if (edge != NULL && (edge = (TriStripEdge *)TRISTRIPNUMFREE(edge, %s)) != 0) {" % flag + NL)
    elif form == "b":
        new = ("static inline s32 %s(TriStripEdge *edge) {" % nm + NL + "    s32 full = TRUE;" + NL +
               "    if (edge != NULL && (edge = (TriStripEdge *)TRISTRIPNUMFREE(edge, %s)) != NULL) {" % flag + NL)
    return (old, new)
REPL = {"base": []}
for f in "ab":
    REPL["t_" + f] = [full("TriStripEdgeFullTest", "testUsed", f)]
    REPL["n_" + f] = [full("TriStripEdgeFull", "used", f)]
    REPL["tn_" + f] = [full("TriStripEdgeFullTest", "testUsed", f), full("TriStripEdgeFull", "used", f)]
