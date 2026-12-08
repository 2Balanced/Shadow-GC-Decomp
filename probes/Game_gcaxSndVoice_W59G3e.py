"""Wave 59 (agent G3): fn_8043C89C.  build/t/clq_fast.py (the stuck graph read as a clique of the 17
saved values, checked against colsim: it reproduces wave 58's '60 declaration orders' exactly)
says wave 57's two-copy chain (direct fn_8043B3DC call) plus ONE coalesced copy that neighbours
all saved values but region gives retail's push order when region is declared after node,
layers and regions (10 orders, e.g. node, layers, regions, region, table, first, layerCount, i,
regionCount, j).  Candidates for that copy: a common subexpression of &regions[j] (the call's
argument against region's own definition), region as an inline's result, a copy at the latch."""
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"


def v(s):
    return s.replace("\n", NL)


STEP = v("                    next = NextNode(list, node);\n")
DECL = v("    GcaxRegion *region;\n    GcaxProgramBank *table;\n    GcaxListNode *node;\n    GcaxLayer *layers;\n"
         "    GcaxRegion *regions;\n    u8 *first;\n")
CALLR = v("&layers[i], table, region, key,\n")
RDEF = v("                region = &regions[j];\n")
INL = v("static inline GcaxListNode *NextNode(GcaxListNode **list, GcaxListNode *node) {\n"
        "    return fn_8043B3DC(list, node);\n}\n")
for s in (STEP, DECL, CALLR, RDEF, INL):
    assert SRC.count(s) == 1, s
DIRECT = [(STEP, v("                    next = fn_8043B3DC(list, node);\n"))]


def decl(*order):
    t = {"region": "GcaxRegion *", "table": "GcaxProgramBank *", "node": "GcaxListNode *", "layers": "GcaxLayer *",
         "regions": "GcaxRegion *", "first": "u8 *"}
    return [(DECL, v("".join("    %s%s;\n" % (t[n], n) for n in order)))]


ORD1 = decl("node", "layers", "regions", "region", "table", "first")
ORD0 = []
RAT = v("static inline GcaxRegion *RegionAt(GcaxRegion *regions, int j) {\n    return &regions[j];\n}\n")
SHAPES = {
    "plain": [],
    "callreg": [(CALLR, v("&layers[i], table, &regions[j], key,\n"))],
    "regionat": [(INL, INL + RAT), (RDEF, v("                region = RegionAt(regions, j);\n"))],
    "regionadd": [(RDEF, v("                region = regions + j;\n"))],
}
REPL = {}
for bn, b in (("d", DIRECT), ("n", [])):
    for on, o in (("o0", ORD0), ("o1", ORD1)):
        for sn, s in SHAPES.items():
            REPL["%s_%s_%s" % (bn, on, sn)] = b + o + s
