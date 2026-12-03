SCORE = ["fn_803F3BA0"]
D = """    void *mpv;
    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w = hn->work;
    mpv = w->mpv;
"""
REPL = {}
REPL["a"] = [(D, """    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w = hn->work;
    void *mpv = w->mpv;
""")]
REPL["b"] = [(D, """    SfdMpvWork *w = hn->work;
    SfdMpvLib *lib = &lbl_805CB5E8;
    void *mpv = w->mpv;
""")]
REPL["c"] = [(D, """    SfdMpvWork *w;
    void *mpv;
    SfdMpvLib *lib = &lbl_805CB5E8;
    w = hn->work;
    mpv = w->mpv;
""")]
REPL["d"] = [(D, """    SfdMpvWork *w = hn->work;
    void *mpv = w->mpv;
    SfdMpvLib *lib = &lbl_805CB5E8;
""")]
R2 = ("        return fn_803F1478(hn, 0xFF000F0C);", "        return fn_803F1478(hn, (s32)0xFF000F0C);")
for k in list(REPL):
    REPL[k + "_e"] = REPL[k] + [("    if (fn_803D9FD8(mpv) != 0) {", "    if (fn_803D9FD8(w->mpv) != 0) {")]
A = REPL["a"]
REPL["a_err"] = A + [("    if (fn_803D9FD8(mpv) != 0) {\n        return fn_803F1478(hn, 0xFF000F0C);", "    s32 err;\n    if ((err = fn_803D9FD8(mpv)) != 0) {\n        return fn_803F1478(hn, 0xFF000F0C);")]
REPL["a_err2"] = [(D, """    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w = hn->work;
    void *mpv = w->mpv;
    s32 err;
""")] + [("    if (fn_803D9FD8(mpv) != 0) {\n        return fn_803F1478(hn, 0xFF000F0C);", "    err = fn_803D9FD8(mpv);\n    if (err != 0) {\n        return fn_803F1478(hn, 0xFF000F0C);")]
REPL["a_inl"] = [("s32 fn_803F3BA0(SfdMpvHn *hn) {\n", "static inline void *SfdMpvGetMpv(SfdMpvWork *w) {\n    return w->mpv;\n}\n\ns32 fn_803F3BA0(SfdMpvHn *hn) {\n"), (D, """    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w = hn->work;
    void *mpv = SfdMpvGetMpv(w);
""")]
REPL["a_wnull"] = A + [("    w->mpv = NULL;\n    return 0;\n}\n\ns32 fn_803F3B98", "    hn->work->mpv = NULL;\n    return 0;\n}\n\ns32 fn_803F3B98")]
GW = "static inline SfdMpvWork *SfdMpvGetWork(SfdMpvHn *hn) {\n    return hn->work;\n}\n\nstatic inline SfdMpvLib *SfdMpvGetLib(void) {\n    return &lbl_805CB5E8;\n}\n\ns32 fn_803F3BA0(SfdMpvHn *hn) {\n"
H = ("s32 fn_803F3BA0(SfdMpvHn *hn) {\n", GW)
REPL["gw"] = [H, (D, "    SfdMpvLib *lib = &lbl_805CB5E8;\n    SfdMpvWork *w = SfdMpvGetWork(hn);\n    void *mpv = w->mpv;\n")]
REPL["gl"] = [H, (D, "    SfdMpvLib *lib = SfdMpvGetLib();\n    SfdMpvWork *w = hn->work;\n    void *mpv = w->mpv;\n")]
REPL["gwl"] = [H, (D, "    SfdMpvLib *lib = SfdMpvGetLib();\n    SfdMpvWork *w = SfdMpvGetWork(hn);\n    void *mpv = w->mpv;\n")]
REPL["gw2"] = [H, (D, "    void *mpv;\n    SfdMpvLib *lib = &lbl_805CB5E8;\n    SfdMpvWork *w = SfdMpvGetWork(hn);\n    mpv = w->mpv;\n")]
REPL["gl2"] = [H, (D, "    void *mpv;\n    SfdMpvLib *lib = SfdMpvGetLib();\n    SfdMpvWork *w = hn->work;\n    mpv = w->mpv;\n")]
BODY = """    lib->prm = w->prm;
    memcpy(lib->wk, w->wk, sizeof(lib->wk));
    memcpy(lib->bufs, w->buf, sizeof(lib->bufs));
    lib->buf = w->bufs.buf;
    lib->count = w->bufs.count;
    lib->size = w->bufs.size;
"""
SV = "static inline void SfdMpvSaveLib(SfdMpvLib *lib, SfdMpvWork *w) {\n" + BODY + "}\n\ns32 fn_803F3BA0(SfdMpvHn *hn) {\n"
for k in ["a", "base"]:
    pre = REPL["a"] if k == "a" else []
    REPL["sv_" + k] = pre + [("s32 fn_803F3BA0(SfdMpvHn *hn) {\n", SV), (BODY, "    SfdMpvSaveLib(lib, w);\n")]
    REPL["sv2_" + k] = pre + [("s32 fn_803F3BA0(SfdMpvHn *hn) {\n", SV.replace("SfdMpvLib *lib, SfdMpvWork *w", "SfdMpvWork *w, SfdMpvLib *lib")), (BODY, "    SfdMpvSaveLib(w, lib);\n")]
    REPL["sv3_" + k] = pre + [("s32 fn_803F3BA0(SfdMpvHn *hn) {\n", SV.replace("SfdMpvLib *lib, SfdMpvWork *w", "SfdMpvWork *w").replace("{\n    lib->prm", "{\n    SfdMpvLib *lib = &lbl_805CB5E8;\n    lib->prm")), (BODY, "    SfdMpvSaveLib(w);\n")]
