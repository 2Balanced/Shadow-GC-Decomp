# Wave 60 (C6): fn_8040A0E0. A generator for whole-function variants of the row tile; first sweep:
# opt_lifetimes off (retail's steps, copies and add order) with rows 2-4's words kept out of named
# variables (expanded inline locals / results), so that only row 1's words keep their mr copies.
import os
_SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), encoding="utf-8").read()
FN_HDR = "void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n"
_a0 = _SRC.find(FN_HDR)
if _a0 < 0:  # wave 62: the matched source has const parameters and a pragma push/pop round it
    _a0 = _SRC.index("#pragma push\n#pragma opt_lifetimes off\n"
                     "void fn_8040A0E0(const CftDst *dst, const CftArg *arg, const Uint8 *tbl) {\n")
_a1 = _SRC.index("\n}\n", _a0) + 3
if _SRC.startswith("#pragma pop\n", _a1):
    _a1 += len("#pragma pop\n")
# The function as the source has it now, with the wave 60 macro and pragma round it (replaced by
# every variant).
if "#define CFT_WORD" in _SRC[:_a0]:
    _a0 = _SRC.rindex("#define CFT_WORD", 0, _a0)
if _SRC.startswith("#pragma opt_lifetimes reset\n", _a1):
    _a1 += len("#pragma opt_lifetimes reset\n")
CUR = _SRC[_a0:_a1]
# The wave 59 function every generator below is written against (the source until wave 60).
CUR59 = ('void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n'
         '    Sint32 s3;\n'
         '    Uint8 *src;\n'
         '    Sint32 s2;\n'
         '    Sint32 y;\n'
         '    Sint32 bw;\n'
         '    Sint32 bh;\n'
         '    Sint32 pitch;\n'
         '    Uint32 *out;\n'
         '    Sint32 s1;\n'
         '    Sint32 next;\n'
         '    Sint32 s4;\n'
         '    Sint32 width;\n'
         '    Sint32 x, skip;\n'
         '    Uint32 a, b;\n'
         '    width = (Sint32)arg->f04;\n'
         '    bw = width / 4;\n'
         '    bh = (Sint32)arg->f08 / 4;\n'
         '    pitch = (Sint32)dst->f0C;\n'
         '    skip = ((Sint32)arg->f0C - width) / 4;\n'
         '    next = pitch * 3 + (pitch - width);\n'
         '    out = arg->f00;\n'
         '    src = dst->f00;\n'
         '    for (y = 0; y < bh; y++) {\n'
         '        x = 0;\n'
         '        while (x < bw) {\n'
         '            s1 = pitch - 4;\n'
         '            s2 = pitch - 4;\n'
         '            s3 = pitch - 4;\n'
         '            a = tbl[*src++] << 24;\n'
         '            a |= tbl[*src++] << 8;\n'
         '            b = tbl[*src++] << 24;\n'
         '            b |= tbl[*src++] << 8;\n'
         '            out[0] = out[0] & (a | 0xFF00FF);\n'
         '            out[1] = out[1] & (b | 0xFF00FF);\n'
         '            s1 += (Sint32)src;\n'
         '            a = (tbl[((Uint8 *)s1)[0]] << 24) | (tbl[((Uint8 *)s1)[1]] << 8);\n'
         '            b = (tbl[((Uint8 *)s1)[2]] << 24) | (tbl[((Uint8 *)s1)[3]] << 8);\n'
         '            out[2] = out[2] & (a | 0xFF00FF);\n'
         '            out[3] = out[3] & (b | 0xFF00FF);\n'
         '            s1 += 4;\n'
         '            s2 += s1;\n'
         '            a = (tbl[((Uint8 *)s2)[0]] << 24) | (tbl[((Uint8 *)s2)[1]] << 8);\n'
         '            b = (tbl[((Uint8 *)s2)[2]] << 24) | (tbl[((Uint8 *)s2)[3]] << 8);\n'
         '            out[4] = out[4] & (a | 0xFF00FF);\n'
         '            out[5] = out[5] & (b | 0xFF00FF);\n'
         '            s2 += 4;\n'
         '            s3 += s2;\n'
         '            a = (tbl[((Uint8 *)s3)[0]] << 24) | (tbl[((Uint8 *)s3)[1]] << 8);\n'
         '            b = (tbl[((Uint8 *)s3)[2]] << 24) | (tbl[((Uint8 *)s3)[3]] << 8);\n'
         '            out[6] = out[6] & (a | 0xFF00FF);\n'
         '            out[7] = out[7] & (b | 0xFF00FF);\n'
         '            s3 += 4;\n'
         '            s4 = pitch - 4;\n'
         '            s4 += s3;\n'
         '            src = (Uint8 *)(s4 - pitch * 4 + 4);\n'
         '            out += 16;\n'
         '            x++;\n'
         '        }\n'
         '        src += next;\n'
         '        out += skip * 16;\n'
         '    }\n'
         '}\n')
I = "            "
DECL = ("    Sint32 s3;\n    Uint8 *src;\n    Sint32 s2;\n    Sint32 y;\n    Sint32 bw;\n    Sint32 bh;\n    Sint32 pitch;\n"
        "    Uint32 *out;\n    Sint32 s1;\n    Sint32 next;\n    Sint32 s4;\n    Sint32 width;\n    Sint32 x, skip;\n    Uint32 a, b;\n")
