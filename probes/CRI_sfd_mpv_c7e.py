SCORE = ["fn_803F83FC"]
A = """    SfdMpvBuf *b = &hn->work->bufs;
    s32 i;
    s32 n;"""
B = """    b->pair[0].p = buf;
    buf += size;
    b->pair[0].len = 0;
    n = count - 1;
"""
REPL = {}
REPL["a"] = [(A, """    SfdMpvBuf *b = &hn->work->bufs;
    s32 n;
    s32 i;""")]
REPL["b"] = [(B, """    n = count - 1;
    b->pair[0].p = buf;
    buf += size;
    b->pair[0].len = 0;
""")]
REPL["c"] = [(A, """    s32 i;
    s32 n;
    SfdMpvBuf *b = &hn->work->bufs;""")]
REPL["d"] = [(A, """    s32 n;
    s32 i;
    SfdMpvBuf *b = &hn->work->bufs;""")]
REPL["e"] = [(B, """    b->pair[0].p = buf;
    b->pair[0].len = 0;
    buf += size;
    n = count - 1;
""")]
REPL["f"] = REPL["a"] + REPL["b"]
REPL["g"] = REPL["a"] + REPL["e"]
C = """    b->buf = buf;
    b->count = count;
    b->size = size;
    b->pair[0].p = buf;
    buf += size;
    b->pair[0].len = 0;
    n = count - 1;
    for (i = 0; i < ((n < 16) ? n : 16); i++) {
        b->pair[i + 1].p = buf;
        buf += size;
        b->pair[i + 1].len = 0;
    }"""
Cp = C.replace("    buf += size;\n    b->pair[0].len", "    p = buf + size;\n    b->pair[0].len").replace("pair[i + 1].p = buf;\n        buf += size;", "pair[i + 1].p = p;\n        p += size;")
for name, decl in (("p1", "    SfdMpvBuf *b = &hn->work->bufs;\n    s32 i;\n    u8 *p;\n    s32 n;"),
                   ("p2", "    SfdMpvBuf *b = &hn->work->bufs;\n    u8 *p;\n    s32 i;\n    s32 n;"),
                   ("p3", "    SfdMpvBuf *b = &hn->work->bufs;\n    s32 i;\n    s32 n;\n    u8 *p;"),
                   ("p4", "    u8 *p;\n    SfdMpvBuf *b = &hn->work->bufs;\n    s32 i;\n    s32 n;")):
    REPL[name] = [(A, decl), (C, Cp)]
