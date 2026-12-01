SCORE = ["fn_803F4084", "fn_803F83FC"]
A = """    SfdMpvBuf *b = &hn->work->bufs;
    s32 i;
    s32 n;"""
REPL = {}
REPL["a"] = [(A, """    SfdMpvBuf *b = &hn->work->bufs;
    s32 i;""")]
REPL["b"] = [(A, """    s32 i;
    SfdMpvBuf *b = &hn->work->bufs;""")]
REPL["c"] = [(A, """    SfdMpvBuf *b;
    s32 i;"""), ("    if (buf == NULL || count == 0 || size == 0) {\n        SfdMpvClrBuf(b);", "    b = &hn->work->bufs;\n    if (buf == NULL || count == 0 || size == 0) {\n        SfdMpvClrBuf(b);")]
REPL["d"] = [(A, """    s32 i;
    SfdMpvBuf *b;"""), ("    if (buf == NULL || count == 0 || size == 0) {\n        SfdMpvClrBuf(b);", "    b = &hn->work->bufs;\n    if (buf == NULL || count == 0 || size == 0) {\n        SfdMpvClrBuf(b);")]
