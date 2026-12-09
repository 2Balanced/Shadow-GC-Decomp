# wave 60 C2: fn_803F770C with the split search indexing tmp (for (i = 0; i < lim; i++) ...
# fn_803D7224(&tmp[i])): p becomes the optimizer's induction temporary and, without lim, the bound
# a loop-invariant temporary, both numbered among the CSE temporaries above the later webs (W60C2e
# p_ix/p_ixn: same 474 instructions). Here in the shared-variable macro form.
SCORE = ["fn_803F770C"]
NL = chr(10)
BS = chr(92)
_T = open("src/CRI/sfd_mpv.c", encoding="utf-8").read()
_a = _T.index("#define SFD_MPV_SPLIT(si")
_b = _T.index("#define SFD_MPV_FIND(si")
OLDSPLIT = _T[_a:_b]


def mac(s):
    L = s.rstrip(NL).split(NL)
    return "".join(l.ljust(97) + BS + NL for l in L[:-1]) + L[-1] + NL + NL


HDR = "#define SFD_MPV_SPLIT(si, mask, tmp, pos, code, t, n1, n2, lim, p, i, found)"
PRE = """    n1 = ((si).c1.len < 3) ? (si).c1.len : 3;
    n2 = ((si).c2.len < 3) ? (si).c2.len : 3;
    memcpy(tmp, (si).c1.data + (si).c1.len - n1, n1);
    memcpy(tmp + n1, (si).c2.data, n2);
"""
BODY = """        if ((t = fn_803D7224(%s)) & (mask)) {
            code = t;
            pos = (si).c1.data + (si).c1.len - n1 + i;
            goto found;
        }
    }"""


def S(loop, arg="&tmp[i]", lim=None):
    return [(OLDSPLIT, mac(HDR + NL + PRE + (("    lim = %s;" % lim + NL) if lim else "") + "    " + loop + " {" + NL + BODY % arg))]


REPL = {"ixn21": S("for (i = 0; i < n2 + n1 - 3; i++)"), "ixn12": S("for (i = 0; i < n1 + n2 - 3; i++)"),
        "ix21": S("for (i = 0; i < lim; i++)", lim="n2 + n1 - 3"), "ix12": S("for (i = 0; i < lim; i++)", lim="n1 + n2 - 3"),
        "ixp21": S("for (i = 0; i < n2 + n1 - 3; i++)", arg="tmp + i"),
        "ixp12": S("for (i = 0; i < n1 + n2 - 3; i++)", arg="tmp + i")}
# Results: ixn21 44 (474; 6 wrong: code/len, FIND1's i r24, SfdMpvChkSpace's sj copies r27; sim:
# code +1 outside FIND1's loop and FIND1's i or n2 numbered above the sj copies give 0), ixn12 99,
# ix21 88, ix12 99, ixp21 44, ixp12 99.
# second round (on ixn21): FIND1's n2 through an inline's local (numbered at depth 1 in source
# order descending, so above SfdMpvChkSpace's sj copies), in a FIND1-only copy of the macros.
_c = _T.index("#define SFD_MPV_FIND(si")
_d = _T.index("\nfound:\n", _c) + len("\nfound:\n")
OLDFIND = _T[_c:_d]
F1CALL = "    SFD_MPV_FIND(si, 0xCE, tmp1, pos, code, t, n1, n2, lim, p, i, found1)"
MINS = {
    "pi": """static inline s32 SfdMpvMin3(SfdChunk *c) {
    s32 n;
    if (c->len < 3) {
        n = c->len;
    } else {
        n = 3;
    }
    return n;
}

""",
    "pt": """static inline s32 SfdMpvMin3(SfdChunk *c) {
    s32 n = (c->len < 3) ? c->len : 3;
    return n;
}

"""}


def split_text(name, n2="((si).c2.len < 3) ? (si).c2.len : 3", loop="for (i = 0; i < n2 + n1 - 3; i++)", arg="&tmp[i]"):
    pre = PRE.replace("((si).c2.len < 3) ? (si).c2.len : 3", n2)
    return mac(HDR.replace("SFD_MPV_SPLIT(", name + "(") + NL + pre + "    " + loop + " {" + NL + BODY % arg)


def F1V(minf="pi", n2="SfdMpvMin3(&(si).c2)", extra=(), split_loop="for (i = 0; i < n2 + n1 - 3; i++)", fx_edits=()):
    sx = split_text("SFD_MPV_SPLITX", n2=n2, loop=split_loop)
    fx = OLDFIND.replace("SFD_MPV_FIND(", "SFD_MPV_FINDX(").replace("SFD_MPV_SPLIT(si", "SFD_MPV_SPLITX(si")
    for o, n in fx_edits:
        assert o in fx, o
        fx = fx.replace(o, n, 1)
    return (S("for (i = 0; i < n2 + n1 - 3; i++)") +
            [(OLDFIND, OLDFIND + NL + MINS[minf] + sx + fx),
             (F1CALL, F1CALL.replace("SFD_MPV_FIND(", "SFD_MPV_FINDX("))] + list(extra))


REPL = {"m_pi": F1V(), "m_pt": F1V("pt")}
# m_pi 23 (474; 2 wrong: code/len, code one neighbour short), m_pt 44.
# third round (on m_pi): code's third neighbour where pcode/more are dead, in a FINDB-only copy of
# the split (its found position or loop value through an identity inline, a copy that stays as a
# coalesced node because pos/code is live after).
_e = _T.index("#define SFD_MPV_FINDB(si")
_f = _T.index("\nfound:\n", _e) + len("\nfound:\n")
OLDFINDB = _T[_e:_f]
FBCALL = "            SFD_MPV_FINDB(si, 0xCC, tmp2, pos, c, t, n1, n2, lim, p, i, found2)"


def FBV(body_edits=(), fb_edits=(), base=None):
    body = BODY
    for o, n in body_edits:
        assert o in body, o
        body = body.replace(o, n, 1)
    sy = mac(HDR.replace("SFD_MPV_SPLIT(", "SFD_MPV_SPLITY(") + NL + PRE + "    for (i = 0; i < n2 + n1 - 3; i++) {" + NL + body % "&tmp[i]")
    by = OLDFINDB.replace("SFD_MPV_FINDB(", "SFD_MPV_FINDBY(").replace("SFD_MPV_SPLIT(si", "SFD_MPV_SPLITY(si")
    for o, n in fb_edits:
        assert o in by, o
        by = by.replace(o, n, 1)
    return (base or F1V()) + [(OLDFINDB, OLDFINDB + NL + sy + by), (FBCALL, FBCALL.replace("SFD_MPV_FINDB(", "SFD_MPV_FINDBY("))]


