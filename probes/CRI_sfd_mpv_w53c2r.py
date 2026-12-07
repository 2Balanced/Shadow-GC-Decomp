import os
NL = chr(10)
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "src", "CRI", "sfd_mpv.c"), newline="").read().replace("\r\n", "\n")
a = src.index("void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {")
b = src.index(NL + "}" + NL, a) + 3
OLD = src[a:b]
H = "void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {" + NL
TAIL = """    lp->x10 = NULL;
    lp->x20 = NULL;
    lib->wk[0] = (void *)((wk[0] + 31) & ~31);
    w[1] = (void *)((wk[1] + 31) & ~31);
    for (i = 0; i < 16; i++, b++) {
        if (i < prm->nbuf) {
            *b = (void *)((bufs[i] + 31) & ~31);
        } else {
            *b = NULL;
        }
    }
}
"""
DECL = "    SfdMpvLib *lib = &lbl_805CB5E8;\n    SfdMpvPrm *lp;\n    void **w;\n    void **b;\n    s32 i;\n"
V = {
 "t1": DECL + "    lib->prm = *prm;\n    lp = &lib->prm;\n    w = lib->wk;\n    b = lib->bufs;\n",
 "t2": DECL + "    lp = &lib->prm;\n    w = lib->wk;\n    b = lib->bufs;\n    *lp = *prm;\n",
 "t3": DECL.replace("    s32 i;\n", "    s32 i;\n    u8 *c;\n") + "    c = (u8 *)lib;\n    lp = (SfdMpvPrm *)(c += 0x58);\n    w = lib->wk;\n    b = lib->bufs;\n    lib->prm = *prm;\n",
 "t4": DECL + "    b = (w = (lp = &lib->prm, lib->wk), lib->bufs);\n    lib->prm = *prm;\n",
 "t5": DECL + "    lib->prm = *prm;\n    lp = &lib->prm;\n    lib->wk[0] = 0;\n    w = lib->wk;\n    b = lib->bufs;\n",
}
REPL = {}
for k, v in V.items():
    for pr in [None, "opt_propagation"]:
        body = H + v + TAIL
        if pr:
            body = "#pragma %s off\n" % pr + body + "#pragma %s reset\n" % pr
        REPL[k + ("p" if pr else "")] = [(OLD, body)]
SCORE = ["fn_803F87EC"]
