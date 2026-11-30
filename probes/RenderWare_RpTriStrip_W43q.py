r'''RenderWare/RpTriStrip.c (wave 43): fn_8045D3A8 (the strip walk) with every local at the top, in
several orders, with and without the lifetime pass (retail keeps the strip in r31, above the
hoisted division constant, where GC/2.7 puts the parameter last).'''
H0 = '''u32 fn_8045D3A8(TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets,
                RpBuildMeshTriangle *triangles, s32 trial) {
    u32 count = 0;
    TriStripEdge *alternate = NULL;
    while (edge != NULL) {
        TriStripNode *node = NULL;
        s32 index = -1;
        TriStripEdge *previous;
        TriStripEdge *nextEdge;
        u16 vertex;
        s32 dead;
        s32 usable;
'''
E0 = "    return count;\n}\n\n/* Builds the strips"
D = {
    "c": "    u32 count;\n", "a": "    TriStripEdge *alternate;\n", "n": "    TriStripNode *node;\n",
    "i": "    s32 index;\n", "p": "    TriStripEdge *previous;\n", "x": "    TriStripEdge *nextEdge;\n",
    "v": "    u16 vertex;\n", "d": "    s32 dead;\n", "u": "    s32 usable;\n",
    "s": "    TriStripList *strip;\n",
}


def head(order):
    local = "s" in order
    sig = "TriStripList *stripArg" if local else "TriStripList *strip"
    s = ("u32 fn_8045D3A8(%s, TriStripEdge *edge, TriStripNode **buckets,\n"
         "                RpBuildMeshTriangle *triangles, s32 trial) {\n") % sig
    s += "".join(D[k] for k in order)
    if local:
        s += "    strip = stripArg;\n"
    s += "    count = 0;\n    alternate = NULL;\n    while (edge != NULL) {\n        node = NULL;\n        index = -1;\n"
    return s


PR = {"none": ("", ""), "life": ("#pragma opt_lifetimes off\n", "#pragma opt_lifetimes reset\n"),
      "cse": ("#pragma opt_common_subs off\n", "#pragma opt_common_subs reset\n")}
REPL = {}
for pn, (pre, post) in PR.items():
    for order in ("caniuxpvd", "scaniuxpvd", "caniuxpvds", "acniuxpvd", "naciuxpvd"):
        pairs = [(H0, pre + head(order))]
        if post:
            pairs.append((E0, "    return count;\n}\n" + post + "\n/* Builds the strips"))
        REPL["%s_%s" % (pn, order)] = pairs
SCORE = ["fn_8045D3A8"]