REPL = {"n_b6": FBV([("pos = (si).c1.data + (si).c1.len - n1 + i;", "pos = SfdMpvPtr((si).c1.data + (si).c1.len - n1 + i);")]),
        "n_b7": FBV([("if ((t = fn_803D7224(%s)) & (mask))", "if ((t = SfdMpvResult(fn_803D7224(%s))) & (mask))")]),
        "n_b4": FBV([], [])}
# n_b6 23, n_b7 23, n_b4 23 (code's degree unchanged).
# fourth round (on m_pi): code = 0 earlier (wave 58: one more neighbour), FIND1's loop value wrapped.
C0 = "    if (si.c1.len == 0) {\n        return 0;\n    }\n    code = 0;\n"
C0E = "    if (si.c1.len == 0) {\n        return 0;\n    }\n"


def MV(where):
    return [(C0, C0E), (where, where + "    code = 0;\n")]


REPL = {"o_c0a": F1V() + MV("    sj = hn->x1FC8;\n"), "o_c0b": F1V() + MV("    *more = 0;\n"),
        "o_c0c": F1V() + [(C0, "    code = 0;\n" + C0E)],
        "o_c0d": F1V() + [("    s32 sj;\n    SfdSjInfo si;", "    s32 sj;\n    SfdSjInfo si;"), (C0, C0E)] + [("    u32 code;\n", "    u32 code = 0;\n")],
        }
# o_c0a/o_c0b/o_c0c/o_c0d 10 (0 of 113 nodes wrong; left: li r30,0 ahead of retail's place and
# the bound's addi on n1 where retail adds n1 to n2 - 3: n1 + n2 - 3).
# fifth round: the bound as n1 + n2 - 3 (FIND1 only / all four), code = 0 before the c1.len test.
L21 = "for (i = 0; i < n2 + n1 - 3; i++)"
L12 = "for (i = 0; i < n1 + n2 - 3; i++)"


def F2V(f1loop=L12, others=L21, extra=()):
    v = F1V(split_loop=f1loop)
    v = [(o, n.replace(L21, others) if o == OLDSPLIT else n) for o, n in v]
    return v + list(extra)


CC = [(C0, "    code = 0;\n" + C0E)]
REPL = {"p_12": F2V(L12, L21, CC), "p_1212": F2V(L12, L12, CC), "p_2112": F2V(L21, L12, CC),
        "p_12x": F2V(L12, L21), "p_1212x": F2V(L12, L12)}
# p_12 61, p_1212 67, p_2112 4 (0 of 119 nodes wrong: FIND1's bound n2 + n1 - 3, the other
# three's n1 + n2 - 3, code = 0 before the c1.len test; left: li r30,0's place and FIND1's addi on
# n1), p_12x 74, p_1212x 80.
# sixth round (on p_2112): FIND1's bound written so the constant goes with n2.
REPL = {"q_a": F2V("for (i = 0; i < n1 + (n2 - 3); i++)", L12, CC),
        "q_b": F2V("for (i = 0; i < n2 - 3 + n1; i++)", L12, CC),
        "q_c": F2V("for (i = 0; i < (n2 - 3) + n1; i++)", L12, CC),
        "q_d": F2V("for (i = 0; i < n1 - 3 + n2; i++)", L12, CC),
        "q_e": F2V("for (i = 0; i < n2 + (n1 - 3); i++)", L12, CC),
        "q_f": F2V("for (i = 0; i + 3 < n1 + n2; i++)", L12, CC),
        "q_g": F2V("for (i = 0; i < -3 + n2 + n1; i++)", L12, CC),
        "q_h": F2V("for (i = 0; i < n1 + n2 + -3; i++)", L12, CC)}
# q_a..q_e, q_g, q_h 67 (the compiler adds n1 + n2 first), q_f 30.
# seventh round (on p_12, FIND1's bound n1 + n2 - 3 as retail adds it: colsim wants FIND1's i
# numbered 78.5-84.5, above its p/bound temporaries and below its n1): FIND1's i (and t) as
# elements of a local int aggregate (R4's wave 59 lever: split into scalars numbered by first
# assignment).
F1X = "    SFD_MPV_FINDX(si, 0xCE, tmp1, pos, code, t, n1, n2, lim, p, i, found1)"


def KV(decl, iname, tname="t", where="    u8 *end;\n", base=None):
    v = base or F2V(L12, L21, CC)
    return v + [(F1X, F1X.replace(" t,", " %s," % tname).replace(" i,", " %s," % iname)), (where, where + decl)]


REPL = {"r_k2it": KV("    int k[2];\n", "k[0]", "k[1]"), "r_k2ti": KV("    int k[2];\n", "k[1]", "k[0]"),
        "r_st": KV("    struct { int i; int t; } k;\n", "k.i", "k.t"),
        "r_k2in": KV("    int k[2];\n", "k[0]", "t"), "r_k1": KV("    int k[1];\n", "k[0]", "t"),
        "r_top": KV("    int k[2];\n", "k[0]", "k[1]", where="    s32 sj;\n")}
# r_k2it 284 (480), r_k2ti 284 (480), r_st 284 (480), r_k2in 270 (479), r_k1 194 (479), r_top 269
# (480): int aggregates here stay in memory.
# eighth round: FIND1's loop counter as the optimizer's temporary (the loop walks p and the index
# is p - tmp), so it is numbered with the back end's: colsim wants it above the sj copies with
# the plain n2, or between the bound temporaries and n1 with the helper's n2.
N2T = "((si).c2.len < 3) ? (si).c2.len : 3"
N2M = "SfdMpvMin3(&(si).c2)"


