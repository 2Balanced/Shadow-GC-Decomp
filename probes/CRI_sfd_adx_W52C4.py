SCORE = ["fn_803EDED0"]
LOOP = """    len -= 18;
    for (i = 0; i < len; i += 18) {
        if (fn_803A8DA8(p, lbl_80518598, 18) != 0) {
            work->read = fn_803EE000;
            break;
        }
        p += 18;
    }
"""
ANCH = "void fn_803EDED0(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out) {\n"
PL = ("    u8 *p = buf;\n    *out = 0;", "    *out = 0;")
def inl(params, call, plocal=False, sub=True):
    body = "static inline s32 SfdAdxSkipPad(%s) {\n    s32 i;\n" % params
    if plocal:
        body += "    u8 *p = buf;\n"
    lp = LOOP if sub else LOOP.replace("    len -= 18;\n", "")
    body += lp + "    return i;\n}\n\n"
    r = [(LOOP, ("" if sub else "    len -= 18;\n") + "    i = %s;\n" % call), (ANCH, body + ANCH)]
    return r
REPL = {}
REPL["base"] = []
REPL["a"] = inl("SfdAdxWork *work, u8 *p, s32 len", "SfdAdxSkipPad(work, p, len)")
REPL["b"] = inl("u8 *p, s32 len, SfdAdxWork *work", "SfdAdxSkipPad(p, len, work)")
REPL["c"] = inl("SfdAdxWork *work, u8 *buf, s32 len", "SfdAdxSkipPad(work, buf, len)", plocal=True) + [PL]
REPL["d"] = inl("u8 *buf, s32 len, SfdAdxWork *work", "SfdAdxSkipPad(buf, len, work)", plocal=True) + [PL]
REPL["e"] = inl("SfdAdxWork *work, u8 *p, s32 len", "SfdAdxSkipPad(work, buf, len)") + [PL]
REPL["f"] = inl("u8 *p, s32 len, SfdAdxWork *work", "SfdAdxSkipPad(buf, len, work)") + [PL]
REPL["g"] = inl("SfdAdxWork *work, u8 *p, s32 len", "SfdAdxSkipPad(work, buf, len)", sub=False) + [PL]
REPL["h"] = inl("SfdAdxWork *work, u8 *p, s32 len", "SfdAdxSkipPad(work, p, len)", sub=False)
OLD = open("src/CRI/sfd_adx.c", encoding="utf-8").read().replace("\r\n", "\n")
_s = OLD.index(ANCH)
_e = OLD.index("\n}\n", _s) + 3
F0 = OLD[_s:_e]
BODY = F0.replace(ANCH, "static inline void SfdAdxSkipBody(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out) {\n")
REPL["whole"] = [(F0, BODY + "\n" + ANCH + "    SfdAdxSkipBody(hn, buf, len, out);\n}\n")]
REPL["whole2"] = [(F0, BODY.replace("SfdAdxSkipBody(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out)", "SfdAdxSkipBody(s32 len, SfdAdxHn *hn, u8 *buf, s32 *out)") + "\n" + ANCH + "    SfdAdxSkipBody(len, hn, buf, out);\n}\n")]
LB = F0.replace(ANCH, "static inline void SfdAdxSkipBody(SfdAdxHn *hn, u8 *buf, s32 *out, s32 len) {\n")
REPL["whole3"] = [(F0, LB + "\n" + ANCH + "    SfdAdxSkipBody(hn, buf, out, len);\n}\n")]
L1 = "    len -= 18;\n    for (i = 0; i < len; i += 18) {\n"
REPL["cond"] = [(L1, "    for (i = 0; i < len - 18; i += 18) {\n")]
REPL["eq"] = [(L1, "    len = len - 18;\n    for (i = 0; i < len; i += 18) {\n")]
REPL["n1"] = [(L1, "    n = len - 18;\n    for (i = 0; i < n; i += 18) {\n"), ("    s32 err;\n", "    s32 err;\n    s32 n;\n")]
REPL["n2"] = [(L1, "    n = len - 18;\n    for (i = 0; i < n; i += 18) {\n"), ("    s32 i;\n", "    s32 n;\n    s32 i;\n")]
REPL["n3"] = [(L1, "    n = len - 18;\n    for (i = 0; i < n; i += 18) {\n"), ("    SfdAdxSkipBody", "    SfdAdxSkipBody"), ("    u8 *p = buf;\n    *out = 0;", "    u8 *p = buf;\n    s32 n;\n    *out = 0;")]
REPL["i18"] = [(L1, "    for (i = 18; i < len; i += 18) {\n"), ("    *out = i;\n    hn->total += i;\n", "    i -= 18;\n    *out = i;\n    hn->total += i;\n")]
REPL["pre"] = [(L1, "    for (i = 0, len -= 18; i < len; i += 18) {\n")]
D0 = "    s32 i;\n    s32 nch;\n    s32 err;\n    u8 *p = buf;\n    *out = 0;\n"
NL = "    n = len - 18;\n    for (i = 0; i < n; i += 18) {\n"
REPL["n1"] = [(L1, NL), (D0, D0.replace("    u8 *p", "    s32 n;\n    u8 *p"))]
REPL["n2"] = [(L1, NL), (D0, "    s32 n;\n" + D0)]
REPL["n3"] = [(L1, NL), (D0, D0.replace("    *out = 0;\n", "    s32 n;\n    *out = 0;\n"))]
REPL["n4"] = [(L1, NL), (D0, D0.replace("    s32 nch;\n", "    s32 n;\n    s32 nch;\n"))]
REPL["n5"] = [(L1, "    {\n        s32 n = len - 18;\n        for (i = 0; i < n; i += 18) {\n            if (fn_803A8DA8(p, lbl_80518598, 18) != 0) {\n                work->read = fn_803EE000;\n                break;\n            }\n            p += 18;\n        }\n    }\n    if (0) {\n")]
PI = "static inline void SfdAdxSkipPad(SfdAdxWork *work, u8 *p, s32 len, s32 *pi) {\n    len -= 18;\n    for (*pi = 0; *pi < len; *pi += 18) {\n        if (fn_803A8DA8(p, lbl_80518598, 18) != 0) {\n            work->read = fn_803EE000;\n            break;\n        }\n        p += 18;\n    }\n}\n\n"
REPL["pi"] = [(LOOP, "    SfdAdxSkipPad(work, p, len, &i);\n"), (ANCH, PI + ANCH)]
LN = "static inline s32 SfdAdxLen(s32 len) {\n    len -= 18;\n    return len;\n}\n\n"
REPL["ln1"] = [(L1, "    len = SfdAdxLen(len);\n    for (i = 0; i < len; i += 18) {\n"), (ANCH, LN + ANCH)]
REPL["ln2"] = [(L1, "    for (i = 0; i < SfdAdxLen(len); i += 18) {\n"), (ANCH, LN + ANCH)]
REPL["ln3"] = [(L1, "    n = SfdAdxLen(len);\n    for (i = 0; i < n; i += 18) {\n"), (ANCH, LN + ANCH), (D0, "    s32 n;\n" + D0)]
LP = "static inline void SfdAdxSub(s32 *len) {\n    *len -= 18;\n}\n\n"
REPL["lp"] = [(L1, "    SfdAdxSub(&len);\n    for (i = 0; i < len; i += 18) {\n"), (ANCH, LP + ANCH)]
W0 = ("void fn_803EDED0(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out) {\n    SfdAdxWork *work = hn->work;\n", "void fn_803EDED0(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out) {\n    SfdAdxWork *work;\n")
REPL["pi2"] = [(LOOP, "    SfdAdxSkipPad(work, p, len, &i);\n"), W0, ("    u8 *p = buf;\n    *out = 0;\n", "    u8 *p = buf;\n    *out = 0;\n    work = hn->work;\n"), (ANCH, PI + ANCH)]
