"""Wave 56 (R3): fn_80476510: where a nested-block count is numbered in the expansions."""
SYMBOLS = {"fn_80476510": "Rt2dPath *fn_80476510(Rt2dPath *path) {"}
HEAD = """
    Rt2dPath *result = path;

    if (path != 0 && path->numSegment != -1) {
        RwSList *list;
        Rt2dPathNode *nodes;

        list = fn_8047DC90(sizeof(Rt2dPathNode), 0x301A1);
        if (list != 0) {
            if (path->numSegment == -1) {
                nodes = (Rt2dPathNode *)fn_8047DFAC(path->segments);
            } else {
                nodes = (Rt2dPathNode *)path->segments;
            }
"""
INNER = """                s32 count = path->numSegment;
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
"""
TAIL = """            path->numSegment = -1;
            path->segments = list;
            fn_80476510(path->next);
        } else {
            result = 0;
        }
    }
    return result;
"""
BODIES = {"fn_80476510": {
    "blk": HEAD + "            {\n" + INNER + "            }\n" + TAIL,
}}
I2 = INNER.replace("""                s32 count = path->numSegment;
                if (count == -1) {
                    count = fn_8047E03C(path->segments);
                }
""", "                s32 count = (path->numSegment == -1) ? fn_8047E03C(path->segments) : path->numSegment;\n")
I3 = INNER.replace("""                s32 count = path->numSegment;
                if (count == -1) {
                    count = fn_8047E03C(path->segments);
                }
""", "                s32 count;\n                if ((count = path->numSegment) == -1) {\n                    count = fn_8047E03C(path->segments);\n                }\n")
BODIES["fn_80476510"]["tern_init"] = HEAD + "            {\n" + I2 + "            }\n" + TAIL
BODIES["fn_80476510"]["assign_cond"] = HEAD + "            {\n" + I3 + "            }\n" + TAIL
del BODIES["fn_80476510"]["blk"]