def G1V(loop_body, n2=N2T, others=L12, minf="pi", extra=CC):
    pre = PRE.replace(N2T, n2)
    sx = mac(HDR.replace("SFD_MPV_SPLIT(", "SFD_MPV_SPLITX(") + NL + pre + loop_body.rstrip(NL))
    fx = OLDFIND.replace("SFD_MPV_FIND(", "SFD_MPV_FINDX(").replace("SFD_MPV_SPLIT(si", "SFD_MPV_SPLITX(si")
    v = S(others) + [(OLDFIND, OLDFIND + NL + (MINS[minf] if n2 == N2M else "") + sx + fx),
                     (F1CALL, F1CALL.replace("SFD_MPV_FIND(", "SFD_MPV_FINDX("))]
    return v + list(extra)


PD = """    for (p = tmp; p - tmp < n1 + n2 - 3; p++) {
        if ((t = fn_803D7224(p)) & (mask)) {
            code = t;
            pos = (si).c1.data + (si).c1.len - n1 + (p - tmp);
            goto found;
        }
    }
"""
PD2 = """    for (p = tmp; p < tmp + (n1 + n2 - 3); p++) {
        if ((t = fn_803D7224(p)) & (mask)) {
            code = t;
            pos = (si).c1.data + (si).c1.len - n1 + (p - tmp);
            goto found;
        }
    }
"""
PD3 = """    for (p = tmp; (i = p - tmp) < n1 + n2 - 3; p++) {
        if ((t = fn_803D7224(p)) & (mask)) {
            code = t;
            pos = (si).c1.data + (si).c1.len - n1 + i;
            goto found;
        }
    }
"""
IXB = """    for (i = 0; i < n1 + n2 - 3; i++) {
        if ((t = fn_803D7224(&tmp[i])) & (mask)) {
            code = t;
            pos = (si).c1.data + (si).c1.len - n1 + i;
            goto found;
        }
    }
"""
REPL = {"s_pd": G1V(PD), "s_pdm": G1V(PD, N2M), "s_pd2": G1V(PD2), "s_pd2m": G1V(PD2, N2M),
        "s_pd3": G1V(PD3), "s_pd3m": G1V(PD3, N2M), "s_ix": G1V(IXB), "s_ixm": G1V(IXB, N2M)}
# s_pd 40 (the index recomputed from p each pass), s_pdm 70, s_pd2 102 (475), s_pd2m 102 (475),
# s_pd3 88, s_pd3m 88, s_ix 86, s_ixm 67.
# ninth round: FIND1's scan loop in a source-only inline (its counter an inline local, numbered
# above SfdMpvChkSpace's: colsim's i > 92 with the plain n2), found index returned.
SCAN = """static inline s32 SfdMpvScan(u8 *tmp, s32 lim, u32 mask, u32 *code) {
    s32 i;
    u32 t;
    for (i = 0; i < lim; i++) {
        if ((t = fn_803D7224(&tmp[i])) & mask) {
            *code = t;
            return i;
        }
    }
    return -1;
}

"""
SCAN2 = """static inline s32 SfdMpvScan(u8 *tmp, s32 lim, u32 mask, u32 *code) {
    s32 i;
    u32 t;
    for (i = 0; i < lim; i++) {
        if ((t = fn_803D7224(&tmp[i])) & mask) {
            *code = t;
            break;
        }
    }
    return i;
}

"""
SC_A = """    if ((i = SfdMpvScan(tmp, n1 + n2 - 3, (mask), &code)) >= 0) {
        pos = (si).c1.data + (si).c1.len - n1 + i;
        goto found;
    }
"""
SC_B = """    if ((i = SfdMpvScan(tmp, n1 + n2 - 3, (mask), &code)) < n1 + n2 - 3) {
        pos = (si).c1.data + (si).c1.len - n1 + i;
        goto found;
    }
"""


def G2V(scan, call, n2=N2T):
    v = G1V(call, n2)
    return [(o, (scan + n) if o == OLDFIND else n) for o, n in v]


REPL = {"t_a": G2V(SCAN, SC_A), "t_b": G2V(SCAN2, SC_B)}
# t_a 50 (478), t_b 42 (477): the returned index adds a test and moves the found block.
# tenth round: the explicit split (lim = n2 + n1 - 3, p walked) as before, with code = 0 before
# the c1.len test, FIND1's n2 through the helper or not, and the declaration order of i/p/lim.
EXP = """    lim = n2 + n1 - 3;
    p = tmp;
    for (i = 0; i < lim; p++, i++) {
        if ((t = fn_803D7224(p)) & (mask)) {
            code = t;
            pos = (si).c1.data + (si).c1.len - n1 + i;
            goto found;
        }
    }
"""
DECL0 = "    s32 lim;\n    u8 *p;\n    s32 i;\n"


def G3V(n2=N2T, decl=None, f1body=EXP):
    v = G1V(f1body, n2, extra=CC)
    v = [(o, n) for o, n in v if o != OLDSPLIT]
    if decl:
        v.append((DECL0, decl))
    return v


REPL = {"u_x": G3V(), "u_xm": G3V(N2M), "u_xm_ipl": G3V(N2M, "    s32 i;\n    u8 *p;\n    s32 lim;\n"),
        "u_x_ipl": G3V(N2T, "    s32 i;\n    u8 *p;\n    s32 lim;\n")}
# u_x 80, u_xm 59, u_xm_ipl 55, u_x_ipl 75.
# eleventh round (on p_12's shape): FIND1's split and c2 search in a source-only inline whose
# counter is its own local (an inline local, numbered above SfdMpvChkSpace's), the caller's pos and
# code by pointer (*&x folds back to the variable), n1/n2 by value.
SPF = """static inline void SfdMpvSplitFind(SfdSjInfo *si, u8 *tmp, s32 n1, s32 n2, u32 mask, u8 **pos, u32 *code) {
    s32 i;
    u32 t;
    for (i = 0; i < n1 + n2 - 3; i++) {
        if ((t = fn_803D7224(&tmp[i])) & mask) {
            *code = t;
            *pos = si->c1.data + si->c1.len - n1 + i;
            return;
        }
    }
    *pos = fn_803D7038(si->c2.data, si->c2.len, mask);
    if (*pos != NULL) {
        *code = fn_803D7224(*pos);
    } else {
        *pos = NULL;
    }
}

"""
F1INL = """    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);
    if (pos != NULL) {
        code = fn_803D7224(pos);
    } else if (si.c2.len == 0) {
        pos = NULL;
    } else {
        n1 = (si.c1.len < 3) ? si.c1.len : 3;
        n2 = %s;
        memcpy(tmp1, si.c1.data + si.c1.len - n1, n1);
        memcpy(tmp1 + n1, si.c2.data, n2);
        SfdMpvSplitFind(&si, tmp1, n1, n2, 0xCE, &pos, &code);
    }
"""
FNDECL = "s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {\n"


