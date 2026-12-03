SCORE = ["fn_803F87EC"]
OLD = """    SfdMpvLib *lib = &lbl_805CB5E8;
    s32 i;
    lib->prm = *prm;
    lib->prm.x10 = NULL;
    lib->prm.x20 = NULL;
    lib->wk[0] = (void *)((wk[0] + 31) & ~31);
    lib->wk[1] = (void *)((wk[1] + 31) & ~31);
    for (i = 0; i < 16; i++) {
        if (i < prm->nbuf) {
            lib->bufs[i] = (void *)((bufs[i] + 31) & ~31);
        } else {
            lib->bufs[i] = NULL;
        }
    }"""
REPL = {}
def body(decl, copy, loop):
    return decl + copy + """    lp->x10 = NULL;
    lp->x20 = NULL;
    w[0] = (void *)((wk[0] + 31) & ~31);
    w[1] = (void *)((wk[1] + 31) & ~31);
""" + loop
D1 = "    SfdMpvLib *lib = &lbl_805CB5E8;\n    SfdMpvPrm *lp = &lib->prm;\n    void **w = lib->wk;\n    void **b = lib->bufs;\n    s32 i;\n"
D2 = "    SfdMpvLib *lib = &lbl_805CB5E8;\n    s32 i;\n    SfdMpvPrm *lp = &lib->prm;\n    void **w = lib->wk;\n    void **b = lib->bufs;\n"
D3 = "    SfdMpvLib *lib = &lbl_805CB5E8;\n    void **b = lib->bufs;\n    void **w = lib->wk;\n    SfdMpvPrm *lp = &lib->prm;\n    s32 i;\n"
L1 = """    for (i = 0; i < 16; i++, b++) {
        if (i < prm->nbuf) {
            *b = (void *)((bufs[i] + 31) & ~31);
        } else {
            *b = NULL;
        }
    }"""
L2 = """    for (i = 0; i < 16; i++) {
        if (i < prm->nbuf) {
            *b++ = (void *)((bufs[i] + 31) & ~31);
        } else {
            *b++ = NULL;
        }
    }"""
L3 = """    for (i = 0; i < 16; i++) {
        if (i < prm->nbuf) {
            b[i] = (void *)((bufs[i] + 31) & ~31);
        } else {
            b[i] = NULL;
        }
    }"""
for dn, d in {"d1": D1, "d2": D2, "d3": D3}.items():
    for cn, c in {"c1": "    lib->prm = *prm;\n", "c2": "    *lp = *prm;\n"}.items():
        for ln, l in {"l1": L1, "l2": L2, "l3": L3}.items():
            REPL[dn + cn + ln] = [(OLD, body(d, c, l))]
