SCORE = ["fn_803F6DB8"]
_L = open("src/CRI/sfd_mpv.c").read().split(chr(10))
_n = [i for i, l in enumerate(_L) if l.startswith("static inline s32 SfdMpvSkipDec")][0]
OLD = chr(10).join(_L[_n:_n + 45]) + chr(10)
REST = chr(10).join(_L[_n + 9:_n + 44]) + chr(10)   # from 'used = ...' to 'return 0;'
HD = "static inline s32 SfdMpvSkipDec(SfdMpvHn *hn, SfdSj *sj) {" + chr(10)
P1 = "    { SfdMpvTc *p = &hn->tm.tcC0; src = p++; }\n"
P2 = "    { SfdMpvTc *p = &hn->tm.tcEC; dst = p++; }\n"
IF = "    if (hn->tm.tcC0.x24 < hn->tm.tc118.x24) {\n        *dst = *src;\n    }\n"
def ind(s):
    return "".join(("    " + l if l else l) + chr(10) for l in s.rstrip(chr(10)).split(chr(10)))
V = {}
V["m1"] = HD + "    SfdMpvTc *src;\n    SfdMpvTc *dst;\n    SfdMpvWork *w = hn->work;\n" + P1 + "    {\n        void *mpv = w->mpv;\n        s32 used;\n        s32 res;\n        s32 err;\n" + ind(P2 + IF + REST) + "    }\n}\n"
V["m2"] = HD + "    SfdMpvTc *src;\n    SfdMpvTc *dst;\n    SfdMpvWork *w = hn->work;\n    s32 used;\n    s32 res;\n    s32 err;\n" + P1 + "    {\n        void *mpv = w->mpv;\n" + ind(P2 + IF + REST) + "    }\n}\n"
V["m3"] = HD + "    SfdMpvTc *src;\n    SfdMpvTc *dst;\n    SfdMpvWork *w = hn->work;\n    void *mpv;\n    s32 used;\n    s32 res;\n    s32 err;\n" + P1 + "    { void *m = w->mpv; mpv = m; }\n" + P2 + IF + REST + "}\n"
V["m4"] = HD + "    SfdMpvTc *src;\n    SfdMpvTc *dst;\n    SfdMpvWork *w;\n    void *mpv;\n    s32 used;\n    s32 res;\n    s32 err;\n" + P1 + "    w = hn->work;\n    { void *m = w->mpv; mpv = m; }\n" + P2 + IF + REST + "}\n"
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
for k, v in V.items():
    REPL["a" + k] = [(OLD, v), R2]
    REPL["b" + k] = [(OLD, v), R2, (MO, MN), (MO2, MN2)]
MN3 = """s32 fn_803F6DB8(SfdMpvHn *hn, s32 len, s32 code, s32 flag, s32 *more) {
    s32 err;
    SfdSj *sj;
    SfdMpvWork *w;
    SfdMpvTc *tc;
"""
MO3 = """s32 fn_803F6DB8(SfdMpvHn *hn, s32 len, s32 code, s32 flag, s32 *more) {
    SfdMpvWork *w;
    s32 err;
    SfdSj *sj;
    SfdMpvTc *tc;
"""
for k, v in V.items():
    REPL["c" + k] = [(OLD, v), R2, (MO3, MN3)]
_D0 = """    SfdMpvWork *w;
    s32 err;
    SfdSj *sj;
    SfdMpvTc *tc;
    SfdSj *s;
    SfdChunk cd;
    SfdChunk ck;
    s32 res;
    s32 n;
"""
_others = ["    s32 err;\n", "    SfdSj *sj;\n", "    SfdSj *s;\n", "    SfdChunk cd;\n", "    SfdChunk ck;\n", "    s32 res;\n", "    s32 n;\n"]
REPL2 = {}
for wi in range(8):
    for ti in range(9):
        l = list(_others)
        l.insert(wi, "    SfdMpvWork *w;\n")
        l.insert(ti, "    SfdMpvTc *tc;\n")
        REPL2["p%d%d" % (wi, ti)] = [(V["m3"] and OLD, V["m3"]), R2, (_D0, "".join(l))]
REPL = REPL2
SO = ("        for (;;) {\n            s = sj;\n", "        s = sj;\n        for (;;) {\n")
REPL = {"s_base": [(OLD, V["m3"]), R2, SO]}
for k in ["p00", "p07", "p70", "p33", "p34", "p43"]:
    REPL["s_" + k] = REPL2[k] + [SO]
import itertools as _it
_ST = {"s": P1, "d": P2, "w": "    w = hn->work;\n", "m": "    { void *m = w->mpv; mpv = m; }\n", "M": "    mpv = w->mpv;\n"}
_BASE = REPL2["p33"][2]
REPL = {}
for perm in _it.permutations("sdwm"):
    if perm.index("w") > perm.index("m"):
        continue
    for mm in "mM":
        body = HD + "    SfdMpvTc *src;\n    SfdMpvTc *dst;\n    SfdMpvWork *w;\n    void *mpv;\n    s32 used;\n    s32 res;\n    s32 err;\n"
        body += "".join(_ST[x if x != "m" else mm] for x in perm) + IF + REST + "}\n"
        REPL["o" + "".join(perm) + mm] = [(OLD, body), R2, _BASE, SO]
REPL = {}
for perm in ["wsd", "swd", "sdw", "wds", "dws", "dsw"]:
    for ci, cond in enumerate(["src->x24 < hn->tm.tc118.x24", "hn->tm.tcC0.x24 < hn->tm.tc118.x24"]):
        body = HD + "    SfdMpvTc *src;\n    SfdMpvTc *dst;\n    SfdMpvWork *w;\n    void *mpv;\n    s32 used;\n    s32 res;\n    s32 err;\n"
        body += "".join(_ST[x] for x in perm) + "    if (" + cond + ") {\n        *dst = *src;\n    }\n    mpv = w->mpv;\n" + REST + "}\n"
        REPL["q" + perm + str(ci)] = [(OLD, body), R2, _BASE, SO]
REPL = {}
for perm in _it.permutations("sdwM"):
    if perm.index("w") > perm.index("M"):
        continue
    body = HD + "    SfdMpvTc *src;\n    SfdMpvTc *dst;\n    SfdMpvWork *w;\n    void *mpv;\n    s32 used;\n    s32 res;\n    s32 err;\n"
    body += "".join(_ST[x] for x in perm) + "    if (src->x24 < hn->tm.tc118.x24) {\n        *dst = *src;\n    }\n" + REST + "}\n"
    REPL["r" + "".join(perm)] = [(OLD, body), R2, _BASE, SO]
