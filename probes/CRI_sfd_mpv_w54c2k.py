import itertools as _it
SCORE = ["fn_803F4084", "fn_803F83FC"]
_L = open("src/CRI/sfd_mpv.c").read().split(chr(10))
_n = [i for i, l in enumerate(_L) if l.startswith("static inline s32 SfdMpvSetBuf(")][0]
_e = _L.index("}", _n)
OLD = chr(10).join(_L[_n:_e + 1]) + chr(10)
BODY = """    if (buf == NULL || count == 0 || size == 0) {
        SfdMpvClrBuf(b);
        return 0;
    }
    if (count < hn->x02C + 3) {
        return fn_803F1478(hn, 0xFF000F1D);
    }
    b->buf = buf;
    b->count = count;
    b->size = size;
    b->pair[0].p = buf;
    buf += size;
    b->pair[0].len = 0;
    count--;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = buf;
        buf += size;
        b->pair[i + 1].len = 0;
    }
    return 0;
}
"""
DL = {"b": "    SfdMpvBuf *b = &hn->work->bufs;\n", "i": "    s32 i;\n"}
REPL = {}
for order in _it.permutations("bi"):
    REPL["Q" + "".join(order)] = [(OLD, _L[_n] + chr(10) + "".join(DL[x] for x in order) + BODY)]
for pn, p in [("lt", "opt_lifetimes off"), ("pr", "opt_propagation off"), ("ltpr", "opt_lifetimes off\n#pragma opt_propagation off")]:
    REPL["Qbi" + pn] = [(OLD, "#pragma push\n#pragma " + p + "\n" + _L[_n] + chr(10) + DL["b"] + DL["i"] + BODY + "#pragma pop\n")]