def IV(inl=SPF, n2="(si.c2.len < 3) ? si.c2.len : 3", others=L12, cc=True):
    v = S(others) + [(FNDECL, inl + FNDECL), (F1CALL, F1INL.rstrip(NL) % n2)]
    return v + (CC if cc else [])


REPL = {"v_0": IV(), "v_m": [(OLDFIND, OLDFIND + NL + MINS["pi"])] + IV(n2="SfdMpvMin3(&si.c2)"), "v_nc": IV(cc=False)}
# v_0 2 (0 of 121 nodes wrong; left: li r30,0 ahead of the c1.len test), v_m 38, v_nc 15 (code
# one neighbour short; colsim: any site where FIND1's n1 is not live).
# twelfth round (code = 0 in retail's place): the whole forward search in the inline (n1/n2 by
# pointer too), or a pointer wrap at one of FIND1's call results outside the split loop.
FWD = """static inline void SfdMpvFindFwd(SfdSjInfo *si, u32 mask, u8 *tmp, s32 *n1, s32 *n2, u8 **pos, u32 *code) {
    s32 i;
    u32 t;
    *pos = fn_803D7038(si->c1.data, si->c1.len, mask);
    if (*pos != NULL) {
        *code = fn_803D7224(*pos);
    } else if (si->c2.len == 0) {
        *pos = NULL;
    } else {
        *n1 = (si->c1.len < 3) ? si->c1.len : 3;
        *n2 = (si->c2.len < 3) ? si->c2.len : 3;
        memcpy(tmp, si->c1.data + si->c1.len - *n1, *n1);
        memcpy(tmp + *n1, si->c2.data, *n2);
        for (i = 0; i < *n1 + *n2 - 3; i++) {
            if ((t = fn_803D7224(&tmp[i])) & mask) {
                *code = t;
                *pos = si->c1.data + si->c1.len - *n1 + i;
                return;
            }
        }
        *pos = fn_803D7038(si->c2.data, si->c2.len, mask);
        if (*pos != NULL) {
            *code = fn_803D7224(*pos);
        } else {
            *pos = NULL;
        }
    }
}

"""
SPFP = SPF.replace("s32 n1, s32 n2,", "s32 *n1, s32 *n2,").replace("n1 + n2 - 3", "*n1 + *n2 - 3").replace("- n1 + i", "- *n1 + i")


def IVX(edits=(), inl=SPF, cc=False):
    v = IV(inl=inl, cc=cc)
    out = []
    for o, n in v:
        for a, b in edits:
            if a in n:
                n = n.replace(a, b, 1)
        out.append((o, n))
    return out


REPL = {"w_a": S(L12) + [(FNDECL, FWD + FNDECL), (F1CALL, "    SfdMpvFindFwd(&si, 0xCE, tmp1, &n1, &n2, &pos, &code);")],
        "w_b": IVX([("SfdMpvSplitFind(&si, tmp1, n1, n2,", "SfdMpvSplitFind(&si, tmp1, &n1, &n2,")], inl=SPFP),
        "w_c": IVX([("    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);", "    pos = SfdMpvPtr(fn_803D7038(si.c1.data, si.c1.len, 0xCE));")]),
        "w_d": IVX([("    *pos = fn_803D7038(si->c2.data", "    *pos = SfdMpvPtr(fn_803D7038(si->c2.data")]),
        }
