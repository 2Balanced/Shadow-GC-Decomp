SCORE = ["fn_803F4084"]
FN = "s32 fn_803F4084(SfdMpvHn *hn) {\n"
INL = """static inline SfdMpvWork *SfdMpvWorkE1(SfdMpvHn *hn) {
    if (0) {
        return NULL;
    }
    return &hn->mpvwork;
}

"""
A = "    w = &hn->mpvwork;\n"
BOLD = """    b->buf = buf;
    b->count = count;
    b->size = size;
    b->pair[0].p = buf;
    buf += size;
"""
LOOP = "        b->pair[i + 1].p = buf;\n        buf += size;"
HEAD = "    SfdMpvBuf *b = &hn->work->bufs;\n    s32 i;\n    if (buf == NULL"
def body(assign_at):
    r = [(HEAD, "    SfdMpvBuf *b = &hn->work->bufs;\n    s32 i;\n    u8 *p" + (" = buf" if assign_at == "decl" else "") + ";\n    if (buf == NULL"),
         (BOLD, ("    p = buf;\n" if assign_at == "after" else "") + BOLD.replace("buf;", "p;").replace("buf +=", "p +=").replace("b->buf = p;", "b->buf = buf;" if assign_at == "afterbuf" else "b->buf = p;")),
         (LOOP, LOOP.replace("buf", "p"))]
    if assign_at == "afterbuf":
        r[1] = (BOLD, "    b->buf = buf;\n    p = buf;\n" + BOLD.replace("    b->buf = buf;\n", "").replace("buf;", "p;").replace("buf +=", "p +="))
    return r
REPL = {}
for k, v in {"w0": A, "w1": "    w = SfdMpvWorkE1(hn);\n"}.items():
    for a in ["decl", "after", "afterbuf"]:
        for pr in [None, "opt_propagation", "opt_lifetimes"]:
            pre = ("#pragma %s off\n" % pr) if pr else ""
            post = ("#pragma %s reset\n" % pr) if pr else ""
            NX = "static inline s32 SfdMpvChkPrm(SfdMpvPrm *prm) {\n"
            REPL[k + a + (pr[4:8] if pr else "")] = [(FN, INL + pre + FN), (A, v), (NX, post + NX)] + body(a)
