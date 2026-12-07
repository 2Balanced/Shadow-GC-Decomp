# Wave 57 (C6): fn_8040A630. colsim on wave 54's inline lower ramp (ilo in W57c6g: the copy
# li r9,0x80; mr r10,r9 appears, 51 rows) wants two changes: lv numbered below the inline's li
# parameter, and the strength-reduced lv*j product numbered above it. Here lv stays the caller's
# local, reached through a pointer (the *&x lever keeps the caller's node), so that the copy is
# made inside the inline (lv = li from its by-value parameter).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LO = F[F.index("    li = 0x80;\n"):F.index("    hi = 0x80;\n")]
L1 = LO[LO.index("    for (; li > 0x68"):LO.index("    for (j = li;")]
L2 = LO[LO.index("    for (j = li;"):]

REPL = {"base": []}
# A: copy + first loop in the inline, lv by pointer; the j loop in the caller.
INA = ("static inline Sint32 cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 li, Sint32 *pv) {\n"
       "    *pv = li;\n" + L1.replace("lv", "*pv").replace("*pv--;", "(*pv)--;") + "    return li;\n}\n\n")
REPL["A"] = [(F, INA + F.replace(LO, "    li = cft_ramp_lo(r1, r2, 0x80, &lv);\n" + L2))]
# B: whole lower ramp in the inline, lv by pointer, j and t inline locals.
INB = ("static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 li, Sint32 *pv) {\n    Sint32 j, t;\n"
       "    *pv = li;\n" + (L1 + L2).replace("lv", "*pv").replace("*pv--;", "(*pv)--;") + "}\n\n")
REPL["B"] = [(F, INB + F.replace(LO, "    cft_ramp_lo(r1, r2, 0x80, &lv);\n"))]
# C: as B with j and t the caller's too (by pointer).
INC = ("static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 li, Sint32 *pv, Sint32 *pj, Sint32 *pt) {\n"
       "    *pv = li;\n" + (L1 + L2).replace("lv", "*pv").replace("*pv--;", "(*pv)--;").replace("j", "*pj").replace("*pj--", "(*pj)--").replace("t = ", "*pt = ").replace("= t;", "= *pt;") + "}\n\n")
REPL["C"] = [(F, INC + F.replace(LO, "    cft_ramp_lo(r1, r2, 0x80, &lv, &j, &t);\n"))]
# D: only the copy in an inline: lv set through a pointer from a by-value parameter.
IND = "static inline void cft_set(Sint32 *p, Sint32 v) {\n    *p = v;\n}\n\n"
REPL["D"] = [(F, IND + F.replace("    lv = li;\n", "    cft_set(&lv, li);\n"))]
IND2 = "static inline Sint32 cft_set(Sint32 *p, Sint32 v) {\n    *p = v;\n    return v;\n}\n\n"
REPL["D2"] = [(F, IND2 + F.replace("    li = 0x80;\n    lv = li;\n", "    li = cft_set(&lv, 0x80);\n"))]
SCORE = ["fn_8040A630"]
# F: lv a parameter ahead of li (numbered below it), overwritten with the copy inside; the
# product an explicit local of the inline (numbered above the parameters) or implicit.
L2P = {
 "imp": L2,
 "p1": "    p = lv * li;\n    for (j = li; j >= 0; j--) {\n        t = p / li;\n        r1[j] = t;\n        r2[j] = t;\n        p -= lv;\n    }\n",
}
for k, l2 in L2P.items():
    for dn, d in (("a", "    Sint32 j, t, p;\n"), ("b", "    Sint32 p, j, t;\n")):
        if k == "imp" and dn == "b":
            continue
        fn = ("static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 lv, Sint32 li) {\n" + d +
              "    lv = li;\n" + L1 + l2 + "}\n\n")
        for an, args in (("0", "r1, r2, 0, 0x80"), ("c", "r1, r2, 0x80, 0x80")):
            REPL["F" + k + dn + an] = [(F, fn + F.replace(LO, "    cft_ramp_lo(%s);\n" % args))]
# G: as F with the parameters the other way round (inline parameters number in reverse: F gave
# li v49 below lv v50).
for k, l2 in L2P.items():
    for dn, d in (("a", "    Sint32 j, t, p;\n"), ("b", "    Sint32 p, j, t;\n")):
        if k == "imp" and dn == "b":
            continue
        fn = ("static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 li, Sint32 lv) {\n" + d +
              "    lv = li;\n" + L1 + l2 + "}\n\n")
        REPL["G" + k + dn] = [(F, fn + F.replace(LO, "    cft_ramp_lo(r1, r2, 0x80, 0);\n"))]
# H: Gp1 (4 rows: mullw operand order, the upper ramp's copy) with p = li * lv and the upper ramp
# as the same kind of inline.
HI0 = F.index("    hi = 0x80;\n")
UP = F[HI0:F.index("\n}\n", HI0) + 1]
U1 = UP.replace("    hi = 0x80;\n    hv = hi;\n", "")
LP = "    p = li * lv;\n    for (j = li; j >= 0; j--) {\n        t = p / li;\n        r1[j] = t;\n        r2[j] = t;\n        p -= lv;\n    }\n"
FLO = ("static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 li, Sint32 lv) {\n    Sint32 j, t, p;\n"
       "    lv = li;\n" + L1 + LP + "}\n\n")
