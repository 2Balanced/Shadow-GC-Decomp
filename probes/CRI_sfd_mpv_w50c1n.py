SCORE = ["fn_803F3564"]
C = """    mpv = w->mpv;
    hn->tm.tc3c = info->tc;
    rec.data = info->data;
    rec.len = info->len;"""
REPL = {}
REPL["p1"] = [(C, """    mpv = w->mpv;
    rec.data = info->data;
    hn->tm.tc3c = info->tc;
    rec.len = info->len;""")]
REPL["p2"] = [(C, """    rec.data = info->data;
    mpv = w->mpv;
    hn->tm.tc3c = info->tc;
    rec.len = info->len;""")]
REPL["p3"] = [(C, """    mpv = w->mpv;
    rec.data = info->data;
    rec.len = info->len;
    hn->tm.tc3c = info->tc;""")]