D2 = D + "    if (mpv == NULL) {\n        return 0;\n    }\n"
DECLS = {"x": "    SfdMpvLib *lib = &lbl_805CB5E8;\n    SfdMpvWork *w = hn->work;\n    void *mpv;\n",
         "y": "    void *mpv;\n    SfdMpvLib *lib = &lbl_805CB5E8;\n    SfdMpvWork *w = hn->work;\n",
         "z": "    SfdMpvWork *w = hn->work;\n    SfdMpvLib *lib = &lbl_805CB5E8;\n    void *mpv;\n"}
for k, d in DECLS.items():
    REPL["cse_" + k] = [(D2, d + "    if (w->mpv == NULL) {\n        return 0;\n    }\n    mpv = w->mpv;\n")]
    REPL["cse2_" + k] = [(D2, d + "    if ((mpv = w->mpv) == NULL) {\n        return 0;\n    }\n")]
    REPL["cse3_" + k] = [(D2, d + "    mpv = w->mpv;\n    if (w->mpv == NULL) {\n        return 0;\n    }\n")]
for k in ["x", "z"]:
    d = DECLS[k]
    REPL["c4_" + k] = [(D2, d + "    mpv = w->mpv;\n    if (!w->mpv) {\n        return 0;\n    }\n")]
    REPL["c5_" + k] = [(D2, d + "    mpv = w->mpv;\n    if (w->mpv == NULL || mpv == NULL) {\n        return 0;\n    }\n")]
    REPL["c6_" + k] = [(D2, d + "    mpv = w->mpv;\n    if (w->mpv == 0) {\n        return 0;\n    }\n")]
    REPL["c7_" + k] = [(D2, d.replace("    void *mpv;\n", "") + "    void *mpv = w->mpv;\n    if (w->mpv == NULL) {\n        return 0;\n    }\n")]
    REPL["c8_" + k] = [(D2, d + "    if (w->mpv == NULL) {\n        return 0;\n    }\n"), ("    if (fn_803D9FD8(mpv) != 0) {", "    if (fn_803D9FD8(mpv = w->mpv) != 0) {")]
GM = "static inline void *SfdMpvGetMpv(SfdMpvWork *w) {\n    return w->mpv;\n}\n\ns32 fn_803F3BA0(SfdMpvHn *hn) {\n"
for k in ["x", "z"]:
    d = DECLS[k]
    REPL["gm_" + k] = [("s32 fn_803F3BA0(SfdMpvHn *hn) {\n", GM), (D2, d + "    mpv = SfdMpvGetMpv(w);\n    if (mpv == NULL) {\n        return 0;\n    }\n")]
    REPL["gm2_" + k] = [("s32 fn_803F3BA0(SfdMpvHn *hn) {\n", GM), (D2, d + "    if ((mpv = SfdMpvGetMpv(w)) == NULL) {\n        return 0;\n    }\n")]
    REPL["gm3_" + k] = [("s32 fn_803F3BA0(SfdMpvHn *hn) {\n", GM), (D2, d + "    mpv = w->mpv;\n    if (SfdMpvGetMpv(w) == NULL) {\n        return 0;\n    }\n")]
    REPL["gm4_" + k] = [(D2, d + "    mpv = w->mpv;\n    if (mpv == NULL) {\n        return 0;\n    }\n"), ("    if (fn_803D9FD8(mpv) != 0) {", "    if (fn_803D9FD8((void *)mpv) != 0) {")]
E0 = "    if (fn_803D9FD8(mpv) != 0) {\n        return fn_803F1478(hn, 0xFF000F0C);"
for k in ["a", "base"]:
    pre = REPL["a"] if k == "a" else []
    REPL["ev_" + k] = pre + [(E0, "    if (fn_803D9FD8(mpv) != 0) {\n        s32 e = 0xFF000F0C;\n        return fn_803F1478(hn, e);")]
    REPL["ev2_" + k] = pre + [(E0, "    if (fn_803D9FD8(mpv) != 0) {\n        SfdMpvHn *h = hn;\n        return fn_803F1478(h, 0xFF000F0C);")]
    REPL["ev3_" + k] = pre + [(E0, "    if (fn_803D9FD8(mpv) != 0) {\n        s32 e = fn_803F1478(hn, 0xFF000F0C);\n        return e;")]
