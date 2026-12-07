SCORE = ["fn_803F4084"]
FN = "s32 fn_803F4084(SfdMpvHn *hn) {\n"
INL = """static inline SfdMpvWork *SfdMpvWorkE1(SfdMpvHn *hn) {
    if (0) {
        return NULL;
    }
    return &hn->mpvwork;
}

static inline SfdMpvWork *SfdMpvWorkE2(SfdMpvHn *hn) {
    SfdMpvWork *r;
    r = &hn->mpvwork;
    if (r == NULL) {
        return NULL;
    }
    return r;
}

static inline SfdMpvWork *SfdMpvWorkE3(SfdMpvHn *hn) {
    SfdMpvWork *r = NULL;
    r = &hn->mpvwork;
    return r;
}

"""
A = "    w = &hn->mpvwork;\n"
V = {
 "E1": "    w = SfdMpvWorkE1(hn);\n",
 "E2": "    w = SfdMpvWorkE2(hn);\n",
 "E3": "    w = SfdMpvWorkE3(hn);\n",
 "E0": A,
}
BOLD = """    b->buf = buf;
    b->count = count;
    b->size = size;
    b->pair[0].p = buf;
    buf += size;
"""
SBUF = {
 "s0": [],
 "s1": [("    SfdMpvBuf *b = &hn->work->bufs;\n    s32 i;\n    if (buf == NULL", "    SfdMpvBuf *b = &hn->work->bufs;\n    s32 i;\n    u8 *p = buf;\n    if (p == NULL"),
        (BOLD, BOLD.replace("buf;", "p;").replace("buf +=", "p +=")), ("        b->pair[i + 1].p = buf;\n        buf += size;", "        b->pair[i + 1].p = p;\n        p += size;")],
}
REPL = {}
for k, v in V.items():
    for s, sr in SBUF.items():
        REPL[k + s] = [(FN, INL + FN), (A, v)] + sr