PRE = ("    width = (Sint32)arg->f04;\n    bw = width / 4;\n    bh = (Sint32)arg->f08 / 4;\n    pitch = (Sint32)dst->f0C;\n"
       "    skip = ((Sint32)arg->f0C - width) / 4;\n    next = pitch * 3 + (pitch - width);\n    out = arg->f00;\n    src = dst->f00;\n")
LOOP0 = "    for (y = 0; y < bh; y++) {\n        x = 0;\n        while (x < bw) {\n"
LOOP1 = I + "out += 16;\n" + I + "x++;\n        }\n        src += next;\n        out += skip * 16;\n    }\n"
INIT = I + "s1 = pitch - 4;\n" + I + "s2 = pitch - 4;\n" + I + "s3 = pitch - 4;\n"


def row1():
    return (I + "a = tbl[*src++] << 24;\n" + I + "a |= tbl[*src++] << 8;\n" + I + "b = tbl[*src++] << 24;\n" +
            I + "b |= tbl[*src++] << 8;\n" + I + "out[0] = out[0] & (a | 0xFF00FF);\n" + I + "out[1] = out[1] & (b | 0xFF00FF);\n")


def rowpi(p, k):
    q = "*(Uint8 *)%s++" % p
    return (I + "a = (tbl[%s] << 24) | (tbl[%s] << 8);\n" % (q, q) + I + "b = (tbl[%s] << 24) | (tbl[%s] << 8);\n" % (q, q) +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) + I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))


def rowx(p, k):
    return (I + "a = (tbl[((Uint8 *)%s)[0]] << 24) | (tbl[((Uint8 *)%s)[1]] << 8);\n" % (p, p) +
            I + "b = (tbl[((Uint8 *)%s)[2]] << 24) | (tbl[((Uint8 *)%s)[3]] << 8);\n" % (p, p) +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) + I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))


def tile(row=rowx, first="s1 += (Sint32)src;\n", step=lambda v: I + "%s += 4;\n" % v,
         adv=lambda d, s: I + "%s += %s;\n" % (d, s), init=INIT, end=None, r1=row1):
    t = init + r1() + I + first
    vs = ["s1", "s2", "s3"]
    for k in range(1, 4):
        v = vs[k - 1]
        t += row(v, k)
        if step:
            t += step(v)
        if k < 3:
            t += adv(vs[k], v)
    if end is None:
        end = I + "s4 = pitch - 4;\n" + I + "s4 += s3;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n"
    return t + end


def fn(t, decl=DECL, pre=PRE, prag=(), helpers=""):
    body = FN_HDR + decl + pre + LOOP0 + t + LOOP1 + "}\n"
    if prag:
        body = ("#pragma push\n" + "".join("#pragma %s off\n" % p for p in prag) + body + "#pragma pop\n")
    return helpers + body


def R(text):
    return [(CUR, text)]


assert fn(tile()) == CUR59, "generator out of step with the wave 59 function"
REV = lambda d, s: I + "%s = %s + %s;\n" % (d, s, d)
ENDR = I + "s4 = pitch - 4;\n" + I + "s4 = s3 + s4;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n"
LIFE = dict(row=rowpi, step=None, adv=REV, first="s1 = (Sint32)src + s1;\n", end=ENDR)

# Rows 2-4 through an inline returning the word (its result an expanded-inline temporary).
WORD = ("static inline Uint32 cft_word(const Uint8 *tbl, Sint32 p) {\n"
        "    return (tbl[((Uint8 *)p)[0]] << 24) | (tbl[((Uint8 *)p)[1]] << 8);\n}\n")
WORDL = ("static inline Uint32 cft_word(const Uint8 *tbl, Sint32 p) {\n    Uint32 w;\n"
         "    w = (tbl[((Uint8 *)p)[0]] << 24) | (tbl[((Uint8 *)p)[1]] << 8);\n    return w;\n}\n")


def rowW(p, k):
    return (I + "a = cft_word(tbl, %s);\n" % p + I + "b = cft_word(tbl, %s + 2);\n" % p +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) + I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1) +
            I + "%s += 4;\n" % p)


def rowWc(p, k):  # both stores in one comma statement: the inlines are expanded before it
    return (I + "out[%d] = out[%d] & (cft_word(tbl, %s) | 0xFF00FF), out[%d] = out[%d] & (cft_word(tbl, %s + 2) | 0xFF00FF);\n"
            % (2 * k, 2 * k, p, 2 * k + 1, 2 * k + 1, p) + I + "%s += 4;\n" % p)


REPL = {"cur": []}
REPL["life"] = R(fn(tile(**LIFE), prag=["opt_lifetimes"]))
REPL["lifeW"] = R(fn(tile(**dict(LIFE, row=rowW)), prag=["opt_lifetimes"], helpers=WORD))
REPL["lifeWL"] = R(fn(tile(**dict(LIFE, row=rowW)), prag=["opt_lifetimes"], helpers=WORDL))
REPL["lifeWc"] = R(fn(tile(**dict(LIFE, row=rowWc)), prag=["opt_lifetimes"], helpers=WORD))
REPL["lifeWcL"] = R(fn(tile(**dict(LIFE, row=rowWc)), prag=["opt_lifetimes"], helpers=WORDL))
SCORE = ["fn_8040A0E0"]
# Lifetimes on, post-increment rows, adds previous-row first, s2/s3 initialised as copies of s1.
INITH = I + "s1 = pitch - 4;\n" + I + "s2 = s1;\n" + I + "s3 = s1;\n"
REPL = {"cur": []}
REPL["pi_rev_h"] = R(fn(tile(**dict(LIFE, init=INITH))))
REPL["pi_rev"] = R(fn(tile(**LIFE)))
REPL["x_rev_h"] = R(fn(tile(row=rowx, first="s1 = (Sint32)src + s1;\n", adv=REV, end=ENDR, init=INITH)))
# Lifetimes off; rows 2-4's words from inlines whose source bytes are read with post-increments.
WREF = ("static inline Uint32 cft_word(const Uint8 *tbl, Sint32 *p) {\n    Uint32 w;\n"
        "    w = tbl[*(Uint8 *)(*p)++] << 24;\n    w |= tbl[*(Uint8 *)(*p)++] << 8;\n    return w;\n}\n")
