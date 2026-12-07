SCORE = ["fn_803F4084"]
FN = "s32 fn_803F4084(SfdMpvHn *hn) {\n"
NX = "static inline s32 SfdMpvChkPrm(SfdMpvPrm *prm) {\n"
INL = """static inline SfdMpvWork *SfdMpvWorkA(SfdMpvHn *hn) {
    return &hn->mpvwork;
}

static inline SfdMpvWork *SfdMpvWorkB(SfdMpvHn *hn) {
    SfdMpvWork *q = &hn->mpvwork;
    return q;
}

static inline void SfdMpvWorkD(SfdMpvHn *hn, SfdMpvWork **pw) {
    *pw = &hn->mpvwork;
}

"""
A = "    w = &hn->mpvwork;\n"
V = {
 "A": "    w = SfdMpvWorkA(hn);\n",
 "B": "    w = SfdMpvWorkB(hn);\n",
 "D": "    SfdMpvWorkD(hn, &w);\n",
}
REPL = {}
for k, v in V.items():
    for pr in [None, "opt_propagation", "opt_lifetimes"]:
        pre = ("#pragma %s off\n" % pr) if pr else ""
        post = ("#pragma %s reset\n" % pr) if pr else ""
        REPL[k + (pr[4:8] if pr else "")] = [(FN, INL + pre + FN), (A, v), (NX, post + NX)]
