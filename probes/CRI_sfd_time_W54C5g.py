import itertools
SCORE = ["fn_803FC224"]
D0 = """s32 fn_803FC224(SfdHn *hn, s32 n, s32 v) {
    s32 i;
    SfdHn *h;

    if (hn == NULL) {
        for (i = 0; i < 8; i++) {
            h = lbl_805CABA8.hn[i];
"""
REPL = {"base": []}
for perm in itertools.permutations(["    s32 i;\n", "    SfdHn *h;\n", "    SfdHn **pp;\n"]):
    nm = "".join(x.strip()[-2] for x in perm)
    REPL["w_" + nm] = [(D0, "s32 fn_803FC224(SfdHn *hn, s32 n, s32 v) {\n" + "".join(perm) + """
    if (hn == NULL) {
        pp = lbl_805CABA8.hn;
        for (i = 0; i < 8; i++, pp++) {
            h = *pp;
""")]
    REPL["x_" + nm] = [(D0, "s32 fn_803FC224(SfdHn *hn, s32 n, s32 v) {\n" + "".join(perm) + """
    if (hn == NULL) {
        for (i = 0, pp = lbl_805CABA8.hn; i < 8; i++, pp++) {
            h = *pp;
""")]
T0 = """        lbl_805CABA8.cond[n] = v;
        return 0;
    }
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000112);
    }
    if (CondAllowed(hn, n, v)) {
        hn->flag[n] = v;
    }
    if (CondAllowed(hn, n, v)) {
        hn->flag2[n] = v;
    }
    return 0;
}
"""
T1 = """        lbl_805CABA8.cond[n] = v;
    } else {
        if (fn_803F1378(hn) != 0) {
            return fn_803F1478(NULL, 0xFF000112);
        }
        if (CondAllowed(hn, n, v)) {
            hn->flag[n] = v;
        }
        if (CondAllowed(hn, n, v)) {
            hn->flag2[n] = v;
        }
    }
    return 0;
}
"""
T2 = """        lbl_805CABA8.cond[n] = v;
    } else if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000112);
    } else {
        if (CondAllowed(hn, n, v)) {
            hn->flag[n] = v;
        }
        if (CondAllowed(hn, n, v)) {
            hn->flag2[n] = v;
        }
    }
    return 0;
}
"""
for k in list(REPL):
    if k.startswith("w_"):
        REPL["t1" + k] = REPL[k] + [(T0, T1)]
        REPL["t2" + k] = REPL[k] + [(T0, T2)]