WREF2 = ("static inline Uint32 cft_word(const Uint8 *tbl, Sint32 *p) {\n"
         "    return (tbl[*(Uint8 *)(*p)++] << 24) | (tbl[*(Uint8 *)(*p)++] << 8);\n}\n")
PACK = ("static inline Uint32 cft_pack(Uint32 lo, Uint32 hi) {\n    return (hi << 24) | (lo << 8);\n}\n")
PACK2 = ("static inline Uint32 cft_pack(Uint32 hi, Uint32 lo) {\n    return (hi << 24) | (lo << 8);\n}\n")


def rowWR(p, k):
    return (I + "a = cft_word(tbl, &%s);\n" % p + I + "b = cft_word(tbl, &%s);\n" % p +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) + I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))


def rowPK(p, k):
    q = "tbl[*(Uint8 *)%s++]" % p
    return (I + "a = cft_pack(%s, %s);\n" % (q, q) + I + "b = cft_pack(%s, %s);\n" % (q, q) +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) + I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))


REPL = {}
REPL["lWR"] = R(fn(tile(**dict(LIFE, row=rowWR)), prag=["opt_lifetimes"], helpers=WREF))
REPL["lWR2"] = R(fn(tile(**dict(LIFE, row=rowWR)), prag=["opt_lifetimes"], helpers=WREF2))
REPL["lPK"] = R(fn(tile(**dict(LIFE, row=rowPK)), prag=["opt_lifetimes"], helpers=PACK))
REPL["lPK2"] = R(fn(tile(**dict(LIFE, row=rowPK)), prag=["opt_lifetimes"], helpers=PACK2))
# Displacement rows (compact front-end blocks) with each step kept by a dead use.
DECLD = DECL + "    Uint32 d;\n"


def rowWd(p, k, dead="    d = (Uint32)%s & 1;\n"):
    return rowW(p, k) + I + dead.strip() % p + "\n"


def rowXd(p, k):
    return rowx(p, k) + I + "%s += 4;\n" % p + I + "d = (Uint32)%s & 1;\n" % p


REPL = {}
REPL["lWd"] = R(fn(tile(**dict(LIFE, row=rowWd)), decl=DECLD, prag=["opt_lifetimes", "opt_dead_assignments"], helpers=WORD))
REPL["lXd"] = R(fn(tile(**dict(LIFE, row=rowXd)), decl=DECLD, prag=["opt_lifetimes", "opt_dead_assignments"]))
REPL["nXd"] = R(fn(tile(**dict(LIFE, row=rowXd)), decl=DECLD, prag=["opt_dead_assignments"]))
REPL["nWd"] = R(fn(tile(**dict(LIFE, row=rowWd)), decl=DECLD, prag=["opt_dead_assignments"], helpers=WORD))
# Row pointers as Uint8 * (so that `*p++` is a load and an addi, as row 1's `*src++`).
DECLP = DECL.replace("    Sint32 s3;\n", "    Uint8 *s3;\n").replace("    Sint32 s2;\n", "    Uint8 *s2;\n").replace(
    "    Sint32 s1;\n", "    Uint8 *s1;\n").replace("    Sint32 s4;\n", "    Uint8 *s4;\n")
INITP = I + "s1 = (Uint8 *)(pitch - 4);\n" + I + "s2 = (Uint8 *)(pitch - 4);\n" + I + "s3 = (Uint8 *)(pitch - 4);\n"
REVP = lambda d, s: I + "%s = %s + (Sint32)%s;\n" % (d, s, d)
ENDP = I + "s4 = (Uint8 *)(pitch - 4);\n" + I + "s4 = s3 + (Sint32)s4;\n" + I + "src = s4 - pitch * 4 + 4;\n"
WREFP = ("static inline Uint32 cft_word(const Uint8 *tbl, Uint8 **p) {\n    Uint32 w;\n"
         "    w = tbl[*(*p)++] << 24;\n    w |= tbl[*(*p)++] << 8;\n    return w;\n}\n")
WREFP2 = ("static inline Uint32 cft_word(const Uint8 *tbl, Uint8 **p) {\n"
          "    return (tbl[*(*p)++] << 24) | (tbl[*(*p)++] << 8);\n}\n")
LIFEP = dict(row=rowWR, step=None, adv=REVP, first="s1 = src + (Sint32)s1;\n", end=ENDP, init=INITP)


def rowP(p, k):
    q = "*%s++" % p
    return (I + "a = tbl[%s] << 24;\n" % q + I + "a |= tbl[%s] << 8;\n" % q + I + "b = tbl[%s] << 24;\n" % q + I + "b |= tbl[%s] << 8;\n" % q +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) + I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))


