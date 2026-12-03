import itertools
SCORE = ["fn_803F7E74"]
LIM_OLD = """    lim = hn->xA68;
    if (lim == -1) {
        lim = hn->x02C;
    }
    if (hn->x02C < lim) {
        lim = hn->x02C;
    }"""
LIM_NEW = """    lim = hn->xA68;
    m = hn->x02C;
    if (lim == -1) {
        lim = m;
    }
    if (m < lim) {
        lim = m;
    }"""
TAIL_OLD = """    if (n < lim) {
        return 0;
    }
    if (SfdMpvInFull(hn) != 0) {
        return 1;
    }
    return 0;
}"""
TAIL_NEW = """    if (n >= lim) {
        if (SfdMpvInFull(hn) != 0) {
            return 1;
        }
    }
    return 0;
}"""
DONE_OLD = """    if (fn_803F8F58(hn) == 0) {
        return 0;
    }
    if (n == 0) {
        return 1;
    }
    if (hn->x058 == 1 && n == 1 && hn->x968 > hn->x96C) {
        return 1;
    }
    return 0;"""
DONE_NEW = """    if (fn_803F8F58(hn) != 0) {
        if (n == 0) {
            return 1;
        }
        if (hn->x058 == 1 && n == 1 && hn->x968 > hn->x96C) {
            return 1;
        }
    }
    return 0;"""
DECL_OLD = """    s32 a;
    s32 b;
    s32 c;
    s32 more;
    void *sj;
    s32 x;
    s32 y;
"""
DECL_NEW = """    s32 c;
    s32 b;
    s32 more;
    s32 a;
    s32 y;
    s32 x;
    void *sj;
"""
OF = """static inline s32 SfdMpvOutFull(SfdMpvHn *hn) {
    s32 lim;
    s32 n;
"""
ch = {
    "L": [(OF, OF + "    s32 m;\n"), (LIM_OLD, LIM_NEW)],
    "T": [(TAIL_OLD, TAIL_NEW)],
    "D": [(DONE_OLD, DONE_NEW)],
    "S": [(DECL_OLD, DECL_NEW)],
}
REPL = {}
for r in range(1, 5):
    for combo in itertools.combinations("LTDS", r):
        REPL["".join(combo)] = sum((ch[c] for c in combo), [])
