# Wave 42: Rt2dPathLock (fn_80476510): the second inlined level's saved registers.
SYMBOLS = {"fn_80476510": "Rt2dPath *fn_80476510(Rt2dPath *path) {"}
HELPERS = """static Rt2dPathNode *PathNodes(Rt2dPath *path) {
    Rt2dPathNode *nodes;

    if (path->numSegment == -1) {
        nodes = (Rt2dPathNode *)fn_8047DFAC(path->segments);
    } else {
        nodes = (Rt2dPathNode *)path->segments;
    }
    return nodes;
}

static s32 PathCount(Rt2dPath *path) {
    s32 count = path->numSegment;

    if (count == -1) {
        count = fn_8047E03C(path->segments);
    }
    return count;
}

"""
ANCH = "/* Locks a path for editing:"
B = {}
B["base"] = """    Rt2dPath *result = path;

    if (path != 0 && path->numSegment != -1) {
        RwSList *list = fn_8047DC90(sizeof(Rt2dPathNode), 0x301A1);
        Rt2dPathNode *nodes;
        s32 count;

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
B["helpers"] = B["base"].replace("""            if (path->numSegment == -1) {
                nodes = (Rt2dPathNode *)fn_8047DFAC(path->segments);
            } else {
                nodes = (Rt2dPathNode *)path->segments;
            }
            count = path->numSegment;
            if (count == -1) {
                count = fn_8047E03C(path->segments);
            }
""", """            nodes = PathNodes(path);
            count = PathCount(path);
""")
B["helpers_decl"] = B["helpers"].replace("""        Rt2dPathNode *nodes;
        s32 count;

        if (list != 0) {
            nodes = PathNodes(path);
            count = PathCount(path);
""", """
        if (list != 0) {
            Rt2dPathNode *nodes = PathNodes(path);
            s32 count = PathCount(path);
""")
B["helpers_inline_use"] = B["base"].replace("""            if (path->numSegment == -1) {
                nodes = (Rt2dPathNode *)fn_8047DFAC(path->segments);
            } else {
                nodes = (Rt2dPathNode *)path->segments;
            }
            count = path->numSegment;
            if (count == -1) {
                count = fn_8047E03C(path->segments);
            }
            if (count != 0) {""", """            nodes = PathNodes(path);
            count = PathCount(path);
            if (count != 0) {""").replace("""        Rt2dPathNode *nodes;
        s32 count;
""", """        s32 count;
        Rt2dPathNode *nodes;
""")
B["copy_first"] = B["base"].replace("""            path->numSegment = -1;
            path->segments = list;
            fn_80476510(path->next);""", """            path->segments = list;
            path->numSegment = -1;
            fn_80476510(path->next);""")
B["next_local"] = B["base"].replace("""            fn_80476510(path->next);""", """            {
                Rt2dPath *next = path->next;

                fn_80476510(next);
            }""")
B["nested"] = """    Rt2dPath *result = path;

    if (path != 0) {
        if (path->numSegment != -1) {
            RwSList *list = fn_8047DC90(sizeof(Rt2dPathNode), 0x301A1);

            if (list != 0) {
                Rt2dPathNode *nodes;
                s32 count;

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
    }
    return result;
"""
B["nested_helpers"] = B["nested"].replace("""                Rt2dPathNode *nodes;
                s32 count;

                if (path->numSegment == -1) {
                    nodes = (Rt2dPathNode *)fn_8047DFAC(path->segments);
                } else {
                    nodes = (Rt2dPathNode *)path->segments;
                }
                count = path->numSegment;
                if (count == -1) {
                    count = fn_8047E03C(path->segments);
                }
""", """                Rt2dPathNode *nodes = PathNodes(path);
                s32 count = PathCount(path);
""")
B["ternary"] = B["base"].replace("""            if (path->numSegment == -1) {
                nodes = (Rt2dPathNode *)fn_8047DFAC(path->segments);
            } else {
                nodes = (Rt2dPathNode *)path->segments;
            }
            count = path->numSegment;
            if (count == -1) {
                count = fn_8047E03C(path->segments);
            }
""", """            nodes = (path->numSegment == -1) ? (Rt2dPathNode *)fn_8047DFAC(path->segments) : (Rt2dPathNode *)path->segments;
            count = (path->numSegment == -1) ? fn_8047E03C(path->segments) : path->numSegment;
""")
BODIES = {"fn_80476510": B}
XTRA = {"fn_80476510": HELPERS}