REPL = {}
REPL["pWR"] = R(fn(tile(**LIFEP), decl=DECLP, prag=["opt_lifetimes"], helpers=WREFP))
REPL["pWR2"] = R(fn(tile(**LIFEP), decl=DECLP, prag=["opt_lifetimes"], helpers=WREFP2))
REPL["pP"] = R(fn(tile(**dict(LIFEP, row=rowP)), decl=DECLP, prag=["opt_lifetimes"]))
REPL["pPon"] = R(fn(tile(**dict(LIFEP, row=rowP)), decl=DECLP))
# Block split threshold: row 1 bytes without the clrlwi (count before the s3 add 101 -> 100, 99, ...).
def row1n(n, form="tbl[*(Uint8 *)src++]"):
    def f():
        qs = [form if i < n else "tbl[*src++]" for i in range(4)]
        return (I + "a = %s << 24;\n" % qs[0] + I + "a |= %s << 8;\n" % qs[1] + I + "b = %s << 24;\n" % qs[2] +
                I + "b |= %s << 8;\n" % qs[3] + I + "out[0] = out[0] & (a | 0xFF00FF);\n" + I + "out[1] = out[1] & (b | 0xFF00FF);\n")
    return f


REPL = {}
for n in range(1, 5):
    REPL["lWR_c%d" % n] = R(fn(tile(**dict(LIFE, row=rowWR, r1=row1n(n))), prag=["opt_lifetimes"], helpers=WREF))
    REPL["lWR_s%d" % n] = R(fn(tile(**dict(LIFE, row=rowWR, r1=row1n(n, "tbl[*(Uint8 *)((Sint32)src++)]"))), prag=["opt_lifetimes"], helpers=WREF))
# The step adds written before the row's stores (so that row 3's add stays in the long first block).
def tileB(row_words, row1w, which=(1, 2, 3), comma=False, init=INIT, end=ENDR):
    # row_words(p) -> text computing a and b; stores separate
    t = init + row1w
    st = lambda k: (I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) +
                    I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))
    adds = {1: "s1 = (Sint32)src + s1;", 2: "s2 = s1 + s2;", 3: "s3 = s2 + s3;"}
    vs = [None, "s1", "s2", "s3"]
    for k in range(0, 4):
        if k > 0:
            t += row_words(vs[k])
        if k + 1 in adds and k + 1 in which:
            if comma:
                t += st(k)[:-2] + ", " + adds[k + 1][:-1] + ";\n"
            else:
                t += I + adds[k + 1] + "\n" + st(k)
        else:
            t += st(k)
            if k + 1 in adds:
                t += I + adds[k + 1] + "\n"
    return t + end


R1W = (I + "a = tbl[*src++] << 24;\n" + I + "a |= tbl[*src++] << 8;\n" + I + "b = tbl[*src++] << 24;\n" + I + "b |= tbl[*src++] << 8;\n")
WR = lambda p: I + "a = cft_word(tbl, &%s);\n" % p + I + "b = cft_word(tbl, &%s);\n" % p
assert tileB(WR, R1W, which=()) == tile(**dict(LIFE, row=rowWR))
REPL = {}
REPL["bA"] = R(fn(tileB(WR, R1W), prag=["opt_lifetimes"], helpers=WREF))
REPL["b3"] = R(fn(tileB(WR, R1W, which=(3,)), prag=["opt_lifetimes"], helpers=WREF))
REPL["b23"] = R(fn(tileB(WR, R1W, which=(2, 3)), prag=["opt_lifetimes"], helpers=WREF))
REPL["c3"] = R(fn(tileB(WR, R1W, which=(3,), comma=True), prag=["opt_lifetimes"], helpers=WREF))
REPL["cA"] = R(fn(tileB(WR, R1W, comma=True), prag=["opt_lifetimes"], helpers=WREF))
# Grid: row-1 forms x word-inline forms, on b3 (row 3's add before its stores).
INL = {
    "W": WREF,
    "A": ("static inline Uint32 cft_word(const Uint8 *tbl, Sint32 *p) {\n    Uint32 hi, w;\n"
          "    hi = tbl[*(Uint8 *)(*p)++];\n    w = tbl[*(Uint8 *)(*p)++] << 8;\n    w |= hi << 24;\n    return w;\n}\n"),
    "B": ("static inline Uint32 cft_word(const Uint8 *tbl, Sint32 *p) {\n    Uint32 hi, lo;\n"
          "    hi = tbl[*(Uint8 *)(*p)++];\n    lo = tbl[*(Uint8 *)(*p)++];\n    return (hi << 24) | (lo << 8);\n}\n"),
    "C": ("static inline Uint32 cft_word(const Uint8 *tbl, Sint32 *p) {\n    Uint32 w;\n"
          "    w = tbl[*(Uint8 *)(*p)++] << 24;\n    return w | (tbl[*(Uint8 *)(*p)++] << 8);\n}\n"),
}
R1 = {
    "a": R1W,
    "c": (I + "x0 = tbl[*src++];\n" + I + "x1 = tbl[*src++];\n" + I + "x2 = tbl[*src++];\n" + I + "x3 = tbl[*src++];\n" +
          I + "a = x0 << 24;\n" + I + "a |= x1 << 8;\n" + I + "b = x2 << 24;\n" + I + "b |= x3 << 8;\n"),
    "d": (I + "a = tbl[*src++] << 24;\n" + I + "a = a | (tbl[*src++] << 8);\n" + I + "b = tbl[*src++] << 24;\n" + I + "b = b | (tbl[*src++] << 8);\n"),
    "e": (I + "a = (tbl[src[0]] << 24) | (tbl[src[1]] << 8);\n" + I + "b = (tbl[src[2]] << 24) | (tbl[src[3]] << 8);\n" + I + "src += 4;\n"),
}
DECLX = DECL + "    Uint32 x0, x1, x2, x3;\n"
REPL = {}
for rk, rv in R1.items():
    for ik, iv in INL.items():
        REPL["g_%s%s" % (rk, ik)] = R(fn(tileB(WR, rv, which=(3,)), decl=DECLX if rk == "c" else DECL, prag=["opt_lifetimes"], helpers=iv))
