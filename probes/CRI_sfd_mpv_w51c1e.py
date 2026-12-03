SCORE = ["fn_803F3564"]
OLD = """        mpv = w->mpv;
        hn->tm.tc3c = info->tc;
        rec.data = info->data;
        rec.len = info->len;
"""
ANCH = "s32 fn_803F3564(SfdMpvHn *hn) {\n"
INL = """static inline u8 *SfdMpvFrmDataX(SfdMpvFrmInfo *info) {
    return info->data;
}

"""
DECL = ANCH + "    u8 *d;\n"
V = {
    "a": (True, """        d = SfdMpvFrmDataX(info);
        mpv = w->mpv;
        hn->tm.tc3c = info->tc;
        rec.data = d;
        rec.len = info->len;
"""),
    "b": (True, """        mpv = w->mpv;
        d = SfdMpvFrmDataX(info);
        hn->tm.tc3c = info->tc;
        rec.data = d;
        rec.len = info->len;
"""),
    "c": (False, """        mpv = w->mpv;
        {
            u8 *d = SfdMpvFrmDataX(info);
            hn->tm.tc3c = info->tc;
            rec.data = d;
        }
        rec.len = info->len;
"""),
    "e": (False, """        mpv = w->mpv;
        {
            u8 * const d = info->data;
            hn->tm.tc3c = info->tc;
            rec.data = d;
        }
        rec.len = info->len;
"""),
    "f": (True, """        mpv = w->mpv;
        d = info->data;
        hn->tm.tc3c = info->tc;
        rec.data = d;
        rec.len = info->len;
"""),
}
REPL = {}
for k, (decl, body) in V.items():
    r = [(ANCH, INL + (DECL if decl else ANCH)), (OLD, body)]
    REPL[k] = r
