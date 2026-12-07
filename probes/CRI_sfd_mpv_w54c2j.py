SCORE = ["fn_803F4084"]
O1 = """    w = &hn->mpvwork;
    hn->work = w;
    if ((err = fn_803F3CF4(hn, w)) != 0) {"""
O2 = """    w->mpv = mpv;
    if (fn_803F9BE0() != 0) {
        SfdMpvSetBufLib("""
REPL = {
 "A": [(O1, """    hn->work = &hn->mpvwork;
    if ((err = fn_803F3CF4(hn, &hn->mpvwork)) != 0) {"""), (O2, O2.replace("w->mpv", "hn->mpvwork.mpv"))],
 "B": [(O1, """    hn->work = &hn->mpvwork;
    if ((err = fn_803F3CF4(hn, &hn->mpvwork)) != 0) {"""), (O2, O2.replace("w->mpv", "(&hn->mpvwork)->mpv"))],
 "C": [(O1, """    hn->work = w = &hn->mpvwork;
    if ((err = fn_803F3CF4(hn, w)) != 0) {""")],
 "D": [(O1, """    hn->work = &hn->mpvwork;
    w = &hn->mpvwork;
    if ((err = fn_803F3CF4(hn, w)) != 0) {""")],
}
D = REPL["D"]
F0 = "s32 fn_803F4084(SfdMpvHn *hn) {"
I0 = "static inline s32 SfdMpvSetBufLib(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {"
F1 = "static inline s32 SfdMpvFrmLess("
REPL = {}
for pn, p in [("lt", "opt_lifetimes off"), ("pr", "opt_propagation off"), ("ltpr", "opt_lifetimes off\n#pragma opt_propagation off"), ("cs", "opt_common_subs off"), ("da", "opt_dead_assignments off")]:
    REPL["F" + pn] = D + [(F0, "#pragma push\n#pragma " + p + "\n" + F0), ("        SfdMpvSetBufLib(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);\n    }\n    return 0;\n}\n", "        SfdMpvSetBufLib(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);\n    }\n    return 0;\n}\n#pragma pop\n")]
    REPL["I" + pn] = D + [(I0, "#pragma push\n#pragma " + p + "\n" + I0), (F1, "#pragma pop\n" + F1)]
import itertools as _it
_L = open("src/CRI/sfd_mpv.c").read().split(chr(10))
_n = [i for i, l in enumerate(_L) if l.startswith("static inline s32 SfdMpvSetBufLib")][0]
_e = _L.index("}", _n)
OLDI = chr(10).join(_L[_n:_e + 1]) + chr(10)
_body_lib = chr(10).join(_L[_n + 3:_e + 1]) + chr(10)
_n2 = [i for i, l in enumerate(_L) if l.startswith("static inline s32 SfdMpvSetBuf(")][0]
_e2 = _L.index("}", _n2)
_body_p = chr(10).join(_L[_n2 + 4:_e2 + 1]) + chr(10)
DL = {"b": "    SfdMpvBuf *b = &hn->work->bufs;\n", "i": "    s32 i;\n", "p": "    u8 *p;\n"}
REPL = {}
for order in _it.permutations("bip"):
    REPL["P" + "".join(order)] = D + [(OLDI, _L[_n] + chr(10) + "".join(DL[x] for x in order) + _body_p)]
for order in _it.permutations("bi"):
    REPL["Q" + "".join(order)] = D + [(OLDI, _L[_n] + chr(10) + "".join(DL[x] for x in order) + _body_lib)]
import re as _re
DL["q"] = "    u8 *q = buf;\n"
_bq = _re.sub("(?<!->)" + chr(92) + "bbuf" + chr(92) + "b", "q", _body_p)
_bq = _bq.replace("if (q == NULL || count == 0", "if (buf == NULL || count == 0")
_bq2 = _re.sub("(?<!->)" + chr(92) + "bbuf" + chr(92) + "b", "q", _body_p)
REPL = {}
for order in _it.permutations("bipq"):
    if order.index("b") > order.index("q") and False:
        continue
    k = "".join(order)
    REPL["R" + k] = D + [(OLDI, _L[_n] + chr(10) + "".join(DL[x] for x in order) + _bq)]
    REPL["S" + k] = D + [(OLDI, _L[_n] + chr(10) + "".join(DL[x] for x in order) + _bq2)]
