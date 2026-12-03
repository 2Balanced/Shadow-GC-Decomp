SCORE = ["fn_803F4084"]
REPL = {}
A = """    w = &hn->mpvwork;
    hn->work = w;
    if ((err = fn_803F3CF4(hn, w)) != 0) {"""
REPL["w1"] = [(A, """    hn->work = &hn->mpvwork;
    if ((err = fn_803F3CF4(hn, &hn->mpvwork)) != 0) {"""), ("    w->mpv = mpv;\n    if (fn_803F9BE0() != 0) {\n        SfdMpvSetBufLib", "    hn->mpvwork.mpv = mpv;\n    if (fn_803F9BE0() != 0) {\n        SfdMpvSetBufLib")]
REPL["w2"] = [(A, """    hn->work = &hn->mpvwork;
    if ((err = fn_803F3CF4(hn, &hn->mpvwork)) != 0) {"""), ("    w->mpv = mpv;\n    if (fn_803F9BE0() != 0) {\n        SfdMpvSetBufLib", "    (&hn->mpvwork)->mpv = mpv;\n    if (fn_803F9BE0() != 0) {\n        SfdMpvSetBufLib")]
REPL["w3"] = [(A, """    hn->work = w = &hn->mpvwork;
    if ((err = fn_803F3CF4(hn, w)) != 0) {""")]
REPL["w4"] = [(A, """    hn->work = &hn->mpvwork;
    if ((err = fn_803F3CF4(hn, &hn->mpvwork)) != 0) {"""), ("    w->mpv = mpv;\n    if (fn_803F9BE0() != 0) {\n        SfdMpvSetBufLib", "    hn->work->mpv = mpv;\n    if (fn_803F9BE0() != 0) {\n        SfdMpvSetBufLib")]
D = """    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w;
    void *mpv;
    s32 err;
"""
FN = "s32 fn_803F4084(SfdMpvHn *hn) {\n"
NX = "static inline s32 SfdMpvChkPrm(SfdMpvPrm *prm) {\n"
DS = {
 "d1": "    SfdMpvWork *w;\n    SfdMpvLib *lib = &lbl_805CB5E8;\n    void *mpv;\n    s32 err;\n",
 "d2": "    SfdMpvWork *w;\n    void *mpv;\n    s32 err;\n    SfdMpvLib *lib = &lbl_805CB5E8;\n",
 "d0": D,
}
for k, d in DS.items():
    REPL[k] = [(D, d)]
    for p in ["opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_dead_assignments"]:
        REPL[k + p[4:8]] = [(D, d), (FN, "#pragma %s off\n" % p + FN), (NX, "#pragma %s reset\n" % p + NX)]
REPL["p1"] = [(A, """    {
        SfdMpvWork *p = &hn->mpvwork;
        w = p++;
    }
    hn->work = w;
    if ((err = fn_803F3CF4(hn, w)) != 0) {""")]
REPL["p2"] = [(A, """    {
        SfdMpvWork *p = &hn->mpvwork;
        w = p++;
        hn->work = w;
    }
    if ((err = fn_803F3CF4(hn, w)) != 0) {""")]
REPL["p3"] = [(D, "    SfdMpvLib *lib = &lbl_805CB5E8;\n    void *mpv;\n    s32 err;\n    SfdMpvWork *p;\n    SfdMpvWork *w;\n"), (A, """    p = &hn->mpvwork;
    w = p++;
    hn->work = w;
    if ((err = fn_803F3CF4(hn, w)) != 0) {""")]
REPL["p4"] = [(A, """    w = &hn->mpvwork;
    hn->work = w++;
    w--;
    if ((err = fn_803F3CF4(hn, w)) != 0) {""")]
