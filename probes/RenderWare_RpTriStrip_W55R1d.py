"""Wave 55 (R1): fn_8045D3A8: the edge tests' parameters of another type (const, void *, u32), so
the expansion may keep a converted copy of the argument (a coalesced neighbour of the strip)."""
SCORE = ["fn_8045D3A8"]
NL = chr(10)
NAMES = ["TriStripEdgeFullTest", "TriStripEdgeFull", "TriStripEdgeOpenTest", "TriStripEdgeOpen", "TriStripDeadEndTest", "TriStripDeadEnd"]
def hdr(nm, ptype):
    return ("static inline s32 %s(TriStripEdge *edge) {" % nm, "static inline s32 %s(%s edge) {" % (nm, ptype))
REPL = {"base": []}
for tk, pt in (("c", "const TriStripEdge *"), ("cv", "TriStripEdge *const")):
    for grp, nms in (("full", NAMES[0:2]), ("open", NAMES[2:4]), ("dead", NAMES[4:6]), ("fd", NAMES[0:2] + NAMES[4:6]), ("all", NAMES)):
        REPL[tk + "_" + grp] = [hdr(n, pt) for n in nms]
