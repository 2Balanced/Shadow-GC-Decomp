# Wave 57 (C6): fn_8040A0E0 with W57c6h's finding (an expanded inline's locals are not constant-
# or copy-propagated, and the optimizer's own values number below them): the block loop body or
# the whole body as an inline, so that the step's copies can stay.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
BODY = F[len(H):-3]
LOOP0 = F[F.index("        for (x = 0; x < bw; x++) {\n"):F.index("        src += pitch * 3 + (pitch - width);\n")]


def row(p, i):
    return ("            a = (tbl[%s[0]] << 24) | (tbl[%s[1]] << 8);\n"
            "            b = (tbl[%s[2]] << 24) | (tbl[%s[3]] << 8);\n"
            "            out[%d] = out[%d] & (a | 0xFF00FF);\n"
            "            out[%d] = out[%d] & (b | 0xFF00FF);\n" % (p, p, p, p, 2 * i, 2 * i, 2 * i + 1, 2 * i + 1))


REPL = {"base": []}
# T1: the whole body an inline
REPL["T1"] = [(F, "static inline void cft_key(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n" + BODY + "\n}\n\n" + H + "    cft_key(dst, arg, tbl);\n}\n")]


# T2: whole body inline, rows with their own step variables n1..n4 (= pitch - 4), single src
def rows_n(order):
    s = "        for (x = 0; x < bw; x++) {\n"
    if order == "top":
        s += "            n1 = pitch - 4;\n            n2 = pitch - 4;\n            n3 = pitch - 4;\n            n4 = pitch - 4;\n"
    for i in range(4):
        if order == "row":
            s += "            n%d = pitch - 4;\n" % (i + 1)
        s += row("src", i) + "            src += 4;\n            src += n%d;\n" % (i + 1)
    s += "            src = src - pitch * 4 + 4;\n            out += 16;\n        }\n"
    return s


DECL = ("    Sint32 x, skip, step;\n", "    Sint32 x, skip, step;\n    Sint32 n1, n2, n3, n4;\n")
for o in ("top", "row"):
    b2 = BODY.replace(LOOP0, rows_n(o)).replace(*DECL)
    REPL["T2" + o] = [(F, "static inline void cft_key(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n" + b2 + "\n}\n\n" + H + "    cft_key(dst, arg, tbl);\n}\n")]


# T3: whole body inline, row pointers p1..p4 (Uint8 *) set from their step: p = (src + 4) + n
def rows_p(order):
    s = "        for (x = 0; x < bw; x++) {\n"
    if order == "top":
        s += "            n1 = pitch - 4;\n            n2 = n1;\n            n3 = n1;\n"
    ps = ["src", "p1", "p2", "p3", "p4"]
    for i in range(4):
        s += row(ps[i], i) + "            %s += 4;\n" % ps[i]
        if i == 3:
            s += "            n4 = pitch - 4;\n"
        s += "            %s = %s + n%d;\n" % (ps[i + 1], ps[i], i + 1)
    s += "            src = p4 - pitch * 4 + 4;\n            out += 16;\n        }\n"
    return s


DECLP = ("    Sint32 x, skip, step;\n", "    Sint32 x, skip, step;\n    Sint32 n1, n2, n3, n4;\n    Uint8 *p1, *p2, *p3, *p4;\n")
b3 = BODY.replace(LOOP0, rows_p("top")).replace(*DECLP)
REPL["T3"] = [(F, "static inline void cft_key(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n" + b3 + "\n}\n\n" + H + "    cft_key(dst, arg, tbl);\n}\n")]
SCORE = ["fn_8040A0E0"]


# B: the block (one x iteration) as an inline returning the next block's source pointer.
def irow(p, i):
    return ("    a = (tbl[%s[0]] << 24) | (tbl[%s[1]] << 8);\n"
            "    b = (tbl[%s[2]] << 24) | (tbl[%s[3]] << 8);\n"
            "    o[%d] = o[%d] & (a | 0xFF00FF);\n"
            "    o[%d] = o[%d] & (b | 0xFF00FF);\n" % (p, p, p, p, 2 * i, 2 * i, 2 * i + 1, 2 * i + 1))


