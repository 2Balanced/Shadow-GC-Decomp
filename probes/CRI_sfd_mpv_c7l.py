SCORE = ["fn_803F4084", "fn_803F83FC"]
A = """    SfdMpvBuf *b = &hn->work->bufs;
    s32 i;
    s32 n;"""
L = """    b->pair[0].p = buf;
    buf += size;
    b->pair[0].len = 0;
    count--;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = buf;
        buf += size;
        b->pair[i + 1].len = 0;
    }"""
Lp = L.replace("    buf += size;\n    b->pair[0].len", "    p = buf + size;\n    b->pair[0].len").replace("pair[i + 1].p = buf;\n        buf += size;", "pair[i + 1].p = p;\n        p += size;")
REPL = {}
for k, d in (("1", "    SfdMpvBuf *b = &hn->work->bufs;\n    s32 i;\n    u8 *p;"), ("2", "    SfdMpvBuf *b = &hn->work->bufs;\n    u8 *p;\n    s32 i;"), ("3", "    u8 *p;\n    SfdMpvBuf *b = &hn->work->bufs;\n    s32 i;"), ("4", "    s32 i;\n    SfdMpvBuf *b = &hn->work->bufs;\n    u8 *p;")):
    REPL["p" + k] = [(A, d), (L, Lp)]
