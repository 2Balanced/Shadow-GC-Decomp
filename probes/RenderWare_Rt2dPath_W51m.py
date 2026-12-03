"""Wave 51 (R2): fn_80476510 (lock) with the node array and count read by inline helpers."""
OLDD = """        RwSList *list;
        s32 count;
        Rt2dPathNode *nodes;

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
"""
ANCH = "/* Locks a path for editing"
HN1 = """static inline Rt2dPathNode *PathNodes(Rt2dPath *path) {
    Rt2dPathNode *nodes;

    if (path->numSegment == -1) {
        nodes = (Rt2dPathNode *)fn_8047DFAC(path->segments);
    } else {
        nodes = (Rt2dPathNode *)path->segments;
    }
    return nodes;
}

"""
HN2 = """static inline Rt2dPathNode *PathNodes(Rt2dPath *path) {
    if (path->numSegment == -1) {
        return (Rt2dPathNode *)fn_8047DFAC(path->segments);
    }
    return (Rt2dPathNode *)path->segments;
}

"""
HC1 = """static inline s32 PathCount(Rt2dPath *path) {
    s32 count = path->numSegment;

    if (count == -1) {
        count = fn_8047E03C(path->segments);
    }
    return count;
}

"""
HC2 = """static inline s32 PathCount(Rt2dPath *path) {
    if (path->numSegment == -1) {
        return fn_8047E03C(path->segments);
    }
    return path->numSegment;
}

"""
BODY_N = """            nodes = PathNodes(path);
"""
BODY_NO = """            if (path->numSegment == -1) {
                nodes = (Rt2dPathNode *)fn_8047DFAC(path->segments);
            } else {
                nodes = (Rt2dPathNode *)path->segments;
            }
"""
BODY_C = """            count = PathCount(path);
"""
BODY_CO = """            count = path->numSegment;
            if (count == -1) {
                count = fn_8047E03C(path->segments);
            }
"""
DECLS = {
 "lcn": "        RwSList *list;\n        s32 count;\n        Rt2dPathNode *nodes;\n",
 "lnc": "        RwSList *list;\n        Rt2dPathNode *nodes;\n        s32 count;\n",
 "cln": "        s32 count;\n        RwSList *list;\n        Rt2dPathNode *nodes;\n",
 "nlc": "        Rt2dPathNode *nodes;\n        RwSList *list;\n        s32 count;\n",
 "ncl": "        Rt2dPathNode *nodes;\n        s32 count;\n        RwSList *list;\n",
 "cnl": "        s32 count;\n        Rt2dPathNode *nodes;\n        RwSList *list;\n",
}
REPL = {}
for dk, d in DECLS.items():
    rest = "\n        list = fn_8047DC90(sizeof(Rt2dPathNode), 0x301A1);\n        if (list != 0) {\n"
    for hk, (hn, hc) in {"n1": (HN1, None), "n2": (HN2, None), "c1": (None, HC1), "c2": (None, HC2),
                         "n1c1": (HN1, HC1), "n2c2": (HN2, HC2), "n1c2": (HN1, HC2), "n2c1": (HN2, HC1)}.items():
        new = d + rest + (BODY_N if hn else BODY_NO) + (BODY_C if hc else BODY_CO)
        REPL[dk + "_" + hk] = [(OLDD, new), (ANCH, (hn or "") + (hc or "") + ANCH)]
SCORE = ["fn_80476510"]
PR = "#pragma inline_depth(3)\nRt2dPath *fn_80476510"
_R = {}
for k, v in REPL.items():
    for dep in (4, 5, 6):
        _R[k + "_d%d" % dep] = v + [(PR, PR.replace("(3)", "(%d)" % dep))]
REPL = _R