def blk(kind):
    d = "    Uint32 a, b;\n"
    s = ""
    if kind == "B1":
        d += "    Sint32 step;\n"
        s += "    step = pitch - 4;\n"
        for i in range(4):
            s += irow("s", i) + "    s += 4;\n    s += step;\n"
        s += "    return s - pitch * 4 + 4;\n"
    elif kind in ("B2", "B3", "B3b"):
        d += "    Sint32 n1, n2, n3, n4;\n"
        if kind == "B3":
            s += "    n1 = pitch - 4;\n    n2 = pitch - 4;\n    n3 = pitch - 4;\n"
        if kind == "B3b":
            s += "    n1 = n2 = n3 = pitch - 4;\n"
        for i in range(4):
            if kind == "B2" or i == 3:
                s += "    n%d = pitch - 4;\n" % (i + 1)
            s += irow("s", i) + "    s += 4;\n    s += n%d;\n" % (i + 1)
        s += "    return s - pitch * 4 + 4;\n"
    elif kind in ("B4", "B5"):
        d += "    Sint32 n1, n2, n3, n4;\n    Uint8 *p1, *p2, *p3, *p4;\n"
        s += "    n1 = pitch - 4;\n    n2 = pitch - 4;\n    n3 = pitch - 4;\n"
        ps = ["s", "p1", "p2", "p3", "p4"]
        for i in range(4):
            if i == 3:
                s += "    n4 = pitch - 4;\n"
            s += irow(ps[i], i) + "    %s += 4;\n" % ps[i]
            s += ("    %s = %s + n%d;\n" % (ps[i + 1], ps[i], i + 1)) if kind == "B4" else ("    n%d += (Sint32)%s;\n    %s = (Uint8 *)n%d;\n" % (i + 1, ps[i], ps[i + 1], i + 1))
        s += "    return p4 - pitch * 4 + 4;\n"
    return "static inline Uint8 *cft_key_blk(Uint32 *o, Uint8 *s, Uint8 *tbl, Sint32 pitch) {\n" + d + s + "}\n\n"


CALL = "        for (x = 0; x < bw; x++) {\n            src = cft_key_blk(out, src, tbl, pitch);\n            out += 16;\n        }\n"
for k in ("B1", "B2", "B3", "B3b", "B4", "B5"):
    REPL[k] = [(F, blk(k) + F.replace(LOOP0, CALL))]


# R: a per-row inline taking the pitch (its parameter copy is not propagated, so pitch - 4 is not
# loop-invariant to the optimizer).
RB = """    Uint32 a, b;
    a = (tbl[s[0]] << 24) | (tbl[s[1]] << 8);
    b = (tbl[s[2]] << 24) | (tbl[s[3]] << 8);
    o[0] = o[0] & (a | 0xFF00FF);
    o[1] = o[1] & (b | 0xFF00FF);
"""
RT = {
 "R1": ("", "    s += 4;\n    s += pitch - 4;\n    return s;\n"),
 "R2": ("    Sint32 n;\n", "    n = pitch - 4;\n    s += 4;\n    s += n;\n    return s;\n"),
 "R3": ("    Sint32 n;\n", "    s += 4;\n    n = pitch - 4;\n    return s + n;\n"),
 "R4": ("", "    s += 4;\n    return s + (pitch - 4);\n"),
 "R5": ("    Sint32 n;\n", "    n = pitch - 4;\n    s += 4;\n    n += (Sint32)s;\n    return (Uint8 *)n;\n"),
}


