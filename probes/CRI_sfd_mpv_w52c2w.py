import itertools
SCORE = ["fn_803F3BA0", "fn_803F4084"]
REPL = {}
D = """    void *mpv;
    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w = hn->work;
    mpv = w->mpv;
"""
FN = "s32 fn_803F3BA0(SfdMpvHn *hn) {\n"
NX = "s32 fn_803F3B98(void) {\n"
ds = ["    void *mpv;\n", "    SfdMpvLib *lib;\n", "    SfdMpvWork *w;\n", "    SfdMpvHn *h;\n"]
for i, p in enumerate(itertools.permutations(ds[:3])):
    body = "".join(p) + "    lib = &lbl_805CB5E8;\n    w = hn->work;\n    mpv = w->mpv;\n"
    for pr in ["opt_propagation", "opt_lifetimes"]:
        REPL["a%d%s" % (i, pr[4:8])] = [(D, body), (FN, "#pragma %s off\n" % pr + FN), (NX, "#pragma %s reset\n" % pr + NX)]
D4 = """    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w;
    void *mpv;
    s32 err;
"""
FN4 = "s32 fn_803F4084(SfdMpvHn *hn) {\n"
NX4 = "static inline s32 SfdMpvChkPrm(SfdMpvPrm *prm) {\n"
ds4 = ["    SfdMpvLib *lib;\n", "    SfdMpvWork *w;\n", "    void *mpv;\n", "    s32 err;\n"]
for i, p in enumerate(itertools.permutations(ds4)):
    body = "".join(p) + "    lib = &lbl_805CB5E8;\n"
    REPL["b%d" % i] = [(D4, body), (FN4, "#pragma opt_propagation off\n" + FN4), (NX4, "#pragma opt_propagation reset\n" + NX4)]
