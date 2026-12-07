"""Wave 55 (R1): fn_8045D3A8: two more coalesced (never pushed) neighbours of the strip: W55R1b's
c_all (`if (edge == NULL) edge = NULL;` in the edge tests) gives every retail register through two
coalesced copies of the dead-end tests' parameters, but adds code. Code-free copies: an inner
test's result kept in a local of the dead-end inline, the open tests' results kept in the caller."""
SCORE = ["fn_8045D3A8"]
NL = chr(10)
def dead(nm, inner, form):
    old = ("static inline s32 %s(TriStripEdge *edge) {" % nm + NL + "    s32 dead = TRUE;" + NL +
           "    if (!%s(edge)) {" % inner + NL + "        dead = FALSE;" + NL + "    }" + NL + "    return dead;" + NL + "}")
    if form == "a":
        new = ("static inline s32 %s(TriStripEdge *edge) {" % nm + NL + "    s32 dead = TRUE;" + NL +
               "    s32 full = %s(edge);" % inner + NL +
               "    if (!full) {" + NL + "        dead = FALSE;" + NL + "    }" + NL + "    return dead;" + NL + "}")
    elif form == "b":
        new = ("static inline s32 %s(TriStripEdge *edge) {" % nm + NL + "    s32 full = %s(edge);" % inner + NL +
               "    s32 dead = TRUE;" + NL +
               "    if (!full) {" + NL + "        dead = FALSE;" + NL + "    }" + NL + "    return dead;" + NL + "}")
    elif form == "c":
        new = ("static inline s32 %s(TriStripEdge *edge) {" % nm + NL + "    s32 dead = TRUE;" + NL +
               "    s32 full;" + NL + "    full = %s(edge);" % inner + NL +
               "    if (!full) {" + NL + "        dead = FALSE;" + NL + "    }" + NL + "    return dead;" + NL + "}")
    elif form == "d":
        new = ("static inline s32 %s(TriStripEdge *edge) {" % nm + NL + "    s32 dead;" + NL +
               "    dead = TRUE;" + NL +
               "    if (!%s(edge)) {" % inner + NL + "        dead = FALSE;" + NL + "    }" + NL + "    return dead;" + NL + "}")
    return (old, new)
USE_T = ("                usable = FALSE;" + NL + "                if (TriStripEdgeOpenTest(alternate)) {" + NL)
USE_N = ("                usable = FALSE;" + NL + "                if (TriStripEdgeOpen(alternate)) {" + NL)
def use(old, fn):
    return (old, "                s32 open = %s(alternate);" % fn + NL + "                usable = FALSE;" + NL + "                if (open) {" + NL)
REPL = {"base": []}
for f in "abcd":
    REPL["dt_" + f] = [dead("TriStripDeadEndTest", "TriStripEdgeFullTest", f)]
    REPL["d_" + f] = [dead("TriStripDeadEnd", "TriStripEdgeFull", f)]
    REPL["both_" + f] = [dead("TriStripDeadEndTest", "TriStripEdgeFullTest", f), dead("TriStripDeadEnd", "TriStripEdgeFull", f)]
REPL["use"] = [use(USE_T, "TriStripEdgeOpenTest"), use(USE_N, "TriStripEdgeOpen")]
for f in "abc":
    REPL["use_both_" + f] = REPL["use"] + REPL["both_" + f]
