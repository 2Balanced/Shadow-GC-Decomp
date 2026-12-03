SCORE = ["fn_803F87EC"]
OLD = """void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {
    SfdMpvLib *lib = &lbl_805CB5E8;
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
    }
}"""
INL = """static inline SfdMpvPrm *SfdMpvLibPrmX(SfdMpvLib *lib) {
    return &lib->prm;
}

static inline void **SfdMpvLibWkX(SfdMpvLib *lib) {
    return lib->wk;
}

static inline void **SfdMpvLibBufX(SfdMpvLib *lib) {
    return lib->bufs;
}

"""
BODY = """void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {
    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvPrm *lp;
    void **w;
    void **b;
    s32 i;
    lp = SfdMpvLibPrmX(lib);
    w = SfdMpvLibWkX(lib);
    b = SfdMpvLibBufX(lib);
    *lp = *prm;
    lp->x10 = NULL;
    lp->x20 = NULL;
    w[0] = (void *)((wk[0] + 31) & ~31);
    w[1] = (void *)((wk[1] + 31) & ~31);
    for (i = 0; i < 16; i++) {
        if (i < prm->nbuf) {
            *b = (void *)((bufs[i] + 31) & ~31);
        } else {
            *b = NULL;
        }
        b++;
    }
}"""
V = {"a": INL + BODY,
     "b": INL + BODY.replace("    *lp = *prm;\n", "    lib->prm = *prm;\n").replace("    w[0] =", "    lib->wk[0] ="),
     "c": INL + BODY.replace("    SfdMpvPrm *lp;\n    void **w;\n    void **b;\n", "    SfdMpvPrm * const lp = SfdMpvLibPrmX(lib);\n    void ** const w = SfdMpvLibWkX(lib);\n    void **b = SfdMpvLibBufX(lib);\n").replace("    lp = SfdMpvLibPrmX(lib);\n    w = SfdMpvLibWkX(lib);\n    b = SfdMpvLibBufX(lib);\n", ""),
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