# Rows 2-4 with displacement loads (low byte first) through an inline, steps as statements.
INLD = {
    "hl": ("static inline Uint32 cft_word(const Uint8 *tbl, Sint32 p) {\n"
           "    return (tbl[((Uint8 *)p)[0]] << 24) | (tbl[((Uint8 *)p)[1]] << 8);\n}\n"),
    "lh": ("static inline Uint32 cft_word(const Uint8 *tbl, Sint32 p) {\n"
           "    return (tbl[((Uint8 *)p)[1]] << 8) | (tbl[((Uint8 *)p)[0]] << 24);\n}\n"),
}
STEPS = {
    "inc": lambda p: (I + "%s++;\n" % p) * 4,
    "add": lambda p: I + "%s += 4;\n" % p,
}
WD = lambda p: I + "a = cft_word(tbl, %s);\n" % p + I + "b = cft_word(tbl, %s + 2);\n" % p


def tileS(row1w, step, which=(3,)):
    t = INIT + row1w
    st = lambda k: (I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) +
                    I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))
    adds = {1: "s1 = (Sint32)src + s1;", 2: "s2 = s1 + s2;", 3: "s3 = s2 + s3;"}
    vs = [None, "s1", "s2", "s3"]
    for k in range(0, 4):
        if k > 0:
            t += WD(vs[k]) + step(vs[k])
        if k + 1 in adds and k + 1 in which:
            t += I + adds[k + 1] + "\n" + st(k)
        else:
            t += st(k)
            if k + 1 in adds:
                t += I + adds[k + 1] + "\n"
    return t + ENDR


REPL = {}
for ik, iv in INLD.items():
    for sk, sv in STEPS.items():
        REPL["s_%s_%s" % (ik, sk)] = R(fn(tileS(R1W, sv), prag=["opt_lifetimes"], helpers=iv))
REPL = {}
for ik, iv in INLD.items():
    REPL["p_%s" % ik] = R(fn(tileS(R1W, STEPS["add"]), prag=["opt_lifetimes", "opt_propagation"], helpers=iv))
    REPL["pn_%s" % ik] = R(fn(tileS(R1W, STEPS["add"]), prag=["opt_propagation"], helpers=iv))
# Results (wave 60, every variant above; rows = pprobe's diff rows against retail, lower is
# better; then the unit's two late constants, @108/@171 in retail and the current source):
# lifeW 81 @113/@176; lifeWL 81 @125/@188; cur 87 @108/@171; g_aC 96 @125/@188; g_dC 96 @125/@188;
# g_aB 99 @131/@194; g_dB 99 @131/@194; c3 101 @125/@188; cA 101 @125/@188; lWR 101 @125/@188;
# lWR_c1 101 @125/@188; lWR_c2 101 @125/@188; lWR_c3 101 @125/@188; lWR_c4 101 @125/@188;
# lWR_s1 101 @125/@188; lWR_s2 101 @125/@188; lWR_s3 101 @125/@188; lWR_s4 101 @125/@188;
# pWR 101 @125/@188; b23 103 @125/@188; b3 103 @125/@188; bA 103 @125/@188; g_aW 103 @125/@188;
# g_dW 103 @125/@188; lPK 103 @131/@194; lWd 106 @114/@177; lWR2 107 @113/@176; pWR2 107 @113/@176;
# lifeWc 109 @113/@176; lifeWcL 109 @125/@188; lXd 112 @107/@170; s_lh_add 117 @113/@176;
# s_lh_inc 117 @113/@176; g_aA 120 @131/@194; g_dA 120 @131/@194; s_hl_add 120 @113/@176;
# s_hl_inc 120 @113/@176; p_hl 130 @113/@176; lPK2 131 @131/@194; p_lh 132 @113/@176;
# pP 134 @104/@167; life 146 @104/@167; g_cC 158 @125/@188; nXd 159 @119/@182; pn_hl 159 @123/@186;
# pn_lh 159 @123/@186; nWd 164 @126/@189; g_eC 168 @125/@188; pi_rev 170 @114/@177;
# pi_rev_h 170 @114/@177; g_cB 171 @131/@194; g_eB 173 @131/@194; g_cA 178 @131/@194;
# x_rev_h 179 @112/@175; g_eA 181 @131/@194; g_cW 182 @125/@188; g_eW 182 @125/@188;
# pPon 184 @114/@177;
# Findings: with opt_lifetimes off the steps, step copies and `add prev,s` order are retail's in
# every form, and row-3's add written before its stores (b3) gives retail's block split; what is
# left there is the pass-0 schedule (row 1: LBZX of byte 3 must come between the RLWIMI and the
# ORIS; row 2: the low byte's RLWINM before the next LBZ) and with it the colouring (build/t/want.py
# maps our IR to retail's registers by dataflow: b3 has 5 interference conflicts with retail's
# assignment, 24 of 90 nodes wrong). But every inline form costs numbers (+5 to +23: each expanded
# call numbers its temporaries), and lifetimes off without an inline (life, pP) gives 4 fewer, so
# no lifetimes-off form keeps the unit's @108/@171; the best (lifeW, 81 rows) is +5. Opt_propagation
# off with displacement rows (p_hl) keeps s1's addi 4; add literally but costs 5 numbers and the
# preamble. Nothing from this first round was applied (round 2 below).
# Wave 60 round 2 (coordinator: count first). Rows 2-4's word helpers as macros (no definition or
# expansion numbers), and a void row inline (one expansion per row), all with opt_lifetimes off
# round this function only.
MWORD = "#define CFT_WORD(tbl, p) ((tbl[((Uint8 *)(p))[0]] << 24) | (tbl[((Uint8 *)(p))[1]] << 8))\n"