# w_a 15, w_b 15, w_c 17 (475: the wrap on pos's first web is not coalesced), w_d did not build.
# thirteenth round: pos given an earlier web (its first call's argument), so FIND1's results are
# later webs and a wrap there can coalesce; the tail wrap inside the inline.
TD = ("    *pos = fn_803D7038(si->c2.data, si->c2.len, mask);\n", "    *pos = SfdMpvPtr(fn_803D7038(si->c2.data, si->c2.len, mask));\n")
HE = ("    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);\n", "    pos = si.c1.data;\n    pos = fn_803D7038(pos, si.c1.len, 0xCE);\n")
HEW = ("    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);\n", "    pos = si.c1.data;\n    pos = SfdMpvPtr(fn_803D7038(pos, si.c1.len, 0xCE));\n")
REPL = {"w_d": IVX([TD]), "w_e0": IVX([HE]), "w_e": IVX([HEW]), "w_ed": IVX([HE, TD]), "w_ed2": IVX([HEW, TD])}
# w_d 17 (475), w_e0 15, w_e 17 (475), w_ed 17 (475), w_ed2 19 (476): FIND1's results never take a
# wrap's copy.
# fourteenth round (on v_nc): one more coalesced neighbour of code from a wrap after FIND1.
WR = {
    "a": ("    *pcode = code;\n", "    *pcode = SfdMpvResult(code);\n"),
    "b": ("    if (code & 0x80) {\n", "    if (SfdMpvResult(code) & 0x80) {\n"),
    "d": ("    if (q == NULL) {\n", "    if (SfdMpvPtr(q) == NULL) {\n"),
    "e": ("    switch (fn_803D7224(q)) {\n", "    switch (fn_803D7224(SfdMpvPtr(q))) {\n"),
    "f": ("            fn_803EF498(hn, sj, pos, r);\n", "            fn_803EF498(hn, sj, SfdMpvPtr(pos), r);\n"),
    "g": ("            q = pos;\n", "            q = SfdMpvPtr(pos);\n"),
    "i": ("        *code = fn_803D7224(*pos);\n", "        *code = SfdMpvResult(fn_803D7224(*pos));\n"),
    "j": ("        code = fn_803D7224(pos);\n    } else if", "        code = SfdMpvResult(fn_803D7224(pos));\n    } else if"),
    "k": ("            end = si.c1.data + si.c1.len;\n", "            end = SfdMpvPtr(si.c1.data + si.c1.len);\n"),
    "l": ("            r = end;\n", "            r = SfdMpvPtr(end);\n"),
    "m": ("        n1 = si.c1.len + si.c2.len - 3;\n", "        n1 = SfdMpvResult(si.c1.len + si.c2.len - 3);\n"),
}
REPL = {"x_" + k: IVX([e]) for k, e in WR.items()}
# x_a, x_b, x_d, x_e, x_f, x_g, x_i, x_j, x_k, x_l, x_m 15 (code's degree 72 in all).
# fifteenth round (on v_nc): the inline returns the position (its own local for the c2 search, or
# its result) and takes only code by pointer: a copy into the caller's pos after FIND1's loop.
SPR = """static inline u8 *SfdMpvSplitFind(SfdSjInfo *si, u8 *tmp, s32 n1, s32 n2, u32 mask, u32 *code) {
    s32 i;
    u32 t;
    u8 *p;
    for (i = 0; i < n1 + n2 - 3; i++) {
        if ((t = fn_803D7224(&tmp[i])) & mask) {
            *code = t;
            return si->c1.data + si->c1.len - n1 + i;
        }
    }
    p = fn_803D7038(si->c2.data, si->c2.len, mask);
    if (p != NULL) {
        *code = fn_803D7224(p);
    } else {
        p = NULL;
    }
    return p;
}

"""
SPL = SPF.replace("""    *pos = fn_803D7038(si->c2.data, si->c2.len, mask);
    if (*pos != NULL) {
        *code = fn_803D7224(*pos);
    } else {
        *pos = NULL;
    }
}""", """    {
        u8 *f = fn_803D7038(si->c2.data, si->c2.len, mask);
        if (f != NULL) {
            *code = fn_803D7224(f);
        } else {
            f = NULL;
        }
        *pos = f;
    }
}""")
SPL2 = SPF.replace("""    *pos = fn_803D7038(si->c2.data, si->c2.len, mask);
    if (*pos != NULL) {
        *code = fn_803D7224(*pos);
    } else {
        *pos = NULL;
    }
}""", """    f = fn_803D7038(si->c2.data, si->c2.len, mask);
    if (f != NULL) {
        *code = fn_803D7224(f);
    } else {
        f = NULL;
    }
    *pos = f;
}""").replace("    u32 t;\n", "    u32 t;\n    u8 *f;\n", 1)
assert SPL != SPF and SPL2 != SPF
CALLR = ("SfdMpvSplitFind(&si, tmp1, n1, n2, 0xCE, &pos, &code);", "pos = SfdMpvSplitFind(&si, tmp1, n1, n2, 0xCE, &code);")
REPL = {"y_r": IVX([CALLR], inl=SPR), "y_l": IVX(inl=SPL), "y_l2": IVX(inl=SPL2)}
# y_r 6 (476: code right, +2 neighbours, but the returned position is not coalesced with pos: an mr
# and the c2 search's else re-shaped), y_l 20 (476), y_l2 20 (476).
# sixteenth round (on v_nc): a nested wrap on a backward-search result (two copies into FINDB's
# later web of pos), and the FINDB split's position wrapped.
DW1 = ("        pos = SfdMpvPtr(fn_803D7124((si).c2.data + (si).c2.len, (si).c2.len, (mask)));           \\",
       "        pos = SfdMpvPtr(SfdMpvPtr(fn_803D7124((si).c2.data + (si).c2.len, (si).c2.len, (mask))));\\")
DW2 = ("    pos = SfdMpvPtr(fn_803D7124((si).c1.data + (si).c1.len, (si).c1.len, (mask)));               \\",
       "    pos = SfdMpvPtr(SfdMpvPtr(fn_803D7124((si).c1.data + (si).c1.len, (si).c1.len, (mask))));    \\")
REPL = {"z_dw1": IVX() + [DW1], "z_dw2": IVX() + [DW2]}
# z_dw1 15, z_dw2 15 (a nested wrap adds nothing).
# seventeenth round (coordinator, wave 60 X2: a dead declaration initialiser is the variable's first
# assignment): pos = NULL at its declaration so FIND1's results are later webs of pos, where an
# identity wrap's copy can coalesce (code's missing neighbour).
PD0 = ("    u32 t;\n    u8 *pos;\n", "    u32 t;\n    u8 *pos = NULL;\n")
HW = ("    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);\n", "    pos = SfdMpvPtr(fn_803D7038(si.c1.data, si.c1.len, 0xCE));\n")
REPL = {"d_0": IVX([PD0]), "d_hw": IVX([PD0, HW]), "d_td": IVX([PD0, TD]), "d_r": IVX([PD0, CALLR], inl=SPR),
        "d_hwtd": IVX([PD0, HW, TD])}
# d_0 15, d_hw 17 (475), d_td 17 (475), d_r 6 (476), d_hwtd 19 (476): the dead initialiser does not
# let FIND1's copies coalesce (FIND1's pos has 27 neighbours; FINDB's later web 16).
# eighteenth round (on v_nc): FINDB's split position through an inline's local (a copy into FINDB's
# later web of pos, live where code is), FINDB-only copy of the split.
AT = """static inline u8 *SfdMpvPosAt(SfdChunk *c, s32 n, s32 i) {
    u8 *p = c->data + c->len - n + i;
    return p;
}

"""
AT2 = """static inline u8 *SfdMpvPosAt(SfdChunk *c, s32 n, s32 i) {
    return c->data + c->len - n + i;
}

"""


def FBI(at, body_old="pos = (si).c1.data + (si).c1.len - n1 + i;", body_new="pos = SfdMpvPosAt(&(si).c1, n1, i);"):
    v = IVX()
    v = [(o, (at + n) if o == FNDECL else n) for o, n in v]
    body = BODY.replace(body_old, body_new)
    sy = mac(HDR.replace("SFD_MPV_SPLIT(", "SFD_MPV_SPLITY(") + NL + PRE + "    " + L12 + " {" + NL + body % "&tmp[i]")
    by = OLDFINDB.replace("SFD_MPV_FINDB(", "SFD_MPV_FINDBY(").replace("SFD_MPV_SPLIT(si", "SFD_MPV_SPLITY(si")
    return v + [(OLDFINDB, OLDFINDB + NL + sy + by), (FBCALL, FBCALL.replace("SFD_MPV_FINDB(", "SFD_MPV_FINDBY("))]


