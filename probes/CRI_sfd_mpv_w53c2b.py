SCORE = ["fn_803F3564"]
OLD = """        mpv = w->mpv;
        hn->tm.tc3c = info->tc;
        rec.data = info->data;
        rec.len = info->len;
"""
INL = """static inline u8 *SfdMpvDataX(SfdMpvFrmInfo *info) {
    u8 *p = info->data;
    return p;
}

static inline void SfdMpvTakeX(SfdMpvHn *hn, SfdMpvFrmInfo *info, SfdMpvRec *rec) {
    u8 *p = info->data;
    hn->tm.tc3c = info->tc;
    rec->data = p;
    rec->len = info->len;
}

static inline void SfdMpvTakeY(SfdMpvHn *hn, SfdMpvFrmInfo *info, SfdMpvRec *rec) {
    u8 *p;
    hn->tm.tc3c = info->tc;
    p = info->data;
    rec->data = p;
    rec->len = info->len;
}

static inline void SfdMpvTakeZ(SfdMpvHn *hn, SfdMpvFrmInfo *info, SfdMpvRec *rec) {
    hn->tm.tc3c = info->tc;
    rec->data = info->data;
    rec->len = info->len;
}

"""
V = {
    "g": """        mpv = w->mpv;
        hn->tm.tc3c = info->tc;
        rec.data = SfdMpvDataX(info);
        rec.len = info->len;
""",
    "h": """        mpv = w->mpv;
        SfdMpvTakeX(hn, info, &rec);
""",
    "i": """        mpv = w->mpv;
        SfdMpvTakeY(hn, info, &rec);
""",
    "j": """        mpv = w->mpv;
        SfdMpvTakeZ(hn, info, &rec);
""",
    "k": """        SfdMpvTakeX(hn, info, &rec);
        mpv = w->mpv;
""",
    "l": """        mpv = w->mpv;
        {
            u8 *p = info->data;
            hn->tm.tc3c = info->tc;
            rec.data = p;
        }
        rec.len = info->len;
""",
}
ANCH = "s32 fn_803F3564(SfdMpvHn *hn) {\n"
REPL = {}
for k, body in V.items():
    REPL[k] = [(ANCH, INL + ANCH), (OLD, body)]
