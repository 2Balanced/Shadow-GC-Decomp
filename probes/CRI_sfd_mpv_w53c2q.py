import os
NL = chr(10)
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "src", "CRI", "sfd_mpv.c"), newline="").read().replace("\r\n", "\n")
a = src.index("void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {")
b = src.index(NL + "}" + NL, a) + 3
OLD = src[a:b]
H = "void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {" + NL
D = {
 "d1": "    SfdMpvLib *lib = &lbl_805CB5E8;\n    SfdMpvPrm *lp = &lib->prm;\n    void **w = lib->wk;\n    void **b = lib->bufs;\n    s32 i;\n",
 "d4": "    SfdMpvLib *lib = &lbl_805CB5E8;\n    SfdMpvPrm *lp;\n    void **w;\n    void **b;\n    s32 i;\n    lp = &lib->prm;\n    w = lib->wk;\n    b = lib->bufs;\n",
}
C = {"c1": "    lib->prm = *prm;\n", "c2": "    *lp = *prm;\n"}
W = {"w1": "    w[0] = (void *)((wk[0] + 31) & ~31);\n", "w2": "    lib->wk[0] = (void *)((wk[0] + 31) & ~31);\n"}
L = {"l1": """    for (i = 0; i < 16; i++, b++) {
        if (i < prm->nbuf) {
            *b = (void *)((bufs[i] + 31) & ~31);
        } else {
            *b = NULL;
        }
    }
""", "l3": """    for (i = 0; i < 16; i++) {
        if (i < prm->nbuf) {
            b[i] = (void *)((bufs[i] + 31) & ~31);
        } else {
            b[i] = NULL;
        }
    }
"""}
REPL = {}
for pr in ["opt_propagation", "opt_lifetimes", "opt_common_subs"]:
    for dn, d in D.items():
        for cn, c in C.items():
            for wn, w in W.items():
                for ln, l in L.items():
                    body = H + d + c + "    lp->x10 = NULL;\n    lp->x20 = NULL;\n" + w + "    w[1] = (void *)((wk[1] + 31) & ~31);\n" + l + "}\n"
                    REPL[pr[4:8] + dn + cn + wn + ln] = [(OLD, "#pragma %s off\n" % pr + body + "#pragma %s reset\n" % pr)]
SCORE = ["fn_803F87EC"]