REPL = {"e_at": FBI(AT), "e_at2": FBI(AT2), "e_ptr": FBI("", body_new="pos = SfdMpvPtr((si).c1.data + (si).c1.len - n1 + i);")}
# e_at 15, e_at2 15, e_ptr 15 (an add's result is written straight into pos).
# nineteenth round (on v_nc): the backward search's results through an inline with a local (one
# more copy into FINDB's later web?), or the search itself as an inline returning its local.
PL = """static inline u8 *SfdMpvPtrL(u8 *p) {
    u8 *q = p;
    return q;
}

"""
BW = """static inline u8 *SfdMpvBwd(SfdChunk *c, u32 mask) {
    u8 *p = fn_803D7124(c->data + c->len, c->len, mask);
    return p;
}

"""
B1O = "SfdMpvPtr(fn_803D7124((si).c2.data + (si).c2.len, (si).c2.len, (mask)))"
B2O = "SfdMpvPtr(fn_803D7124((si).c1.data + (si).c1.len, (si).c1.len, (mask)))"


def FBW(inl, r1, r2):
    v = IVX()
    v = [(o, (inl + n) if o == FNDECL else n) for o, n in v]
    by = OLDFINDB.replace("SFD_MPV_FINDB(", "SFD_MPV_FINDBY(")
    for o, n in ((B1O, r1), (B2O, r2)):
        if n:
            k = by.index(o)
            line_end = by.index("\\", k)
            seg = by[k:line_end]
            new = n + ";"
            seg_new = seg.replace(o + ";", new)
            # keep the macro line width (pad or overflow is fine for the compiler)
            by = by[:k] + seg_new.rstrip() + " " + by[line_end:]
    return v + [(OLDFINDB, OLDFINDB + NL + by), (FBCALL, FBCALL.replace("SFD_MPV_FINDB(", "SFD_MPV_FINDBY("))]


REPL = {"f_pl1": FBW(PL, "SfdMpvPtrL(fn_803D7124((si).c2.data + (si).c2.len, (si).c2.len, (mask)))", None),
        "f_pl12": FBW(PL, "SfdMpvPtrL(fn_803D7124((si).c2.data + (si).c2.len, (si).c2.len, (mask)))",
                      "SfdMpvPtrL(fn_803D7124((si).c1.data + (si).c1.len, (si).c1.len, (mask)))"),
        "f_bw": FBW(BW, "SfdMpvBwd(&(si).c2, (mask))", "SfdMpvBwd(&(si).c1, (mask))"),
        "f_bwp": FBW(BW, "SfdMpvPtr(SfdMpvBwd(&(si).c2, (mask)))", "SfdMpvPtr(SfdMpvBwd(&(si).c1, (mask)))")}
# f_pl1 15, f_pl12 15, f_bw 15, f_bwp 15.
# NOTE: IVX applies its edits only inside the replacement texts, so the fourteenth round's edits
# a, b, d, e, f, g, k, l, m and the seventeenth round's PD0 never reached the function (unchanged
# v_nc, 15); i, j, TD, HW, HE, CALLR did apply. Twentieth round: those edits again, as anchors on
# the function itself, and the coordinator's dead declaration initialisers (wave 60 X2), one
# variable at a time.
DECL = "    u32 code;\n    u32 c;\n    u32 t;\n    u8 *pos;\n    s32 n1;\n    s32 n2;\n    s32 lim;\n    u8 *p;\n    s32 i;\n    u8 *end;\n"
INITS = {"code": "0", "c": "0", "t": "0", "pos": "NULL", "n1": "0", "n2": "0", "lim": "0", "p": "NULL",
         "i": "0", "end": "NULL"}


def DI(*names):
    d = DECL
    for nm in names:
        for l in d.split("\n"):
            if l.endswith(" " + nm + ";") or l.endswith("*" + nm + ";"):
                d = d.replace(l + "\n", l[:-1] + " = " + INITS[nm] + ";\n", 1)
                break
        else:
            raise AssertionError(nm)
    return [(DECL, d)]


REPL = {"xb_" + k: IVX() + [e] for k, e in WR.items() if k not in "ij"}
REPL.update({"dd_" + k: IVX() + DI(k) for k in INITS})
REPL["dd_err"] = IVX() + [("    s32 err;\n    u32 code;\n", "    s32 err = 0;\n    u32 code;\n")]
# xb_a, xb_b, xb_d, xb_e, xb_f, xb_g, xb_k, xb_l, xb_m 15; dd_code, dd_c, dd_t, dd_pos, dd_n1, dd_n2,
# dd_lim, dd_p, dd_i, dd_end, dd_err 15 (all unchanged: no dead initialiser renumbers anything here,
# and no wrap on a first web makes a node).
# twenty-first round (on v_nc): identity wraps on the tmp3/tmp4 searches' results (SFD_MPV_FIND is
# now theirs alone; later webs of pos, live where code is), and on the split loop's position.
FA = ("    pos = fn_803D7038((si).c1.data, (si).c1.len, (mask));", "    pos = SfdMpvPtr(fn_803D7038((si).c1.data, (si).c1.len, (mask)));")
FB = ("        pos = fn_803D7038((si).c2.data, (si).c2.len, (mask));", "        pos = SfdMpvPtr(fn_803D7038((si).c2.data, (si).c2.len, (mask)));")


def F3(*eds):
    t = OLDFIND
    for a, b in eds:
        assert a in t, a
        t = t.replace(a, b, 1)
    return IVX() + [(OLDFIND, t)]


SB = "pos = SfdMpvPtr((si).c1.data + (si).c1.len - n1 + i);"
REPL = {"g3_a": F3(FA), "g3_b": F3(FB), "g3_ab": F3(FA, FB),
        "g3_s": [(o, n.replace("pos = (si).c1.data + (si).c1.len - n1 + i;", SB)) for o, n in IVX()]}
