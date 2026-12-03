import itertools
SCORE = ["fn_803F42F4"]
OLD = """    pos = fn_803D7038(si.c1.data, si.c1.len, mask);
    if (pos != NULL) {
        fn_803D7224(pos);
    } else if (si.c2.len == 0) {
        pos = NULL;
    } else {
        n1 = (si.c1.len < 3) ? si.c1.len : 3;
        n2 = (si.c2.len < 3) ? si.c2.len : 3;
        memcpy(tmp, si.c1.data + si.c1.len - n1, n1);
        memcpy(tmp + n1, si.c2.data, n2);
        lim = n1 + n2 - 3;
        p = tmp;
        for (i = 0; i < lim; i++, p++) {
            if (fn_803D7224(p) & mask) {
                pos = si.c1.data + si.c1.len - n1 + i;
                goto found;
            }
        }
        pos = fn_803D7038(si.c2.data, si.c2.len, mask);
        if (pos != NULL) {
            fn_803D7224(pos);
        } else {
            pos = NULL;
        }
    }
found:
"""
ANCH = "s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {\n"
def inl(loop, decl):
    return "static inline u8 *SfdMpvFindX(SfdSjInfo *si, u32 mask) {\n" + decl + """    pos = fn_803D7038(si->c1.data, si->c1.len, mask);
    if (pos != NULL) {
        fn_803D7224(pos);
    } else if (si->c2.len == 0) {
        pos = NULL;
    } else {
        n1 = (si->c1.len < 3) ? si->c1.len : 3;
        n2 = (si->c2.len < 3) ? si->c2.len : 3;
        memcpy(tmp, si->c1.data + si->c1.len - n1, n1);
        memcpy(tmp + n1, si->c2.data, n2);
        lim = n1 + n2 - 3;
""" + loop + """                return si->c1.data + si->c1.len - n1 + i;
            }
        }
        pos = fn_803D7038(si->c2.data, si->c2.len, mask);
        if (pos != NULL) {
            fn_803D7224(pos);
        } else {
            pos = NULL;
        }
    }
    return pos;
}

"""
LOOPS = {
    "p": """        p = tmp;
        for (i = 0; i < lim; i++, p++) {
            if (fn_803D7224(p) & mask) {
""",
    "i": """        for (i = 0; i < lim; i++) {
            if (fn_803D7224(&tmp[i]) & mask) {
""",
}
D = ["u8 tmp[8];", "u8 *pos;", "s32 n1;", "s32 n2;", "s32 lim;", "u8 *p;", "s32 i;"]
REPL = {}
for ln, l in LOOPS.items():
    for k, order in enumerate([D, D[::-1], ["s32 i;", "u8 *p;", "s32 lim;", "s32 n2;", "s32 n1;", "u8 *pos;", "u8 tmp[8];"][::-1]]):
        decl = "".join("    %s\n" % x for x in order)
        REPL["%s%d" % (ln, k)] = [(ANCH, inl(l, decl) + ANCH), (OLD, "    pos = SfdMpvFindX(&si, mask);\n")]
