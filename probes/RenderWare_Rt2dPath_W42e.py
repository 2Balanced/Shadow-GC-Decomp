# Wave 42: Rt2dPathLock (fn_80476510): node/count spellings x declaration orders.
import itertools
SYMBOLS = {"fn_80476510": "Rt2dPath *fn_80476510(Rt2dPath *path) {"}
NODES = {
    "ni": """            if (path->numSegment == -1) {
                nodes = (Rt2dPathNode *)fn_8047DFAC(path->segments);
            } else {
                nodes = (Rt2dPathNode *)path->segments;
            }
""",
    "nt": """            nodes = (path->numSegment == -1) ? (Rt2dPathNode *)fn_8047DFAC(path->segments) : (Rt2dPathNode *)path->segments;
""",
}
COUNT = {
    "ci": """            count = path->numSegment;
            if (count == -1) {
                count = fn_8047E03C(path->segments);
            }
""",
    "ct": """            count = (path->numSegment == -1) ? fn_8047E03C(path->segments) : path->numSegment;
""",
    "ct2": """            count = (path->numSegment != -1) ? path->numSegment : fn_8047E03C(path->segments);
""",
}
DECL = {"l": "RwSList *list", "n": "Rt2dPathNode *nodes", "c": "s32 count"}
B = {}
for nk, nv in NODES.items():
    for ck, cv in COUNT.items():
        for perm in itertools.permutations("lnc"):
            decls = "".join("        %s;\n" % DECL[p] for p in perm)
            body = """    Rt2dPath *result = path;

    if (path != 0 && path->numSegment != -1) {
""" + decls + """
        list = fn_8047DC90(sizeof(Rt2dPathNode), 0x301A1);
        if (list != 0) {
""" + nv + cv + """            if (count != 0) {
                void *copy = fn_8047DEA0(list, count, 0x301A1);

                if (copy != 0) {
                    memcpy(copy, nodes, count * sizeof(Rt2dPathNode));
                }
                RWSRCGLOBAL(rwfree)(nodes);
            }
            path->numSegment = -1;
            path->segments = list;
            fn_80476510(path->next);
        } else {
            result = 0;
        }
    }
    return result;
"""
            B["%s_%s_%s" % (nk, ck, "".join(perm))] = body
BODIES = {"fn_80476510": B}
