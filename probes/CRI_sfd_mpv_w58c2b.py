SCORE = ["fn_803F5134", "fn_803F3CF4"]
OLD1 = """        for (i = 0; i < 2; i++) {
            SfdMpvFrmInit(&fr[i], &w->wk[i]);
        }
        for (i = 0; i < m; i++) {
            SfdMpvFrmInit(&fr[i + 2], &w->buf[i]);
        }
"""
OLD2 = """        for (i = 0; i < m; i++) {
            SfdMpvFrmInit(&fr[i], &w->buf[i]);
        }
"""
INL = """static inline void SfdMpvInitFrmsN(SfdMpvFrm *fr, u8 **buf, s32 n) {
    s32 i;
    for (i = 0; i < n; i++) {
        SfdMpvFrmInit(&fr[i], &buf[i]);
    }
}

s32 fn_803F5134(SfdMpvHn *hn, SfdMpvSeq *pic) {"""
HEAD = "s32 fn_803F5134(SfdMpvHn *hn, SfdMpvSeq *pic) {"
REPL = {"base": []}
REPL["a"] = [(HEAD, INL), (OLD1, "        SfdMpvInitFrmsN(fr, w->wk, 2);\n        SfdMpvInitFrmsN(&fr[2], w->buf, m);\n"), (OLD2, "        SfdMpvInitFrmsN(fr, w->buf, m);\n")]
REPL["b"] = [(HEAD, INL), (OLD1, "        for (i = 0; i < 2; i++) {\n            SfdMpvFrmInit(&fr[i], &w->wk[i]);\n        }\n        SfdMpvInitFrmsN(&fr[2], w->buf, m);\n"), (OLD2, "        SfdMpvInitFrmsN(fr, w->buf, m);\n")]
REPL["c"] = [(HEAD, INL), (OLD1, "        SfdMpvInitFrmsN(fr, w->wk, 2);\n        SfdMpvInitFrmsN(fr + 2, w->buf, m);\n"), (OLD2, "        SfdMpvInitFrmsN(fr, w->buf, m);\n")]
REPL["d"] = [(HEAD, INL), (OLD1, "        SfdMpvInitFrmsN(w->frm, w->wk, 2);\n        SfdMpvInitFrmsN(&w->frm[2], w->buf, m);\n"), (OLD2, "        SfdMpvInitFrmsN(w->frm, w->buf, m);\n")]