assert SB in REPL["g3_s"][0][1]
# g3_a, g3_b, g3_ab, g3_s 15 (object identical to v_nc: the tmp3/tmp4 results already pass through a
# coalesced temp; code is dead there anyway).
# colsim on v_nc: a second coalesced copy beside FIND1's head result (node 103), the inline's c2
# result (117) or FINDB's results works. Twenty-second round: the seventeenth round's dead
# initialiser on pos again, now applied, with the head / tail wraps (FIND1's pos no longer the
# first web?).
REPL = {"dp_hw": IVX([HW]) + DI("pos"), "dp_td": IVX([TD]) + DI("pos"), "dp_hwtd": IVX([HW, TD]) + DI("pos"),
        "dp_hew": IVX([HEW]) + DI("pos"), "dp_r": IVX([CALLR], inl=SPR) + DI("pos"),
        "dp_ci": IVX([("        *code = fn_803D7224(*pos);\n", "        *code = SfdMpvResult(fn_803D7224(*pos));\n")]) + DI("code"),
        "dp_cj": IVX([("        code = fn_803D7224(pos);\n    } else if", "        code = SfdMpvResult(fn_803D7224(pos));\n    } else if")]) + DI("code")}
# dp_hw 17 (475), dp_td 17 (475), dp_hwtd 19 (476), dp_hew 17 (475), dp_r 6 (476: the inline's own
# local for the c2 result is a variable and is not coalesced with pos), dp_ci 15, dp_cj 15.
# twenty-third round (on v_nc): an identity wrap on the split loop's position inside the inline
# (a coalesced temp beside pos while code is live), or the position from a returning inline.
LP = "            *pos = si->c1.data + si->c1.len - n1 + i;\n"
AT3 = AT2.replace("SfdMpvPosAt", "SfdMpvPosAt")
REPL = {"sp_w": IVX([(LP, "            *pos = SfdMpvPtr(si->c1.data + si->c1.len - n1 + i);\n")]),
        "sp_at2": [(o, (AT2.replace("SfdMpvAt", "SfdMpvPosAt") + n) if o == FNDECL else n) for o, n in
                   IVX([(LP, "            *pos = SfdMpvPosAt(&si->c1, n1, i);\n")])],
        "sp_wtd": IVX([(LP, "            *pos = SfdMpvPtr(si->c1.data + si->c1.len - n1 + i);\n"), TD])}
# sp_w 15, sp_at2 15 (both object-identical to v_nc: a wrap on an add is propagated away),
# sp_wtd 17 (475).
# twenty-fourth round (on v_nc): an identity wrap on the split loop's call result t in the macro
# split (FINDB's, tmp3's and tmp4's: t's webs there; code live in FINDB's), shared or FINDB-only,
# with and without a dead initialiser on t.
TW = ("(t = fn_803D7224(%s))", "(t = SfdMpvResult(fn_803D7224(%s)))")
assert TW[0] in BODY
TWS = [(OLDSPLIT, mac(HDR + NL + PRE + "    " + L12 + " {" + NL + BODY.replace(*TW) % "&tmp[i]"))]
REPL = {"tw_all": TWS + IVX()[1:],
        "tw_fb": FBI("", body_old=TW[0], body_new=TW[1]),
        "tw_fbd": FBI("", body_old=TW[0], body_new=TW[1]) + DI("t"),
        "tw_alld": TWS + IVX()[1:] + DI("t")}
assert IVX()[0][0] == OLDSPLIT and "SfdMpvResult(fn_803D7224(&tmp[i]))" in REPL["tw_all"][0][1]
# tw_all, tw_fb, tw_fbd, tw_alld 15 (the wrap on t is propagated away).
# colsim order on v_nc: hn and len go by cost, code by degree 28 right after sj: code needs one more
# permanent neighbour, and the permanent ones it has are mostly call-result temps coalesced with r3
# (103: FIND1's head result, 117: the inline's c2 result, 141/157: FINDB's). Twenty-fifth round (on
# v_nc): a call result taken into a variable while code is live (fn_803F7368's into err, the
# switch value into c or t), plain C with no wrap.
ER = ("    if (fn_803F7368(&si, code, q) != 0) {\n", "    if ((err = fn_803F7368(&si, code, q)) != 0) {\n")
SWC = ("    switch (fn_803D7224(q)) {\n", "    switch (c = fn_803D7224(q)) {\n")
SWT = ("    switch (fn_803D7224(q)) {\n", "    switch (t = fn_803D7224(q)) {\n")
SWC2 = ("    switch (fn_803D7224(q)) {\n", "    c = fn_803D7224(q);\n    switch (c) {\n")
REPL = {"cr_er": IVX() + [ER], "cr_swc": IVX() + [SWC], "cr_swt": IVX() + [SWT], "cr_swc2": IVX() + [SWC2],
        "cr_erswc": IVX() + [ER, SWC]}
# cr_er, cr_swc, cr_swt, cr_swc2, cr_erswc 15 (a result used only in compares stays in r3: no temp).
# The 14 coalesced neighbours of code are all call results / loads moved into an argument or a later
# web (103 111 97 117 105 157 93 141 94 143 144 58 60 57). One more exists unused: 102, the c1.len
# load of the c1.len == 0 test, coalesced into r4 for the head search, which code misses only
# because the li of code = 0 is ordered after "mr r4" in the head block (retail: lwz r3; li r30,0;
# li r5; bl). Twenty-sixth round (on v_nc, diagnostic): the li of code = 0 moved inside the head
# call's arguments, and code = 0 in an else of the c1.len test.
HC = "    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);\n"
def KC(new, c0=C0E):
    return [(o, n.replace(HC, new)) for o, n in IVX()] + [(C0, c0)]
REPL = {"k_a": KC("    pos = fn_803D7038(si.c1.data, si.c1.len, (code = 0, 0xCE));\n"),
        "k_b": KC("    pos = fn_803D7038(si.c1.data, (code = 0, si.c1.len), 0xCE);\n"),
        "k_c": KC("    pos = fn_803D7038((code = 0, si.c1.data), si.c1.len, 0xCE);\n"),
        "k_d": KC(HC, C0E.replace("    }\n", "    } else {\n        code = 0;\n    }\n")),
        "k_e": KC("    code = 0, pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);\n")}
for k, v in REPL.items():
    assert any(HC not in n and "fn_803D7038(si.c1.data" in n or "code = 0" in n for o, n in v), k
