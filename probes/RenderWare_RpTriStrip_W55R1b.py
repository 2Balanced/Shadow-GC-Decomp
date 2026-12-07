"""Wave 55 (R1): fn_8045D3A8: the strip needs two more neighbours that stay counted (colsim). An
inline that writes a parameter whose argument dies at the call gets a copy that coalesces back:
a stale neighbour of everything live there (wave 54, C4). Written parameters in the nested
dead-end/full tests (the outer inline's parameter dies at the inner call), the open tests, and the
edge lookup's first vertex (a load that dies at the call)."""
SCORE = ["fn_8045D3A8"]
NL = chr(10)
DECL = {"TriStripEdgeFullTest": "full = TRUE", "TriStripEdgeFull": "full = TRUE", "TriStripEdgeOpenTest": "open = FALSE",
        "TriStripEdgeOpen": "open = FALSE", "TriStripDeadEndTest": "dead = TRUE", "TriStripDeadEnd": "dead = TRUE"}
def body(name, param, typ):
    head = "static inline s32 %s(TriStripEdge *edge) {" % name + NL + "    s32 %s;" % DECL[name] + NL
    return head, head + "    edge = (%s)edge;" % typ + NL
FULLT = body("TriStripEdgeFullTest", "edge", "TriStripEdge *")
FULL = body("TriStripEdgeFull", "edge", "TriStripEdge *")
OPENT = body("TriStripEdgeOpenTest", "edge", "TriStripEdge *")
OPEN = body("TriStripEdgeOpen", "edge", "TriStripEdge *")
DEADT = body("TriStripDeadEndTest", "edge", "TriStripEdge *")
DEAD = body("TriStripDeadEnd", "edge", "TriStripEdge *")
NE_H = "static inline TriStripEdge *TriStripNodeEdge(TriStripNode *node, u16 first, u16 second) {" + NL
NE1 = (NE_H, NE_H + "    first = (u16)first;" + NL)
NE2 = (NE_H, NE_H + "    second = (u16)second;" + NL)
NE3 = (NE_H, NE_H + "    node = (TriStripNode *)node;" + NL)
OPTS = {"ft": FULLT, "f": FULL, "ot": OPENT, "o": OPEN, "dt": DEADT, "d": DEAD, "n1": NE1, "n2": NE2, "n3": NE3}
REPL = {"base": []}
import itertools
keys = list(OPTS)
for k in (1, 2):
    for combo in itertools.combinations(keys, k):
        REPL["_".join(combo)] = [OPTS[c] for c in combo]
REPL["ft_f_ot_o"] = [FULLT, FULL, OPENT, OPEN]
REPL["dt_d_ft_f"] = [DEADT, DEAD, FULLT, FULL]
WF = {"v": "    edge = (TriStripEdge *)(void *)edge;" + NL,
      "u": "    edge = (TriStripEdge *)(u32)edge;" + NL,
      "c": "    if (edge == NULL) edge = NULL;" + NL,
      "p": "    edge += 0;" + NL}
REPL2 = {}
for wk, w in WF.items():
    for nm in ("TriStripEdgeFullTest", "TriStripEdgeFull", "TriStripDeadEndTest", "TriStripDeadEnd", "TriStripEdgeOpenTest", "TriStripEdgeOpen"):
        head = "static inline s32 %s(TriStripEdge *edge) {" % nm + NL + "    s32 %s;" % DECL[nm] + NL
        REPL2.setdefault(wk + "_all", []).append((head, head + w))
    for grp, nms in (("full", ("TriStripEdgeFullTest", "TriStripEdgeFull")), ("dead", ("TriStripDeadEndTest", "TriStripDeadEnd")), ("open", ("TriStripEdgeOpenTest", "TriStripEdgeOpen"))):
        for nm in nms:
            head = "static inline s32 %s(TriStripEdge *edge) {" % nm + NL + "    s32 %s;" % DECL[nm] + NL
            REPL2.setdefault(wk + "_" + grp, []).append((head, head + w))
REPL = dict(base=[], **REPL2)
_src = open(__import__("os").path.join(__import__("os").path.dirname(__file__), "..", "src", "RenderWare", "RpTriStrip.c"), encoding="utf-8").read()
def inl(nm):
    a = _src.index("static inline s32 %s(TriStripEdge *edge) {" % nm)
    b = _src.index("}" + NL, a) + 2
    return _src[a:b]
RV = {"TriStripEdgeFullTest": "full", "TriStripEdgeFull": "full", "TriStripEdgeOpenTest": "open",
      "TriStripEdgeOpen": "open", "TriStripDeadEndTest": "dead", "TriStripDeadEnd": "dead"}
ENDW = {"e": "    edge = NULL;" + NL, "g": "    edge = (TriStripEdge *)%s;" + NL, "h": "    edge++;" + NL}
REPL3 = {}
for wk, w in ENDW.items():
    for grp, nms in (("all", tuple(RV)), ("full", ("TriStripEdgeFullTest", "TriStripEdgeFull")), ("dead", ("TriStripDeadEndTest", "TriStripDeadEnd")), ("open", ("TriStripEdgeOpenTest", "TriStripEdgeOpen"))):
        for nm in nms:
            t = inl(nm)
            ret = "    return %s;" % RV[nm] + NL
            ww = w % RV[nm] if "%s" in w else w
            REPL3.setdefault(wk + "_" + grp, []).append((t, t.replace(ret, ww + ret)))
REPL = dict(base=[], **REPL3)
for k in list(REPL3):
    REPL[k + "_da"] = REPL3[k] + [("u32 fn_8045D3A8(TriStripList *strip,", "#pragma opt_dead_assignments off" + NL + "u32 fn_8045D3A8(TriStripList *strip,"),
                                   ("/* Builds the strips of one material", "#pragma opt_dead_assignments reset" + NL + "/* Builds the strips of one material")]
CALLS = {"fi": ("    if (!TriStripEdgeFullTest(edge)) {", "    if (!TriStripEdgeFullTest(%s)) {"),
         "f": ("    if (!TriStripEdgeFull(edge)) {", "    if (!TriStripEdgeFull(%s)) {"),
         "dt": ("            dead = TriStripDeadEndTest(edge);", "            dead = TriStripDeadEndTest(%s);"),
         "d": ("            dead = TriStripDeadEnd(edge);", "            dead = TriStripDeadEnd(%s);"),
         "ot": ("                if (TriStripEdgeOpenTest(alternate)) {", "                if (TriStripEdgeOpenTest(%s)) {"),
         "o": ("                if (TriStripEdgeOpen(alternate)) {", "                if (TriStripEdgeOpen(%s)) {")}
ARGF = {"c": "(TriStripEdge *)%s", "v": "(TriStripEdge *)(void *)%s", "a": "*&%s", "m": "(%s + 0)", "q": "&%s[0]"}
REPL4 = {}
for ak, af in ARGF.items():
    for grp in (("fi", "f"), ("dt", "d"), ("ot", "o"), ("fi", "f", "dt", "d"), ("fi", "f", "dt", "d", "ot", "o")):
        nm = ak + "_" + "".join(grp)
        lst = []
        for g in grp:
            old, new = CALLS[g]
            var = "alternate" if g in ("ot", "o") else "edge"
            lst.append((old, new % (af % var)))
        REPL4[nm] = lst
REPL = dict(base=[], **REPL4)
