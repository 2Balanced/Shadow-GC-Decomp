OLD = """static inline s32 SfdMpvChkPrm(SfdMpvPrm *prm) {
    s32 i;
    if (prm->nbuf <= 0 || prm->nbuf > 16) {
        return -1;
    }
    if (prm->x10 == NULL || prm->x20 == NULL) {
        if (lbl_805CB638[0] == NULL) {
            return -1;
        }
        if (lbl_805CB638[1] == NULL) {
            return -1;
        }
        for (i = 0; i < prm->nbuf; i++) {
            if (lbl_805CB5F8[i] == NULL) {
                return -1;
            }
        }
    }
    return 0;
}
"""
CALL = "    if (SfdMpvChkPrm(&lbl_805CB640) != 0) {"
def fn(sig, pre, wkx, bx, loop="i"):
    lp = """        for (i = 0; i < prm->nbuf; i++) {
            if (%s[i] == NULL) {
                return -1;
            }
        }
""" % bx
    if loop == "p":
        lp = """        for (i = 0; i < prm->nbuf; i++, %s++) {
            if (*%s == NULL) {
                return -1;
            }
        }
""" % (bx, bx)
    return ("static inline s32 SfdMpvChkPrm(%s) {\n    s32 i;\n%s" % (sig, pre) + """    if (prm->nbuf <= 0 || prm->nbuf > 16) {
        return -1;
    }
    if (prm->x10 == NULL || prm->x20 == NULL) {
        if (%s[0] == NULL) {
            return -1;
        }
        if (%s[1] == NULL) {
            return -1;
        }
""" % (wkx, wkx) + lp + """    }
    return 0;
}
""")
V = {}
S3 = "SfdMpvPrm *prm, void **wk, void **bufs"
C3 = "    if (SfdMpvChkPrm(&lbl_805CB640, lbl_805CB638, lbl_805CB5F8) != 0) {"
V["A"] = (fn(S3, "", "wk", "bufs"), C3)
V["Ap"] = (fn(S3, "", "wk", "bufs", "p"), C3)
V["B"] = (fn(S3, "    prm = (SfdMpvPrm *)prm;\n    wk = (void **)wk;\n    bufs = (void **)bufs;\n", "wk", "bufs"), C3)
V["Bp"] = (fn(S3, "    prm = (SfdMpvPrm *)prm;\n    wk = (void **)wk;\n    bufs = (void **)bufs;\n", "wk", "bufs", "p"), C3)
V["B1"] = (fn(S3, "    prm = (SfdMpvPrm *)prm;\n", "wk", "bufs"), C3)
V["C"] = (fn("SfdMpvPrm *prm", "    void **wk = lbl_805CB638;\n    void **bufs = lbl_805CB5F8;\n", "wk", "bufs"), CALL)
V["Cp"] = (fn("SfdMpvPrm *prm", "    void **wk = lbl_805CB638;\n    void **bufs = lbl_805CB5F8;\n", "wk", "bufs", "p"), CALL)
V["D"] = (fn("SfdMpvPrm *prm", "    prm = (SfdMpvPrm *)prm;\n", "lbl_805CB638", "lbl_805CB5F8"), CALL)
V["Dp"] = (fn("SfdMpvPrm *prm", "    void **bufs = lbl_805CB5F8;\n    prm = (SfdMpvPrm *)prm;\n", "lbl_805CB638", "bufs", "p"), CALL)
REPL = {}
for k, (f, c) in V.items():
    REPL[k] = [(OLD, f), (CALL, c)]
SCORE = ["fn_803F3CF4"]
