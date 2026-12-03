SCORE = ["fn_803F3564"]
REPL = {}
D = "s32 fn_803F3564(SfdMpvHn *hn) {\n    s32 ok = 0;\n    SfdMpvWork *w = hn->work;\n"
REPL["sw"] = [(D, "s32 fn_803F3564(SfdMpvHn *hn) {\n    SfdMpvWork *w = hn->work;\n    s32 ok = 0;\n")]
REPL["sw2"] = [(D, "s32 fn_803F3564(SfdMpvHn *hn) {\n    SfdMpvWork *w;\n    s32 ok = 0;\n    w = hn->work;\n")]
REPL["sw3"] = [(D, "s32 fn_803F3564(SfdMpvHn *hn) {\n    SfdMpvWork *w;\n    s32 ok;\n    ok = 0;\n    w = hn->work;\n")]
REPL["sw4"] = [(D, "s32 fn_803F3564(SfdMpvHn *hn) {\n    SfdMpvWork *w = hn->work;\n    s32 ok;\n"), ("    } else {\n        ok = 1;\n        err = 0;\n    }\n    if (err != 0) {\n        return err;\n    }\n    w->x074 = 2;", "    } else {\n        ok = 1;\n        err = 0;\n    }\n    if (err != 0) {\n        return err;\n    }\n    w->x074 = 2;"), ("    if (fn_803D94D0(w->mpv, &rec, &out) != 0) {\n        err", "    ok = 0;\n    if (fn_803D94D0(w->mpv, &rec, &out) != 0) {\n        err")]
SW = REPL["sw"]
C0 = """    hn->tm.tc3c = info->tc;
    rec.data = info->data;
    rec.len = info->len;
    if (fn_803D94D0(w->mpv, &rec, &out) != 0) {"""
V = {
"o1": """    rec.data = info->data;
    hn->tm.tc3c = info->tc;
    rec.len = info->len;
    if (fn_803D94D0(w->mpv, &rec, &out) != 0) {""",
"o2": """    mpv = w->mpv;
    hn->tm.tc3c = info->tc;
    rec.data = info->data;
    rec.len = info->len;
    if (fn_803D94D0(mpv, &rec, &out) != 0) {""",
"o3": """    mpv = w->mpv;
    rec.data = info->data;
    hn->tm.tc3c = info->tc;
    rec.len = info->len;
    if (fn_803D94D0(mpv, &rec, &out) != 0) {""",
}
for k, v in V.items():
    r = SW + [(C0, v)]
    if "mpv =" in v:
        r = r + [("    s32 out;\n    s32 err;\n    info = SfdMpvGetFrmInfo", "    s32 out;\n    s32 err;\n    void *mpv;\n    info = SfdMpvGetFrmInfo")]
    REPL[k] = r
O2 = REPL["o2"]
C2 = V["o2"]
DM = ("    s32 out;\n    s32 err;\n    void *mpv;\n    info = SfdMpvGetFrmInfo", "    s32 out;\n    s32 err;\n    void *mpv;\n    u8 *d;\n    info = SfdMpvGetFrmInfo")
W = {
"d1": C2.replace("    hn->tm.tc3c = info->tc;\n    rec.data = info->data;", "    d = info->data;\n    hn->tm.tc3c = info->tc;\n    rec.data = d;"),
"d2": C2.replace("    mpv = w->mpv;\n    hn->tm.tc3c = info->tc;\n    rec.data = info->data;", "    d = info->data;\n    mpv = w->mpv;\n    hn->tm.tc3c = info->tc;\n    rec.data = d;"),
"d3": C2.replace("    hn->tm.tc3c = info->tc;\n    rec.data = info->data;", "    hn->tm.tc3c = info->tc;\n    d = info->data;\n    rec.data = d;"),
}
for k, v in W.items():
    REPL[k] = O2[:-1] + [(C0, v), DM] if False else None
# rebuild: O2 = SW + [(C0, C2), decl]
for k, v in W.items():
    REPL[k] = SW + [(C0, v), (O2[-1][0], O2[-1][1].replace("    void *mpv;\n", "    void *mpv;\n    u8 *d;\n"))]
    REPL[k + "b"] = SW + [(C0, v), (O2[-1][0], O2[-1][1].replace("    void *mpv;\n", "    u8 *d;\n    void *mpv;\n"))]
INL = """static inline s32 SfdMpvDecHdr(void *mpv, u8 *data, s32 len, s32 *out) {
    SfdMpvRec rec;
    rec.data = data;
    rec.len = len;
    return fn_803D94D0(mpv, &rec, out);
}

s32 fn_803F3564(SfdMpvHn *hn) {
"""
C3 = """    mpv = w->mpv;
    hn->tm.tc3c = info->tc;
    if (SfdMpvDecHdr(mpv, info->data, info->len, &out) != 0) {"""
base = SW + [("s32 fn_803F3564(SfdMpvHn *hn) {\n", INL), (C0, C3), (O2[-1][0], O2[-1][1].replace("    SfdMpvRec rec;\n", ""))]
REPL["inl"] = base
REPL["inl2"] = SW + [("s32 fn_803F3564(SfdMpvHn *hn) {\n", INL), (C0, C3.replace("    mpv = w->mpv;\n", "").replace("SfdMpvDecHdr(mpv", "SfdMpvDecHdr(w->mpv")), ("    SfdMpvRec rec;\n", "")]
INLB = INL.replace("void *mpv, u8 *data", "void *mpv, SfdMpvFrmInfo *info").replace("rec.data = data;\n    rec.len = len;", "rec.data = info->data;\n    rec.len = info->len;").replace(", s32 len, s32 *out", ", s32 *out")
REPL["inl3"] = SW + [("s32 fn_803F3564(SfdMpvHn *hn) {\n", INLB), (C0, "    mpv = w->mpv;\n    hn->tm.tc3c = info->tc;\n    if (SfdMpvDecHdr(mpv, info, &out) != 0) {"), (O2[-1][0], O2[-1][1].replace("    SfdMpvRec rec;\n", ""))]