REPL["Hlo"] = [(F, FLO + F.replace(LO, "    cft_ramp_lo(r1, r2, 0x80, 0);\n"))]
for dn, d in (("a", "    Sint32 ht, h0;\n"), ("b", "    Sint32 h0, ht;\n")):
    FHI = ("static inline void cft_ramp_hi(Uint8 *r1, Uint8 *r2, Sint32 hi, Sint32 hv) {\n" + d +
           "    hv = hi;\n" + U1 + "}\n\n")
    REPL["H" + dn] = [(F, FLO + FHI + F.replace(LO, "    cft_ramp_lo(r1, r2, 0x80, 0);\n").replace(UP, "    cft_ramp_hi(r1, r2, 0x80, 0);\n"))]
# I: lower ramp with li the only parameter (lv a local copy), explicit product p = li * lv, every
# order of the locals.
import itertools as _it
for perm in _it.permutations(["lv", "j", "t", "p"]):
    fn = ("static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 li) {\n    Sint32 %s;\n" % ", ".join(perm) +
          "    lv = li;\n" + L1 + LP + "}\n\n")
    REPL["I" + "".join(x[0] for x in perm)] = [(F, fn + F.replace(LO, "    cft_ramp_lo(r1, r2, 0x80);\n"))]
# J: no integer parameters (li = 0x80 and the copy inside the inline). K: lv the parameter, li a
# local constant.
for perm in (("li", "lv"), ("lv", "li")):
    d = "    Sint32 %s, %s, j, t, p;\n" % perm
    fn = ("static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2) {\n" + d +
          "    li = 0x80;\n    lv = li;\n" + L1 + LP + "}\n\n")
    REPL["J" + perm[0]] = [(F, fn + F.replace(LO, "    cft_ramp_lo(r1, r2);\n"))]
fn = ("static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 lv) {\n    Sint32 li, j, t, p;\n"
      "    li = 0x80;\n    lv = li;\n" + L1 + LP + "}\n\n")
REPL["K"] = [(F, fn + F.replace(LO, "    cft_ramp_lo(r1, r2, 0);\n"))]
# U: Jlv (lower ramp matches: an inline's locals are not constant-propagated, so lv = li stays a
# copy) with the upper ramp as an inline of the same kind. Retail colours want h0 < hv < hi < ht
# < (0xFF - h0) < (0xFF - hv); hoisted invariants number below an inline's locals, so the two
# differences are written as locals here.
FJ = ("static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2) {\n    Sint32 lv, li, j, t, p;\n"
      "    li = 0x80;\n    lv = li;\n" + L1 + LP + "}\n\n")
UL1 = U1[:U1.index("    h0 = hi;\n")]
UA = {
 "x": ("", "        ht = hv + (0xFF - hv) * (hi - h0) / (0xFF - h0);\n"),
 "ab": ("    a = 0xFF - hv;\n    b = 0xFF - h0;\n", "        ht = hv + a * (hi - h0) / b;\n"),
 "ba": ("    b = 0xFF - h0;\n    a = 0xFF - hv;\n", "        ht = hv + a * (hi - h0) / b;\n"),
}
for un, (pre, ex) in UA.items():
    for dn, d in (("1", "h0, hv, hi, ht, b, a"), ("2", "h0, hv, hi, ht, a, b"), ("3", "hv, hi, h0, ht, b, a"), ("4", "ht, h0, hv, hi, b, a")):
        if un == "x":
            d = d.replace(", b, a", "").replace(", a, b", "")
        fh = ("static inline void cft_ramp_hi(Uint8 *r1, Uint8 *r2) {\n    Sint32 %s;\n" % d +
              "    hi = 0x80;\n    hv = hi;\n" + UL1 + "    h0 = hi;\n" + pre +
              "    for (; hi <= 0xFF; hi++) {\n" + ex + "        r1[hi] = ht;\n        r2[hi] = ht;\n    }\n}\n\n")
        REPL["U" + un + dn] = [(F, FJ + fh + F.replace(LO, "    cft_ramp_lo(r1, r2);\n").replace(UP, "    cft_ramp_hi(r1, r2);\n"))]
# V: Uab1 (0 rows) with the caller's unused declarations removed; the lower ramp's product
# implicit (t = lv * j / li) or explicit.
D0 = "    Sint32 i, v, li, lv, j, t;\n    Sint32 ht, hi, hv, h0;     /* the upper ramp has its own variables: retail colours them apart */\n"
FH = ("static inline void cft_ramp_hi(Uint8 *r1, Uint8 *r2) {\n    Sint32 h0, hv, hi, ht, b, a;\n"
      "    hi = 0x80;\n    hv = hi;\n" + UL1 + "    h0 = hi;\n    a = 0xFF - hv;\n    b = 0xFF - h0;\n"
      "    for (; hi <= 0xFF; hi++) {\n        ht = hv + a * (hi - h0) / b;\n        r1[hi] = ht;\n        r2[hi] = ht;\n    }\n}\n\n")
LOS = {
 "p": FJ,
 "i": ("static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2) {\n    Sint32 lv, li, j, t;\n"
       "    li = 0x80;\n    lv = li;\n" + L1 + L2 + "}\n\n"),
 "i2": ("static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2) {\n    Sint32 lv, li, t, j;\n"
       "    li = 0x80;\n    lv = li;\n" + L1 + L2 + "}\n\n"),
}
for ln, fl in LOS.items():
    for cn, dd in (("k", D0), ("c", "    Sint32 i, v;\n")):
        REPL["V" + ln + cn] = [(F, fl + FH + F.replace(LO, "    cft_ramp_lo(r1, r2);\n").replace(UP, "    cft_ramp_hi(r1, r2);\n").replace(D0, dd))]
