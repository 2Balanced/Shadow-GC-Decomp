# Wave 42: Rt2dPathLock (fn_80476510): every local declared at the top, 120 orders.
import itertools
SYMBOLS = {"fn_80476510": "Rt2dPath *fn_80476510(Rt2dPath *path) {"}
DECL = {"r": "Rt2dPath *result", "l": "RwSList *list", "n": "Rt2dPathNode *nodes", "c": "s32 count", "p": "void *copy"}
B = {}
for perm in itertools.permutations("rlncp"):
    decls = "".join("    %s;\n" % DECL[p] for p in perm)
    body = decls + """
    result = path;
    if (path != 0 && path->numSegment != -1) {
        list = fn_8047DC90(sizeof(Rt2dPathNode), 0x301A1);
        if (list != 0) {
            if (path->numSegment == -1) {
                nodes = (Rt2dPathNode *)fn_8047DFAC(path->segments);
            } else {
                nodes = (Rt2dPathNode *)path->segments;
            }
            count = path->numSegment;
            if (count == -1) {
                count = fn_8047E03C(path->segments);
            }
            if (count != 0) {
                copy = fn_8047DEA0(list, count, 0x301A1);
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
    B["t_" + "".join(perm)] = body
BODIES = {"fn_80476510": B}
