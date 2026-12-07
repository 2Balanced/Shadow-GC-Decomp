SCORE = ["fn_803F3564"]
OLD = """        mpv = w->mpv;
        hn->tm.tc3c = info->tc;
        rec.data = info->data;
        rec.len = info->len;
"""
V = {
    "a": """        mpv = w->mpv;
        rec.data = info->data;
        hn->tm.tc3c = info->tc;
        rec.len = info->len;
""",
    "b": """        rec.data = info->data;
        mpv = w->mpv;
        hn->tm.tc3c = info->tc;
        rec.len = info->len;
""",
    "c": """        mpv = w->mpv;
        rec.data = info->data;
        rec.len = info->len;
        hn->tm.tc3c = info->tc;
""",
    "d": """        rec.data = info->data;
        rec.len = info->len;
        mpv = w->mpv;
        hn->tm.tc3c = info->tc;
""",
    "e": """        mpv = w->mpv;
        SfdMpvCpTcX(&hn->tm.tc3c, &info->tc);
        rec.data = info->data;
        rec.len = info->len;
""",
    "f": """        mpv = w->mpv;
        SfdMpvCpTcX(&hn->tm.tc3c, &info->tc);
        rec.len = info->len;
        rec.data = info->data;
""",
}
ANCH = "s32 fn_803F3564(SfdMpvHn *hn) {\n"
INL = """static inline void SfdMpvCpTcX(SfdMpvTc *d, SfdMpvTc *s) {
    *d = *s;
}

"""
REPL = {}
for k, body in V.items():
    REPL[k] = [(ANCH, INL + ANCH), (OLD, body)]
