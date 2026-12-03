import itertools
SCORE = ["fn_803F42F4"]
LOOP_OLD = """        p = tmp;
        for (i = 0; i < lim; i++, p++) {
            if (fn_803D7224(p) & mask) {"""
LOOPS = {
    "Li": """        for (i = 0; i < lim; i++) {
            if (fn_803D7224(&tmp[i]) & mask) {""",
    "Lim": """        for (i = 0; i < lim; i++) {
            if (mask & fn_803D7224(&tmp[i])) {""",
}
SK_OLD = """        skip = si.c1.len + si.c2.len - 3;
        skip = (skip > 0) ? skip : 0;"""
SKS = {
    "Sa": """        n1 = (si.c2.len - 3) + si.c1.len;
        skip = (n1 > 0) ? n1 : 0;""",
    "Sb": """        n1 = si.c1.len + (si.c2.len - 3);
        skip = (n1 > 0) ? n1 : 0;""",
    "Sc": """        skip = SfdMpvPos0X(si.c1.len + (si.c2.len - 3));""",
    "Sd": """        n1 = si.c1.len + (si.c2.len - 3);
        skip = SfdMpvPos0X(n1);""",
    "Se": """        skip = SfdMpvPos0X((si.c2.len - 3) + si.c1.len);""",
    "Sf": """        n1 = si.c1.len + (si.c2.len - 3);
        skip = (n1 <= 0) ? 0 : n1;""",
}
ANCH = "s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {\n"
INL = """static inline s32 SfdMpvPos0X(s32 n) {
    return (n > 0) ? n : 0;
}

"""
REPL = {}
for (ln, l), (sn, s) in itertools.product(LOOPS.items(), SKS.items()):
    REPL[ln + sn] = [(ANCH, INL + ANCH), (LOOP_OLD, l), (SK_OLD, s)]
