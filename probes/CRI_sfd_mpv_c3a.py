NL = chr(10)
src = open("src/CRI/sfd_mpv.c").read()
a = src.index("void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {")
b = src.index(NL + "}" + NL, a) + 3
OLD = src[a:b]
H = "void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {" + NL
LOOPI = """    for (i = 0; i < 16; i++) {
        if (i < prm->nbuf) {
            %s = (void *)((bufs[i] + 31) & ~31);
        } else {
            %s = NULL;
        }
        %s
    }
"""
V = {}
V["a1"] = H + """    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvPrm *p = &lib->prm;
    void **w = lib->wk;
    void **q = lib->bufs;
    s32 i;
    *p = *prm;
    p->x10 = NULL;
    p->x20 = NULL;
    w[0] = (void *)((wk[0] + 31) & ~31);
    w[1] = (void *)((wk[1] + 31) & ~31);
""" + LOOPI % ("*q", "*q", "q++;") + "}" + NL
V["a2"] = H + """    SfdMpvLib *lib = &lbl_805CB5E8;
    s32 i;
    void **q;
    lib->prm = *prm;
    lib->prm.x10 = NULL;
    lib->prm.x20 = NULL;
    lib->wk[0] = (void *)((wk[0] + 31) & ~31);
    lib->wk[1] = (void *)((wk[1] + 31) & ~31);
    q = lib->bufs;
""" + LOOPI % ("*q", "*q", "q++;") + "}" + NL
V["a3"] = H + """    SfdMpvLib *lib = &lbl_805CB5E8;
    void **q = lib->bufs;
    s32 i;
    lib->prm = *prm;
    lib->prm.x10 = NULL;
    lib->prm.x20 = NULL;
    lib->wk[0] = (void *)((wk[0] + 31) & ~31);
    lib->wk[1] = (void *)((wk[1] + 31) & ~31);
""" + LOOPI % ("*q", "*q", "q++;") + "}" + NL
INL = """static inline void sfd_mpv_SetPrm(SfdMpvPrm *d, SfdMpvPrm *s) {
    *d = *s;
    d->x10 = NULL;
    d->x20 = NULL;
}

static inline void sfd_mpv_SetWk(void **d, s32 *s) {
    d[0] = (void *)((s[0] + 31) & ~31);
    d[1] = (void *)((s[1] + 31) & ~31);
}

static inline void sfd_mpv_SetBufs(void **d, s32 *s, s32 n) {
    s32 i;
    for (i = 0; i < 16; i++) {
        if (i < n) {
            d[i] = (void *)((s[i] + 31) & ~31);
        } else {
            d[i] = NULL;
        }
    }
}

"""
V["a4"] = INL + H + """    SfdMpvLib *lib = &lbl_805CB5E8;
    sfd_mpv_SetPrm(&lib->prm, prm);
    sfd_mpv_SetWk(lib->wk, wk);
    sfd_mpv_SetBufs(lib->bufs, bufs, prm->nbuf);
}
"""
V["a5"] = INL.replace("if (i < n)", "if (i < prm->nbuf)").replace("s32 *s, s32 n)", "s32 *s, SfdMpvPrm *prm)") + H + """    SfdMpvLib *lib = &lbl_805CB5E8;
    sfd_mpv_SetPrm(&lib->prm, prm);
    sfd_mpv_SetWk(lib->wk, wk);
    sfd_mpv_SetBufs(lib->bufs, bufs, prm);
}
"""
REPL = {k: [(OLD, v)] for k, v in V.items()}
SCORE = ["fn_803F87EC"]