def rcall(ptrs):
    s = "        for (x = 0; x < bw; x++) {\n"
    if ptrs:
        ps = ["src", "s1", "s2", "s3", "s4"]
        for i in range(4):
            s += "            %s = cft_row(out + %d, %s, tbl, pitch);\n" % (ps[i + 1], 2 * i, ps[i])
        s += "            src = s4 - pitch * 4 + 4;\n"
    else:
        for i in range(4):
            s += "            src = cft_row(out + %d, src, tbl, pitch);\n" % (2 * i)
        s += "            src = src - pitch * 4 + 4;\n"
    s += "            out += 16;\n        }\n"
    return s


DECLS = ("    Sint32 x, skip, step;\n", "    Sint32 x, skip, step;\n    Uint8 *s1, *s2, *s3, *s4;\n")
for k, (d, t) in RT.items():
    fn = "static inline Uint8 *cft_row(Uint32 *o, Uint8 *s, Uint8 *tbl, Sint32 pitch) {\n" + d + RB + t + "}\n\n"
    for pn, ptrs in (("p", 1), ("1", 0)):
        REPL[k + pn] = [(F, fn + F.replace(LOOP0, rcall(ptrs)).replace(*DECLS))]


# K: the block as an inline holding a row loop (k) that the compiler unrolls; the walked pointer and
# the step are the inline's locals (not propagated).
KROW = """        a = (tbl[s[0]] << 24) | (tbl[s[1]] << 8);
        b = (tbl[s[2]] << 24) | (tbl[s[3]] << 8);
        o[k * 2] = o[k * 2] & (a | 0xFF00FF);
        o[k * 2 + 1] = o[k * 2 + 1] & (b | 0xFF00FF);
"""
KADV = {
 "v": ("    step = pitch - 4;\n", "        s += 4;\n        s += step;\n"),
 "vi": ("", "        step = pitch - 4;\n        s += 4;\n        s += step;\n"),
 "e": ("", "        s += 4;\n        s += pitch - 4;\n"),
}
KPR = {"": "", "L": "#pragma ppc_unroll_instructions_limit 128\n", "U": "#pragma opt_unroll_count 4\n"}
for an, (pre, adv) in KADV.items():
    for pn, pr in KPR.items():
        fn = ("static inline Uint8 *cft_key_blk(Uint32 *o, Uint8 *s, Uint8 *tbl, Sint32 pitch) {\n"
              "    Uint32 a, b;\n    Sint32 k, step;\n" + pre + "    for (k = 0; k < 4; k++) {\n" + KROW + adv +
              "    }\n    return s - pitch * 4 + 4;\n}\n\n")
        REPL["K" + an + pn] = [(F, pr + fn + F.replace(LOOP0, CALL))]


# P: per-block inline walking the bytes with post-increments.
PROW = """    a = tbl[*s++] << 24;
    a |= tbl[*s++] << 8;
    b = tbl[*s++] << 24;
    b |= tbl[*s++] << 8;
    o[%d] = o[%d] & (a | 0xFF00FF);
    o[%d] = o[%d] & (b | 0xFF00FF);
"""
for an, (pre, adv) in {"v": ("    step = pitch - 4;\n", "    s += step;\n"), "e": ("", "    s += pitch - 4;\n"),
                       "n": ("", None)}.items():
    body = pre
    for i in range(4):
        body += PROW % (2 * i, 2 * i, 2 * i + 1, 2 * i + 1)
        if adv is None:
            body += "    n%d = pitch - 4;\n    s += n%d;\n" % (i + 1, i + 1)
        else:
            body += adv
    fn = ("static inline Uint8 *cft_key_blk(Uint32 *o, Uint8 *s, Uint8 *tbl, Sint32 pitch) {\n"
          "    Uint32 a, b;\n    Sint32 step, n1, n2, n3, n4;\n" + body + "    return s - pitch * 4 + 4;\n}\n\n")
    REPL["P" + an] = [(F, fn + F.replace(LOOP0, CALL))]