def rowMW(p, k):   # lifeW's rows with the macro: the words in a and b
    return rowW(p, k).replace("cft_word(", "CFT_WORD(")


def rowMWc(p, k):  # lifeWc's comma statement with the macro
    return rowWc(p, k).replace("cft_word(", "CFT_WORD(")


def rowMWs(p, k):  # the words written into the stores, one statement each
    return (I + "out[%d] = out[%d] & (CFT_WORD(tbl, %s) | 0xFF00FF);\n" % (2 * k, 2 * k, p) +
            I + "out[%d] = out[%d] & (CFT_WORD(tbl, %s + 2) | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1, p) + I + "%s += 4;\n" % p)


ROWI = ("static inline void cft_row(Uint32 *out, const Uint8 *tbl, Sint32 p) {\n    Uint32 a, b;\n"
        "    a = (tbl[((Uint8 *)p)[0]] << 24) | (tbl[((Uint8 *)p)[1]] << 8);\n"
        "    b = (tbl[((Uint8 *)p)[2]] << 24) | (tbl[((Uint8 *)p)[3]] << 8);\n"
        "    out[0] = out[0] & (a | 0xFF00FF);\n    out[1] = out[1] & (b | 0xFF00FF);\n}\n")
ROWIM = ("static inline void cft_row(Uint32 *out, const Uint8 *tbl, Sint32 p) {\n    Uint32 a, b;\n"
         "    a = CFT_WORD(tbl, p);\n    b = CFT_WORD(tbl, p + 2);\n"
         "    out[0] = out[0] & (a | 0xFF00FF);\n    out[1] = out[1] & (b | 0xFF00FF);\n}\n")


def rowRI(p, k):
    return I + "cft_row(out + %d, tbl, %s);\n" % (2 * k, p) + I + "%s += 4;\n" % p


REPL = {}
REPL["mW"] = R(fn(tile(**dict(LIFE, row=rowMW)), prag=["opt_lifetimes"], helpers=MWORD))
REPL["mWc"] = R(fn(tile(**dict(LIFE, row=rowMWc)), prag=["opt_lifetimes"], helpers=MWORD))
REPL["mWs"] = R(fn(tile(**dict(LIFE, row=rowMWs)), prag=["opt_lifetimes"], helpers=MWORD))
REPL["rI"] = R(fn(tile(**dict(LIFE, row=rowRI)), prag=["opt_lifetimes"], helpers=ROWI))
REPL["rIM"] = R(fn(tile(**dict(LIFE, row=rowRI)), prag=["opt_lifetimes"], helpers=MWORD + ROWIM))
# Rows 2-4's words in a local int array (split into scalars by the optimizer, one number each).
def rowAW(n):
    def f(p, k):
        i0, i1 = (0, 1) if n == 2 else (2 * k - 2, 2 * k - 1)
        return (I + "w[%d] = CFT_WORD(tbl, %s);\n" % (i0, p) + I + "w[%d] = CFT_WORD(tbl, %s + 2);\n" % (i1, p) +
                I + "out[%d] = out[%d] & (w[%d] | 0xFF00FF);\n" % (2 * k, 2 * k, i0) +
                I + "out[%d] = out[%d] & (w[%d] | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1, i1) + I + "%s += 4;\n" % p)
    return f


REPL = {}
REPL["aw2"] = R(fn(tile(**dict(LIFE, row=rowAW(2))), decl=DECL + "    unsigned int w[2];\n", prag=["opt_lifetimes"], helpers=MWORD))
REPL["aw6"] = R(fn(tile(**dict(LIFE, row=rowAW(6))), decl=DECL + "    unsigned int w[6];\n", prag=["opt_lifetimes"], helpers=MWORD))
# Four elements (retail's count: 104 + 4): which rows share a pair.
def rowAP(pairs):
    def f(p, k):
        i0, i1 = pairs[k - 1]
        return (I + "w[%d] = CFT_WORD(tbl, %s);\n" % (i0, p) + I + "w[%d] = CFT_WORD(tbl, %s + 2);\n" % (i1, p) +
                I + "out[%d] = out[%d] & (w[%d] | 0xFF00FF);\n" % (2 * k, 2 * k, i0) +
                I + "out[%d] = out[%d] & (w[%d] | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1, i1) + I + "%s += 4;\n" % p)
    return f


W4 = DECL + "    unsigned int w[4];\n"
REPL = {}
REPL["a4_aba"] = R(fn(tile(**dict(LIFE, row=rowAP([(0, 1), (2, 3), (0, 1)]))), decl=W4, prag=["opt_lifetimes"], helpers=MWORD))
REPL["a4_abb"] = R(fn(tile(**dict(LIFE, row=rowAP([(0, 1), (2, 3), (2, 3)]))), decl=W4, prag=["opt_lifetimes"], helpers=MWORD))
REPL["a4_aab"] = R(fn(tile(**dict(LIFE, row=rowAP([(0, 1), (0, 1), (2, 3)]))), decl=W4, prag=["opt_lifetimes"], helpers=MWORD))
# The count-exact array form with rows 2-4 read through post-increments (retail's addi 4; add),
# adds after the stores (tile) or row 3's add before its stores (b3's block split).
def tileA(pairs, words, before=()):
    t = INIT + R1W + I + "out[0] = out[0] & (a | 0xFF00FF);\n" + I + "out[1] = out[1] & (b | 0xFF00FF);\n"
    t += I + "s1 = (Sint32)src + s1;\n"
    adds = {2: "s2 = s1 + s2;", 3: "s3 = s2 + s3;"}
    vs = [None, "s1", "s2", "s3"]
    for k in range(1, 4):
        i0, i1 = pairs[k - 1]
        t += words(vs[k], i0, i1)
        st = (I + "out[%d] = out[%d] & (w[%d] | 0xFF00FF);\n" % (2 * k, 2 * k, i0) +
              I + "out[%d] = out[%d] & (w[%d] | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1, i1))
        if k + 1 in adds and k + 1 in before:
            t += I + adds[k + 1] + "\n" + st
        else:
            t += st + (I + adds[k + 1] + "\n" if k + 1 in adds else "")
    return t + ENDR


def wPI(p, i0, i1):
    q = "tbl[*(Uint8 *)%s++]" % p
    return (I + "w[%d] = %s << 24;\n" % (i0, q) + I + "w[%d] |= %s << 8;\n" % (i0, q) +
            I + "w[%d] = %s << 24;\n" % (i1, q) + I + "w[%d] |= %s << 8;\n" % (i1, q))


def wMD(p, i0, i1):  # macro words, step after the words (a4's rows with the adds moved by `before`)
    return (I + "w[%d] = CFT_WORD(tbl, %s);\n" % (i0, p) + I + "w[%d] = CFT_WORD(tbl, %s + 2);\n" % (i1, p) +
            I + "%s += 4;\n" % p)


ABA = [(0, 1), (2, 3), (0, 1)]
REPL = {}
REPL["a4pi"] = R(fn(tileA(ABA, wPI), decl=W4, prag=["opt_lifetimes"]))
REPL["a4pi_b3"] = R(fn(tileA(ABA, wPI, before=(3,)), decl=W4, prag=["opt_lifetimes"]))
REPL["a4md_b3"] = R(fn(tileA(ABA, wMD, before=(3,)), decl=W4, prag=["opt_lifetimes"], helpers=MWORD))
# Count-neutral register probes on a4 (81 rows at @108/@171): row 1's words in the array too
# (pairs 01/23/01/23, a and b gone), row 1's OR operands swapped, w declared first.
def tileW(pairs1, r1, decl_first=False):
    t = INIT + r1 + I + "s1 = (Sint32)src + s1;\n"
    vs = [None, "s1", "s2", "s3"]
    for k in range(1, 4):
        i0, i1 = pairs1[k]
        t += rowAP(pairs1[1:])(vs[k], k)
        if k < 3:
            t += I + "%s = %s + %s;\n" % (vs[k + 1], vs[k], vs[k + 1])
    return t + ENDR


R1A = (I + "w[0] = tbl[*src++] << 24;\n" + I + "w[0] |= tbl[*src++] << 8;\n" + I + "w[1] = tbl[*src++] << 24;\n" +
       I + "w[1] |= tbl[*src++] << 8;\n" + I + "out[0] = out[0] & (w[0] | 0xFF00FF);\n" + I + "out[1] = out[1] & (w[1] | 0xFF00FF);\n")
R1S = (I + "a = tbl[*src++] << 24;\n" + I + "a = (tbl[*src++] << 8) | a;\n" + I + "b = tbl[*src++] << 24;\n" +
       I + "b = (tbl[*src++] << 8) | b;\n" + I + "out[0] = out[0] & (a | 0xFF00FF);\n" + I + "out[1] = out[1] & (b | 0xFF00FF);\n")
R1D = (R1W + I + "out[0] = out[0] & (a | 0xFF00FF);\n" + I + "out[1] = out[1] & (b | 0xFF00FF);\n")
P4 = [None, (2, 3), (0, 1), (2, 3)]
REPL = {}
REPL["a4_r1w"] = R(fn(tileW(P4, R1A), decl=DECL.replace("    Uint32 a, b;\n", "") + "    unsigned int w[4];\n", prag=["opt_lifetimes"], helpers=MWORD))
REPL["a4_r1s"] = R(fn(tileW([None] + ABA, R1S), decl=W4, prag=["opt_lifetimes"], helpers=MWORD))
REPL["a4_wfirst"] = R(fn(tileW([None] + ABA, R1D), decl="    unsigned int w[4];\n" + DECL, prag=["opt_lifetimes"], helpers=MWORD))
# a4pi (retail's steps, 101 rows) with row 1's words in the array as in a4_r1w.
def tileAW(pairs, words, r1, before=()):
    t = INIT + r1 + I + "s1 = (Sint32)src + s1;\n"
    adds = {2: "s2 = s1 + s2;", 3: "s3 = s2 + s3;"}
    vs = [None, "s1", "s2", "s3"]
    for k in range(1, 4):
        i0, i1 = pairs[k]
        t += words(vs[k], i0, i1)
        st = (I + "out[%d] = out[%d] & (w[%d] | 0xFF00FF);\n" % (2 * k, 2 * k, i0) +
              I + "out[%d] = out[%d] & (w[%d] | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1, i1))
        if k + 1 in adds and k + 1 in before:
            t += I + adds[k + 1] + "\n" + st
        else:
            t += st + (I + adds[k + 1] + "\n" if k + 1 in adds else "")
    return t + ENDR


DW = DECL.replace("    Uint32 a, b;\n", "") + "    unsigned int w[4];\n"
REPL = {}
REPL["a4pi_r1w"] = R(fn(tileAW(P4, wPI, R1A), decl=DW, prag=["opt_lifetimes"]))
REPL["a4pi_b3_r1w"] = R(fn(tileAW(P4, wPI, R1A, before=(3,)), decl=DW, prag=["opt_lifetimes"]))
# Retail keeps both words of a row in one register (row 1 r25, rows 2-3 r26, row 4 r27): one array
# element per row's words (stores right after each word), 3 elements, inner loop as a `for` (+1,
# same code) for retail's count; and a4pi with rows 2-3 sharing a pair (aab).
def FOR(text):
    return text.replace("        x = 0;\n        while (x < bw) {\n", "        for (x = 0; x < bw; x++) {\n").replace(
        I + "x++;\n        }\n", "        }\n")


def tileOne(elems, before=()):
    def words(p, e, k):
        q = "tbl[*%s++]" % p if p == "src" else "tbl[*(Uint8 *)%s++]" % p
        t = ""
        for h in range(2):
            t += (I + "w[%d] = %s << 24;\n" % (e, q) + I + "w[%d] |= %s << 8;\n" % (e, q) +
                  I + "out[%d] = out[%d] & (w[%d] | 0xFF00FF);\n" % (2 * k + h, 2 * k + h, e))
        return t
    t = INIT + words("src", elems[0], 0) + I + "s1 = (Sint32)src + s1;\n"
    vs = [None, "s1", "s2", "s3"]
    for k in range(1, 4):
        t += words(vs[k], elems[k], k)
        if k < 3:
            t += I + "%s = %s + %s;\n" % (vs[k + 1], vs[k], vs[k + 1])
    return t + ENDR


DW3 = DECL.replace("    Uint32 a, b;\n", "") + "    unsigned int w[3];\n"
REPL = {}
REPL["one_0112"] = R(FOR(fn(tileOne([0, 1, 1, 2]), decl=DW3, prag=["opt_lifetimes"])))
REPL["one_0112w"] = R(fn(tileOne([0, 1, 1, 2]), decl=DW3, prag=["opt_lifetimes"]))
REPL["a4pi_aab"] = R(fn(tileA([(0, 1), (0, 1), (2, 3)], wPI), decl=W4, prag=["opt_lifetimes"]))
# a4_r1w's element patterns: rows 2-3 sharing a pair (retail's r26), row 4 on row 1's pair.
REPL = {}
REPL["a4_r1w_b"] = R(fn(tileW([None, (2, 3), (2, 3), (0, 1)], R1A), decl=DW, prag=["opt_lifetimes"], helpers=MWORD))
REPL["a4_r1w_c"] = R(fn(tileW([None, (2, 3), (0, 1), (0, 1)], R1A), decl=DW, prag=["opt_lifetimes"], helpers=MWORD))
# Round 2 results (rows, the two late constants):
# mW 99 @104/@167; mWc 109 @104/@167; mWs 109 @104/@167; rI 81 @116/@179; rIM 81 @116/@179;
# aw2 87 @106/@169; aw6 81 @110/@173; a4_aba 81 @108/@171; a4_abb 81 @108/@171; a4_aab 81 @108/@171;
# a4pi 101 @108/@171; a4pi_b3 103 @108/@171; a4md_b3 121 @108/@171; a4_r1w 77 @108/@171;
# a4_r1s 81 @108/@171; a4_wfirst 81 @108/@171; a4pi_r1w 99 @108/@171; a4pi_b3_r1w 101 @108/@171;
# one_0112 128 @108/@171; one_0112w 128 @107/@170; a4pi_aab 101 @108/@171; a4_r1w_b 77 @108/@171;
# a4_r1w_c 77 @108/@171;
# Round 2 findings (coordinator: count first). A macro costs no number (mW..mWs at lifetimes off's
# @104, 4 short), an inline its definition and each expansion (rI +12, lifeW +9). Words in a local
# int array are split into scalars, one number each (aw2 +2, aw6 +6), so four elements give
# retail's @108/@171 exactly at lifetimes off (a4_*, whichever rows share a pair); the inner loop as
# a `for` adds one, same code (one_0112 vs one_0112w). APPLIED: a4_r1w (77 rows, @108/@171), row 1's
# words in the array too (its two mr copies go: those words now take the copied value's register).
# Structurally closer but more rows: a4pi_aab (101), rows 2-4 through post-increments (retail's
# addi 4; add for every step) with rows 2-3 sharing a pair and row 4 its own (retail: words r25,
# r26, r26, r27; drops the conflicts between s4's pitch - 4 and row 2's words); left there, the
# pass-0 order of row 1 (byte 3's LBZX after the ORIS, 76/81) and of rows 2-3 (91/94, 111/114),
# and the end of the tile (127/140, 145/146); colsim on a4_aba/a4_r1w stalls at 9 wrong. One array
# element per row's two words (one_*) loses the loads ahead of the stores (128 rows).
