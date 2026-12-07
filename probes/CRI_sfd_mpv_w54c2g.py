import itertools
SCORE = ["fn_803F6DB8"]
OLD = """    SfdMpvWork *w = hn->work;
    void *mpv = w->mpv;
    s32 used;
    s32 res;
    s32 err;
    if (hn->tm.tcC0.x24 < hn->tm.tc118.x24) {
        hn->tm.tcEC = hn->tm.tcC0;
    }
"""
W = "    { SfdMpvTc *p = &hn->tm.%s; %s = p++; }\n"
D = {"src": "    SfdMpvTc *src;\n", "dst": "    SfdMpvTc *dst;\n", "w": "    SfdMpvWork *w;\n", "mpv": "    void *mpv;\n"}
def body(order):
    s = "".join(D[x] for x in order)
    s += "    s32 used;\n    s32 res;\n    s32 err;\n"
    s += "    w = hn->work;\n    mpv = w->mpv;\n" + W % ("tcC0", "src") + W % ("tcEC", "dst")
    s += "    if (hn->tm.tcC0.x24 < hn->tm.tc118.x24) {\n        *dst = *src;\n    }\n"
    return s
R2 = ("        return fn_803F47F4(hn, sj);\n", "        err = fn_803F47F4(hn, sj);\n        goto end;\n")
MO = """s32 fn_803F6DB8(SfdMpvHn *hn, s32 len, s32 code, s32 flag, s32 *more) {
    SfdMpvWork *w;
"""
MN = """s32 fn_803F6DB8(SfdMpvHn *hn, s32 len, s32 code, s32 flag, s32 *more) {
"""
MO2 = """    s32 n;
    *more = 0;
    w = hn->work;"""
MN2 = """    s32 n;
    SfdMpvWork *w;
    *more = 0;
    w = hn->work;"""
REPL = {}
for order in itertools.permutations(["src", "dst", "w", "mpv"]):
    k = "".join(x[0] for x in order)
    REPL["a" + k] = [(OLD, body(order)), R2]
    REPL["b" + k] = [(OLD, body(order)), R2, (MO, MN), (MO2, MN2)]
