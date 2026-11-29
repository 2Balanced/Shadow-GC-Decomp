# Wave 42: Rt2dPathLock (fn_80476510): block placement of the declarations.
import itertools
SYMBOLS = {"fn_80476510": "Rt2dPath *fn_80476510(Rt2dPath *path) {"}
DECL = {"r": "Rt2dPath *result", "l": "RwSList *list", "n": "Rt2dPathNode *nodes", "c": "s32 count", "p": "void *copy"}
B = {}
def body(top, mid, inner):
    d = lambda ks, ind: "".join("%s%s;\n" % (ind, DECL[k]) for k in ks)
    return d(top, "    ") + """
    result = path;
    if (path != 0 && path->numSegment != -1) {
""" + d(mid, "        ") + """
        list = fn_8047DC90(sizeof(Rt2dPathNode), 0x301A1);
        if (list != 0) {
""" + d(inner, "            ") + """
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
for rest in itertools.permutations("ncp"):
    B["mid_l_in_" + "".join(rest)] = body("r", "l", rest)
    B["top_rl_in_" + "".join(rest)] = body("rl", "", rest)
    B["top_lr_in_" + "".join(rest)] = body("lr", "", rest)
    B["mid_l" + "".join(rest)] = body("r", "l" + "".join(rest), "")
BODIES = {"fn_80476510": B}
