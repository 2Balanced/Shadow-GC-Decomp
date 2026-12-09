# wave 60 C2: fn_803F770C with the searches as source-only inline functions (forward search
# SfdMpvFindX for FIND1/3/4, backward SfdMpvFindBX for FINDB): their locals are depth-1 inline
# locals numbered in source order descending, so FIND1's sit above FINDB's (colsim's wish).
SCORE = ["fn_803F770C"]
_T = open("src/CRI/sfd_mpv.c", encoding="utf-8").read()
FN = "s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {\n"
_i = _T.index(FN)
_j = _T.index("\n}\n", _i) + 3
OLDFN = _T[_i:_j]

SPLIT = """        n1 = (si->c1.len < 3) ? si->c1.len : 3;
        n2 = (si->c2.len < 3) ? si->c2.len : 3;
        memcpy(tmp, si->c1.data + si->c1.len - n1, n1);
        memcpy(tmp + n1, si->c2.data, n2);
        lim = n2 + n1 - 3;
        p = tmp;
        for (i = 0; i < lim; p++, i++) {
            if ((t = %(T)s) & mask) {
                *code = t;
                pos = si->c1.data + si->c1.len - n1 + i;
                goto found;
            }
        }
"""
FWD = """static inline u8 *SfdMpvFindX(SfdSjInfo *si, u32 mask, u8 *tmp, u32 *code) {
%(D)s    pos = fn_803D7038(si->c1.data, si->c1.len, mask);
    if (pos != NULL) {
        *code = fn_803D7224(pos);
    } else if (si->c2.len == 0) {
        pos = NULL;
    } else {
%(S)s        pos = fn_803D7038(si->c2.data, si->c2.len, mask);
        if (pos != NULL) {
            *code = fn_803D7224(pos);
        } else {
            pos = NULL;
        }
    }
found:
    return pos;
}

"""
BWD = """static inline u8 *SfdMpvFindBX(SfdSjInfo *si, u32 mask, u8 *tmp, u32 *code) {
%(D)s    if (si->c2.len != 0) {
        pos = %(W1)s;
        if (pos != NULL) {
            *code = fn_803D7224(pos);
            goto found;
        }
%(S)s    }
    pos = %(W2)s;
    if (pos != NULL) {
        *code = fn_803D7224(pos);
    } else {
        pos = NULL;
    }
found:
    return pos;
}

"""
B1 = "fn_803D7124(si->c2.data + si->c2.len, si->c2.len, mask)"
B2 = "fn_803D7124(si->c1.data + si->c1.len, si->c1.len, mask)"
DEC = {"d0": ["pos", "n1", "n2", "lim", "p", "i", "t"]}
TY = {"pos": "u8 *", "n1": "s32 ", "n2": "s32 ", "lim": "s32 ", "p": "u8 *", "i": "s32 ", "t": "u32 "}


def decl(order):
    return "".join("    %s%s;\n" % (TY[v], v) for v in order)


BODY = """s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {
    s32 sj;
    SfdSjInfo si;
    u8 tmp1[8];
    u8 tmp2[8];
    u8 tmp3[8];
    u8 tmp4[8];
    u8 *q;
    u8 *r;
    s32 err;
    u32 code;
    u32 c;
    u8 *pos;
    s32 n1;
    u8 *end;
    sj = hn->x1FC8;
    *len = 0;
    *pcode = 0;
    *more = 0;
    if ((err = fn_803EF8B8(hn, sj, &si)) != 0) {
        return err;
    }
    if (si.c1.len == 0) {
        return 0;
    }
    code = 0;
    pos = SfdMpvFindX(&si, 0xCE, tmp1, &code);
    if (pos != si.c1.data) {
        if (pos != NULL) {
            *len = SfdMpvOff(&si, pos);
        } else {
            n1 = si.c1.len + si.c2.len - 3;
            *len = (n1 < 0) ? 0 : n1;
        }
        if (*len > 0) {
            *more = 1;
        }
        return 0;
    }
    *pcode = code;
    *len = 4;
    if (code & 0x80) {
        return 0;
    }
    fn_803EF4F4(hn, sj, &q, &r);
    if (fn_803F7368(&si, code, q) != 0) {
        q = NULL;
        if (si.c2.len == 0) {
            end = si.c1.data + si.c1.len;
        } else {
            end = si.c2.data + si.c2.len;
        }
        if (r != end) {
            r = end;
            pos = SfdMpvFindBX(&si, 0xCC, tmp2, &c);
            q = pos;
            fn_803EF498(hn, sj, pos, r);
        }
    }
    if (q == NULL) {
        return SfdMpvChkSpace(hn);
    }
    switch (fn_803D7224(q)) {
    case 8:
        if (code & 0x40) {
            pos = SfdMpvFindX(&si, 8, tmp3, &c);
            if (pos == NULL || pos == q) {
                return SfdMpvChkSpace(hn);
            }
        }
        break;
    case 4:
        if (code & 0x48) {
            pos = SfdMpvFindX(&si, 4, tmp4, &c);
            if (pos == NULL || pos == q) {
                return SfdMpvChkSpace(hn);
            }
        }
        break;
    case 0x40:
    case 0x80:
        break;
    }
    *len = SfdMpvOff(&si, q);
    return 0;
}
"""


def variant(fd="d0", bd="d0", w1=B1, w2=B2, t="fn_803D7224(p)", body=BODY, extra=()):
    fd = DEC.get(fd, fd.split() if isinstance(fd, str) else fd)
    bd = DEC.get(bd, bd.split() if isinstance(bd, str) else bd)
    s = SPLIT % {"T": t}
    inl = FWD % {"D": decl(fd), "S": s} + BWD % {"D": decl(bd), "S": s.replace("        ", "    ", 0), "W1": w1, "W2": w2}
    b = body
    for old, new in extra:
        assert old in b, old
        b = b.replace(old, new, 1)
    return [(OLDFN, inl + b)]


P1 = "SfdMpvPtr(" + B1 + ")"
P2 = "SfdMpvPtr(" + B2 + ")"
REPL = {"i0": variant(), "i_pp": variant(w1=P1, w2=P2),
        "i_d1": variant(fd="t i p lim n2 n1 pos", bd="t i p lim n2 n1 pos"),
        "i_d1pp": variant(fd="t i p lim n2 n1 pos", bd="t i p lim n2 n1 pos", w1=P1, w2=P2)}
# second round: retail's lim = n1 + n2 - 3 (addi from n2, then add n1), in the inline searches.
SPLIT = SPLIT.replace("lim = n2 + n1 - 3;", "lim = n1 + n2 - 3;")
REPL = {"q0": variant(), "q_pp": variant(w1=P1, w2=P2)}