# k_a, k_b, k_c, k_d, k_e 15 (the head block's order is fixed: lwz r3, mr r4, li code, li r5).
# FINDB's split loop tests r3 directly (its t is dead: c is unused), FIND1's inline loop has two
# coalesced temps (111 and the inline's t, 97). Twenty-seventh round (on v_nc): FIND1's head search
# through an inline with its own local (a second temp beside 103 while code is live).
HL = """static inline u8 *SfdMpvFwdFind(u8 *data, s32 len, u32 mask) {
    u8 *p = fn_803D7038(data, len, mask);
    return p;
}

"""
HL2 = """static inline u8 *SfdMpvFwdFind(SfdChunk *c, u32 mask) {
    u8 *p = fn_803D7038(c->data, c->len, mask);
    return p;
}

"""
HT = """static inline void SfdMpvFwdFind(SfdChunk *c, u32 mask, u8 **pos) {
    u8 *p = fn_803D7038(c->data, c->len, mask);
    *pos = p;
}

"""
def HV(inl, call):
    return [(o, (inl + n) if o == FNDECL else n.replace(HC, call)) for o, n in IVX()]
REPL = {"h_l": HV(HL, "    pos = SfdMpvFwdFind(si.c1.data, si.c1.len, 0xCE);\n"),
        "h_l2": HV(HL2, "    pos = SfdMpvFwdFind(&si.c1, 0xCE);\n"),
        "h_t": HV(HT, "    SfdMpvFwdFind(&si.c1, 0xCE, &pos);\n")}
# h_l, h_l2, h_t 17 (475: the inline's result is compared before the copy into pos, a first web:
# mr. r0,r3; mr r22,r0).
# twenty-eighth round (on v_nc): fn_803F42F4's head, n1 = si.c1.len as n1's first web before the
# c1.len check and passed to the head search (FIND1's ternary n1 then a later web; the li of
# code = 0 beside a copy of a variable rather than of the CSE'd load).
N1H = "    n1 = si.c1.len;\n    if (n1 == 0) {\n        return 0;\n    }\n    code = 0;\n"
N1IF = ("        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n",
        "        if (si.c1.len < 3) {\n            n1 = si.c1.len;\n        } else {\n            n1 = 3;\n        }\n")
REPL = {"nl_a": KC("    pos = fn_803D7038(si.c1.data, n1, 0xCE);\n", N1H),
        "nl_b": [(o, n.replace(*N1IF)) for o, n in KC("    pos = fn_803D7038(si.c1.data, n1, 0xCE);\n", N1H)],
        "nl_c": KC(HC, N1H),
        "nl_d": [(o, n.replace(*N1IF)) for o, n in KC(HC, N1H)]}
assert N1IF[0] in F1INL
# nl_a 15, nl_b 50, nl_c 15, nl_d 50 (the head block keeps mr r4 ahead of the li of code).
# twenty-ninth round (on v_nc, diagnostics of the head block's order): code = 0 between a first
# assignment of pos (c1.data) and the call, code used in the length argument.
REPL = {"q_a": KC("    pos = fn_803D7038(si.c1.data, si.c1.len + code, 0xCE);\n"),
        "q_b": KC("    pos = si.c1.data;\n    code = 0;\n    pos = fn_803D7038(pos, si.c1.len, 0xCE);\n", C0E),
        "q_c": KC("    n1 = si.c1.len;\n    code = 0;\n    pos = fn_803D7038(si.c1.data, n1, 0xCE);\n", C0E)}
# q_a 17 (an add is kept), q_b 15, q_c 15.
# thirtieth round (on v_nc): FINDB's split n1 / n2 through a min inline (its result a temporary
# coalesced into the later web, one more neighbour of code), FINDB-only copy of the split; the
# inline's own form with a local (pi/pt) or a bare ternary return (pr).
MINS["pr"] = """static inline s32 SfdMpvMin3(SfdChunk *c) {
    return (c->len < 3) ? c->len : 3;
}

"""
P1 = "    n1 = ((si).c1.len < 3) ? (si).c1.len : 3;\n"
P2 = "    n2 = ((si).c2.len < 3) ? (si).c2.len : 3;\n"
assert P1 in PRE and P2 in PRE


def FBP(minf, which):
    pre = PRE
    if "1" in which:
        pre = pre.replace(P1, "    n1 = SfdMpvMin3(&(si).c1);\n")
    if "2" in which:
        pre = pre.replace(P2, "    n2 = SfdMpvMin3(&(si).c2);\n")
    v = [(o, (MINS[minf] + n) if o == FNDECL else n) for o, n in IVX()]
    sy = mac(HDR.replace("SFD_MPV_SPLIT(", "SFD_MPV_SPLITY(") + NL + pre + "    " + L12 + " {" + NL + BODY % "&tmp[i]")
    by = OLDFINDB.replace("SFD_MPV_FINDB(", "SFD_MPV_FINDBY(").replace("SFD_MPV_SPLIT(si", "SFD_MPV_SPLITY(si")
    return v + [(OLDFINDB, OLDFINDB + NL + sy + by), (FBCALL, FBCALL.replace("SFD_MPV_FINDB(", "SFD_MPV_FINDBY("))]


REPL = {"mn_%s%s" % (m, w): FBP(m, w) for m in ("pi", "pt", "pr") for w in ("1", "2", "12")}
# mn_pi1 37, mn_pi2 15, mn_pi12 37, mn_pt1 15, mn_pt2 15, mn_pt12 15, mn_pr1 15, mn_pr2 15,
# mn_pr12 15 (no node is added: the min inline's result is propagated into the ternary web).
# Stopped here (attempt budget). colsim on v_nc: code needs a 27th permanent neighbour (12
# physical + 14 coalesced now); no numbering can give it (every pair swap fails; the endgame is
# sj by cost, then code by degree 28). v_0 (code = 0 ahead of the c1.len check) has every register
# right and only its li in the check's block. Final: v_0 applied to the source.
REPL = {"v_0": IV(), "v_nc": IV(cc=False)}
# tools/lifenum.py (wave 60 X2) on v_nc (--anchor "s32 *pcode, s32 *more) {", --search 15000 --seeds 4
# --verify): model check 38 of 38; best 2 values off (v33 len / v40 code swapped) for every
# declaration order and set of dead initialisers; verify 15 rows. Confirms the colsim reading:
# code's missing neighbour is not a numbering.
