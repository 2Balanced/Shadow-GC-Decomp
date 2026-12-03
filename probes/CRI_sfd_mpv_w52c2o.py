SCORE = ["fn_803F87EC"]
REPL = {}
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
H = "void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {\n    SfdMpvLib *lib = &lbl_805CB5E8;\n"
LOOP_I = """    for (i = 0; i < 16; i++) {
        if (i < prm->nbuf) {
            b[i] = (void *)((bufs[i] + 31) & ~31);
        } else {
            b[i] = NULL;
        }
    }
}"""
LOOP_W = """    for (i = 0; i < 16; i++, b++) {
        if (i < prm->nbuf) {
            *b = (void *)((bufs[i] + 31) & ~31);
        } else {
            *b = NULL;
        }
    }
}"""
BODY1 = """    lib->prm = *prm;
    p->x10 = NULL;
    p->x20 = NULL;
    w[0] = (void *)((wk[0] + 31) & ~31);
    w[1] = (void *)((wk[1] + 31) & ~31);
"""
BODY2 = """    *p = *prm;
    p->x10 = NULL;
    p->x20 = NULL;
    w[0] = (void *)((wk[0] + 31) & ~31);
    w[1] = (void *)((wk[1] + 31) & ~31);
"""
DECLS = {
 "A": "    SfdMpvPrm *p = &lib->prm;\n    void **w = lib->wk;\n    void **b = lib->bufs;\n    s32 i;\n",
 "B": "    s32 i;\n    SfdMpvPrm *p = &lib->prm;\n    void **w = lib->wk;\n    void **b = lib->bufs;\n",
 "C": "    void **b = lib->bufs;\n    void **w = lib->wk;\n    SfdMpvPrm *p = &lib->prm;\n    s32 i;\n",
}
for dk, d in DECLS.items():
    for bk, bd in {"1": BODY1, "2": BODY2}.items():
        for lk, l in {"i": LOOP_I, "w": LOOP_W}.items():
            REPL[dk + bk + lk] = [(OLD, H + d + bd + l)]
WD = "    SfdMpvPrm *p;\n    void **w;\n    void **b;\n    s32 i;\n"
WALK = {
 "x": "    {\n        SfdMpvPrm *q = &lib->prm;\n        p = q++;\n    }\n    {\n        void **q = lib->wk;\n        w = q++;\n    }\n    {\n        void **q = lib->bufs;\n        b = q++;\n    }\n",
 "y": "    {\n        SfdMpvPrm *q0 = &lib->prm;\n        void **q1 = lib->wk;\n        void **q2 = lib->bufs;\n        p = q0++;\n        w = q1++;\n        b = q2++;\n    }\n",
 "z": "    {\n        void **q2 = lib->bufs;\n        void **q1 = lib->wk;\n        SfdMpvPrm *q0 = &lib->prm;\n        p = q0++;\n        w = q1++;\n        b = q2++;\n    }\n",
}
for wk_, wv in WALK.items():
    for bk, bd in {"1": BODY1, "2": BODY2}.items():
        for lk, l in {"i": LOOP_I, "w": LOOP_W}.items():
            REPL[wk_ + bk + lk] = [(OLD, H + WD + wv + bd + l)]
FN = "void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {\n"
for dk, d in DECLS.items():
    for bk, bd in {"1": BODY1, "2": BODY2}.items():
        for lk, l in {"i": LOOP_I, "w": LOOP_W}.items():
            REPL["P" + dk + bk + lk] = [(OLD, "#pragma opt_propagation off\n" + H + d + bd + l + "\n#pragma opt_propagation reset")]
