# wave 60 C2: fn_803F770C with the split search's variables declared in a block of their own (each
# expansion gets its own n1/n2/lim/p/i/t: declared locals numbered in reverse declaration order,
# FIND1's block first in the text so highest), lim = n1 + n2 - 3 (retail's addi from n2).
SCORE = ["fn_803F770C"]
_T = open("src/CRI/sfd_mpv.c", encoding="utf-8").read()
FN = "s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {\n"
_i = _T.index(FN)
_j = _T.index("\n}\n", _i) + 3
OLDFN = _T[_i:_j]
TY = {"pos": "u8 *", "n1": "s32 ", "n2": "s32 ", "lim": "s32 ", "p": "u8 *", "i": "s32 ", "t": "u32 "}


def decl(order, ind):
    return "".join("%s%s%s;\n" % (ind, TY[v], v) for v in order)


def split(order, ind, tmp, mask, code, found, t="fn_803D7224(p)", nn="n1 + n2 - 3", pre=""):
    s = """{
%(D)s%(P)sn1 = (si.c1.len < 3) ? si.c1.len : 3;
%(I)sn2 = (si.c2.len < 3) ? si.c2.len : 3;
%(I)smemcpy(%(tmp)s, si.c1.data + si.c1.len - n1, n1);
%(I)smemcpy(%(tmp)s + n1, si.c2.data, n2);
%(I)slim = %(nn)s;
%(I)sp = %(tmp)s;
%(I)sfor (i = 0; i < lim; p++, i++) {
%(I)s    if ((t = %(T)s) & %(mask)s) {
%(I)s        %(code)s = t;
%(I)s        pos = si.c1.data + si.c1.len - n1 + i;
%(I)s        goto %(found)s;
%(I)s    }
%(I)s}
%(O)s}
"""
    return s % {"D": decl(order, ind + "    "), "P": ind + "    " + pre, "I": ind + "    ", "O": ind,
                "tmp": tmp, "mask": mask, "code": code, "found": found, "T": t, "nn": nn}


def fwd(order, tmp, mask, code, found, ind="    ", **kw):
    return """%(I)spos = fn_803D7038(si.c1.data, si.c1.len, %(mask)s);
%(I)sif (pos != NULL) {
%(I)s    %(code)s = fn_803D7224(pos);
%(I)s} else if (si.c2.len == 0) {
%(I)s    pos = NULL;
%(I)s} else {
%(I)s    %(S)s%(I)s    pos = fn_803D7038(si.c2.data, si.c2.len, %(mask)s);
%(I)s    if (pos != NULL) {
%(I)s        %(code)s = fn_803D7224(pos);
%(I)s    } else {
%(I)s        pos = NULL;
%(I)s    }
%(I)s}
%(found)s:
""" % {"I": ind, "mask": mask, "code": code, "found": found, "S": split(order, ind + "    ", tmp, mask, code, found, **kw)}


def bwd(order, tmp, mask, code, found, ind="            ", w1="SfdMpvPtr(", w2="SfdMpvPtr(", **kw):
    e1 = ")" if w1 else ""
    e2 = ")" if w2 else ""
    return """%(I)sif (si.c2.len != 0) {
%(I)s    pos = %(W1)sfn_803D7124(si.c2.data + si.c2.len, si.c2.len, %(mask)s)%(E1)s;
%(I)s    if (pos != NULL) {
%(I)s        %(code)s = fn_803D7224(pos);
%(I)s        goto %(found)s;
%(I)s    }
%(I)s    %(S)s%(I)s}
%(I)spos = %(W2)sfn_803D7124(si.c1.data + si.c1.len, si.c1.len, %(mask)s)%(E2)s;
%(I)sif (pos != NULL) {
%(I)s    %(code)s = fn_803D7224(pos);
%(I)s} else {
%(I)s    pos = NULL;
%(I)s}
%(found)s:
""" % {"I": ind, "mask": mask, "code": code, "found": found, "W1": w1, "W2": w2, "E1": e1, "E2": e2,
       "S": split(order, ind + "    ", tmp, mask, code, found, **kw)}


HEAD = """s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {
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
    s32 n;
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
"""
MID1 = """    if (pos != si.c1.data) {
        if (pos != NULL) {
            *len = SfdMpvOff(&si, pos);
        } else {
            n = si.c1.len + si.c2.len - 3;
            *len = (n < 0) ? 0 : n;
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
"""
MID2 = """            q = pos;
            fn_803EF498(hn, sj, pos, r);
        }
    }
    if (q == NULL) {
        return SfdMpvChkSpace(hn);
    }
    switch (fn_803D7224(q)) {
    case 8:
        if (code & 0x40) {
"""
MID3 = """            if (pos == NULL || pos == q) {
                return SfdMpvChkSpace(hn);
            }
        }
        break;
    case 4:
        if (code & 0x48) {
"""
TAIL = """            if (pos == NULL || pos == q) {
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


def body(o1, ob, o3, o4, kw1=None, kwb=None, kw3=None, kw4=None):
    return (HEAD + fwd(o1, "tmp1", "0xCE", "code", "found1", **(kw1 or {})) + MID1
            + bwd(ob, "tmp2", "0xCC", "c", "found2", **(kwb or {})) + MID2
            + fwd(o3, "tmp3", "8", "c", "found3", ind="            ", **(kw3 or {})) + MID3
            + fwd(o4, "tmp4", "4", "c", "found4", ind="            ", **(kw4 or {})) + TAIL)


def V(o1, ob=None, o3=None, o4=None, **kw):
    ob = ob or o1
    o3 = o3 or ob
    o4 = o4 or o3
    return [(OLDFN, body(o1.split(), ob.split(), o3.split(), o4.split(), **kw))]


D0 = "n1 n2 lim p i t"
REPL = {"b0": V(D0), "b1": V("t i p lim n2 n1"), "b2": V("n1 n2 p lim i t"), "b3": V("i n1 n2 p lim t")}
# second round (on b2): FIND1's counter as an identity-inline result (i = SfdMpvResult(0): the copy
# coalesces into the inline's result, numbered above SfdMpvChkSpace's locals), FIND1's loop value
# wrapped (code's third neighbour), FIND1's variables at function level declared before pos.
I0 = "for (i = SfdMpvResult(0); i < lim; p++, i++)"


def V2(o1, ob, i0=False, s3=False, f1fun=None, posdecl=None):
    kw1 = {}
    if s3:
        kw1["t"] = "SfdMpvResult(fn_803D7224(p))"
    t = V(o1, ob, **({"kw1": kw1} if kw1 else {}))
    old, new = t[0]
    if i0:
        k = new.index("for (i = 0; i < lim; p++, i++)")
        new = new[:k] + I0 + new[k + len("for (i = 0; i < lim; p++, i++)"):]
    if f1fun is not None:
        # FIND1's block declarations moved to function level, before pos
        k = new.index("found1:")
        k0 = new.rindex("        {\n", 0, k)
        k1 = new.index("\n", k0 + 10)
        # strip the block's declaration lines
        blk = new[k0:]
        lines = blk.split("\n")
        hdr = lines[0]
        rest = lines[1:]
        while rest and any(rest[0].strip().startswith(ty.strip()) for ty in TY.values()) and rest[0].strip().endswith(";") and "=" not in rest[0]:
            rest = rest[1:]
        new = new[:k0] + "\n".join([hdr] + rest)
        new = new.replace("    u8 *pos;\n", decl(f1fun.split(), "    ") + "    u8 *pos;\n", 1)
    if posdecl:
        new = new.replace("    u8 *pos;\n", "", 1).replace(posdecl[0], posdecl[1], 1)
    return [(old, new)]


D2 = "n1 n2 p lim i t"
REPL = {"c_i0": V2(D2, D2, i0=True), "c_s3": V2(D2, D2, s3=True), "c_i0s3": V2(D2, D2, i0=True, s3=True),
        "c_f": V2(D2, D2, f1fun=D2), "c_fi0": V2(D2, D2, f1fun=D2, i0=True), "c_fi0s3": V2(D2, D2, f1fun=D2, i0=True, s3=True)}
# third round (on c_f): the three later searches' pos as block locals (numbered below FIND1's
# function-level variables), and a site for code's third neighbour outside FIND1's loop.
BP = [("        if (r != end) {\n            r = end;\n", "        if (r != end) {\n            u8 *pos;\n            r = end;\n"),
      ("        if (code & 0x40) {\n", "        if (code & 0x40) {\n            u8 *pos;\n"),
      ("        if (code & 0x48) {\n", "        if (code & 0x48) {\n            u8 *pos;\n")]
S1 = ("    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);\n", "    pos = SfdMpvPtr(fn_803D7038(si.c1.data, si.c1.len, 0xCE));\n")
S6 = ("        pos = fn_803D7038(si.c2.data, si.c2.len, 0xCE);\n", "        pos = SfdMpvPtr(fn_803D7038(si.c2.data, si.c2.len, 0xCE));\n")


def V3(*edits, base=None):
    old, new = (base or V2(D2, D2, f1fun=D2))[0]
    for o, n in edits:
        assert o in new, o
        new = new.replace(o, n, 1)
    return [(old, new)]


REPL = {"d_bp": V3(*BP), "d_bp_s1": V3(*BP, S1), "d_bp_s6": V3(*BP, S6), "d_bp_s16": V3(*BP, S1, S6),
        "d_s1": V3(S1), "d_s6": V3(S6)}
# fourth round: c_f under opt_lifetimes off (pos one web: its later webs disappear).
FN = "s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {\n"
NXT = "s32 fn_803F7368(SfdSjInfo *si, u32 code, u8 *q) {\n"
LT = [(NXT, "#pragma opt_lifetimes reset\n" + NXT)]


def LTV(v):
    old, new = v[0]
    return [(old, new.replace(FN, "#pragma opt_lifetimes off\n" + FN, 1))] + LT


REPL = {"e_lt": LTV(V2(D2, D2, f1fun=D2)), "e_lt_s3": LTV(V2(D2, D2, f1fun=D2, s3=True)),
        "e_lt_s1": LTV(V3(S1)), "e_lt_s6": LTV(V3(S6))}
# fifth round (on c_f): FIND1's counter stepped through an identity inline (its copy coalesces
# into the inline's result, numbered as a depth-1 inline local above SfdMpvChkSpace's).
L1 = "for (i = 0; i < lim; p++, i++)"


def F1E(o, n, base=None):
    old, new = (base or V2(D2, D2, f1fun=D2))[0]
    k = new.index(o)
    return [(old, new[:k] + n + new[k + len(o):])]


REPL = {"f_inc": F1E(L1, "for (i = 0; i < lim; p++, i = SfdMpvResult(i + 1))"),
        "f_inc2": F1E(L1, "for (i = 0; i < lim; i = SfdMpvResult(i + 1), p++)"),
        "f_inc3": F1E(L1, "for (i = 0; i < lim; p++, i = SfdMpvResult(i) + 1)"),
        "f_n2": F1E("n2 = (si.c2.len < 3) ? si.c2.len : 3;", "n2 = SfdMpvResult((si.c2.len < 3) ? si.c2.len : 3);"),
        }
# sixth round (on c_f): FIND1's int variables as elements of a local int array (split into scalars
# numbered by first assignment, R4's wave 59 lever), to move FIND1's i above SfdMpvChkSpace's locals.
import re as _re


def F1R(subs, decls, base=None, drop=()):
    """Rename variables inside FIND1's split (between 'code = 0;' and 'found1:'), add decls."""
    old, new = (base or V2(D2, D2, f1fun=D2))[0]
    a = new.index("    code = 0;\n")
    b = new.index("found1:")
    mid = new[a:b]
    for v, r in subs:
        mid = _re.sub(r"\b%s\b" % v, r, mid)
    new = new[:a] + mid + new[b:]
    for d in drop:
        new = new.replace("    %s;\n" % d, "", 1)
    new = new.replace("    u8 *pos;\n", decls + "    u8 *pos;\n", 1)
    return [(old, new)]


REPL = {"g_i1": F1R([("i", "k[0]")], "    int k[1];\n", drop=["s32 i"]),
        "g_i1s": F1R([("i", "k[0]")], "    int k[1];\n"),
        "g_il": F1R([("i", "k[1]"), ("lim", "k[0]")], "    int k[2];\n", drop=["s32 i", "s32 lim"]),
        "g_li": F1R([("i", "k[0]"), ("lim", "k[1]")], "    int k[2];\n", drop=["s32 i", "s32 lim"]),
        "g_st": F1R([("i", "k.i")], "    struct { int i; } k;\n", drop=["s32 i"]),
        "g_iint": F1R([("i", "ii")], "    int ii;\n", drop=["s32 i"]),
        }
# Results so far: b0 90, b1 96, b2 75, b3 96; c_i0 75, c_s3 59, c_i0s3 59, c_f 63, c_fi0 63, c_fi0s3 47;
# d_bp 51, d_bp_s1 53, d_bp_s6 53, d_bp_s16 55, d_s1 65, d_s6 65; e_lt 91, e_lt_s3 75, e_lt_s1 92,
# e_lt_s6 92; f_inc/f_inc2/f_inc3/f_n2 63; g_i1 207, g_i1s 207, g_il 63, g_li 63, g_st 207, g_iint 63.
# seventh round: the sim's zero-wrong point on c_f (code +1 neighbour = s3, later pos webs low = BP,
# FIND1 numbered lim < p < i = declared i p lim, FIND1's n2 above SfdMpvChkSpace's sj copy = an
# inline's local, numbered at depth 1 in source order descending).
MIN3 = """static inline s32 SfdMpvMin3(s32 len) {
    s32 n = len;
    if (n >= 3) {
        n = 3;
    }
    return n;
}

"""
MIN3T = """static inline s32 SfdMpvMin3(s32 len) {
    s32 n = (len < 3) ? len : 3;
    return n;
}

"""
N2 = ("n2 = (si.c2.len < 3) ? si.c2.len : 3;", "n2 = SfdMpvMin3(si.c2.len);")


def H(f1, i0=False, n2=None, bp=True, s3=True):
    old, new = V2(D2, D2, f1fun=f1, i0=i0, s3=s3)[0]
    if bp:
        for o, n in BP:
            new = new.replace(o, n, 1)
    if n2:
        k = new.index(N2[0])
        new = new[:k] + N2[1] + new[k + len(N2[0]):]
        new = n2 + new
    return [(old, new)]


REPL = {"h0": H("n1 n2 i p lim t"), "h0i": H("n1 n2 i p lim t", i0=True),
        "h1": H("n1 n2 i p lim t", n2=MIN3), "h1i": H("n1 n2 i p lim t", i0=True, n2=MIN3),
        "h2": H("n1 n2 i p lim t", n2=MIN3T), "h2i": H("n1 n2 i p lim t", i0=True, n2=MIN3T),
        "h3": H(D2, n2=MIN3), "h4": H("i p lim n1 n2 t", n2=MIN3), "h5": H("t n1 n2 i p lim", n2=MIN3)}
# h0 48, h0i 48, h1 64, h1i 64, h2 60, h2i 60, h3 52, h4 64, h5 64. h0's count differs: with a
# block-local pos the backward search's SfdMpvPtr result no longer coalesces (mr. r0,r3 + mr r22,r0).
# eighth round: block-local pos only in the case 8/4 blocks; the backward search's pos as a
# function-level variable declared last (a declared local's first web, numbered below FIND1's).
F1O = "n1 n2 i p lim t"


def H2(bp=(1, 2), fb=None, wrap=True, n2=None, f1=F1O):
    old, new = V2(D2, D2, f1fun=f1, s3=True)[0]
    for k in bp:
        new = new.replace(BP[k][0], BP[k][1], 1)
    if not wrap:
        new = new.replace("SfdMpvPtr(fn_803D7124", "(fn_803D7124")
    if fb:
        a = new.index("        if (r != end) {\n")
        b = new.index("found2:")
        b = new.index("fn_803EF498(hn, sj, pos, r);", b) + 30
        new = new[:a] + _re.sub(r"\bpos\b", fb, new[a:b]) + new[b:]
        new = new.replace("    u8 *end;\n", "    u8 *end;\n    u8 *%s;\n" % fb, 1)
    if n2:
        k = new.index(N2[0])
        new = n2 + new[:k] + N2[1] + new[k + len(N2[0]):]
    return [(old, new)]


REPL = {"i_34": H2(), "i_34nw": H2(wrap=False), "i_all_nw": H2(bp=(0, 1, 2), wrap=False),
        "i_fb": H2(fb="s"), "i_fb_end": H2(fb="s"), "i_fbnw": H2(fb="s", wrap=False)}
# i_34 31 (474: the best yet), i_34nw 50, i_all_nw 44, i_fb 48 (476), i_fb_end 48 (476), i_fbnw 44.
# ninth round (sim on i_all_nw: s3's neighbour must not touch FIND1's n1, code needs three
# neighbours outside FIND1's loop, and FIND1's n2 or i numbered above SfdMpvChkSpace's sj copy):
# wraps on FIND1's forward calls and code's assignments instead of the loop value.
C1 = ("        code = fn_803D7224(pos);\n    } else if", "        code = SfdMpvResult(fn_803D7224(pos));\n    } else if")
C2 = ("            code = fn_803D7224(pos);\n        } else {\n            pos = NULL;\n        }\n    }\nfound1",
      "            code = SfdMpvResult(fn_803D7224(pos));\n        } else {\n            pos = NULL;\n        }\n    }\nfound1")
_d = {"s1": S1, "s6": S6, "c1": C1, "c2": C2}


def H3(keys, s3=False, bp=(0, 1, 2), wrap=False, n2=None, f1=F1O):
    old, new = V2(D2, D2, f1fun=f1, s3=s3)[0]
    for k in bp:
        new = new.replace(BP[k][0], BP[k][1], 1)
    if not wrap:
        new = new.replace("SfdMpvPtr(fn_803D7124", "(fn_803D7124")
    for k in keys.split():
        o, n = _d[k]
        assert o in new, k
        new = new.replace(o, n, 1)
    if n2:
        k = new.index(N2[0])
        new = n2 + new[:k] + N2[1] + new[k + len(N2[0]):]
    return [(old, new)]


REPL = {"j_s16c1": H3("s1 s6 c1"), "j_s16c2": H3("s1 s6 c2"), "j_s1c12": H3("s1 c1 c2"),
        "j_s6c12": H3("s6 c1 c2"), "j_all": H3("s1 s6 c1 c2"),
        "j_s16c1_m": H3("s1 s6 c1", n2=MIN3), "j_s16c1_mt": H3("s1 s6 c1", n2=MIN3T)}
# j_s16c1 48 (476), j_s16c2 48 (476), j_s1c12 67 (475), j_s6c12 67 (475), j_all 68 (476),
# j_s16c1_m 27 (475: FIND1 right; the S1/S6 wraps on pos's first web do not coalesce, and the
# if-form min gives cmpwi/blt), j_s16c1_mt 60 (476).
# tenth round: no S1/S6; code's neighbours from C1 + wraps where pcode/more are dead (sim: one
# where they live + two where not); the min helper reading the chunk (the ternary's reload).
MINP = """static inline s32 SfdMpvMin3(SfdChunk *c) {
    s32 n = (c->len < 3) ? c->len : 3;
    return n;
}

"""
MINPI = """static inline s32 SfdMpvMin3(SfdChunk *c) {
    s32 n;
    if (c->len < 3) {
        n = c->len;
    } else {
        n = 3;
    }
    return n;
}

"""
MINA = """static inline s32 SfdMpvMin3(s32 len) {
    s32 n;
    if (len < 3) {
        n = len;
    } else {
        n = 3;
    }
    return n;
}

"""
C3 = ("    if (fn_803F7368(&si, code, q) != 0) {\n", "    if (SfdMpvResult(fn_803F7368(&si, code, q)) != 0) {\n")
CB1 = ("                    c = fn_803D7224(pos);\n                    goto found2;",
       "                    c = SfdMpvResult(fn_803D7224(pos));\n                    goto found2;")
CB2 = ("                c = fn_803D7224(pos);\n            } else {\n                pos = NULL;\n            }\nfound2",
       "                c = SfdMpvResult(fn_803D7224(pos));\n            } else {\n                pos = NULL;\n            }\nfound2")
_d.update({"c3": C3, "cb1": CB1, "cb2": CB2})


def H4(keys, n2=MINP, arg="&si.c2"):
    old, new = H3(keys)[0]
    k = new.index(N2[0])
    new = n2 + new[:k] + "n2 = SfdMpvMin3(%s);" % arg + new[k + len(N2[0]):]
    return [(old, new)]


REPL = {"k_p": H4("c1 c3 cb1"), "k_pi": H4("c1 c3 cb1", MINPI), "k_a": H4("c1 c3 cb1", MINA, "si.c2.len"),
        "k_m": H4("c1 c3 cb1", MIN3, "si.c2.len"), "k_p2": H4("c1 cb1 cb2"), "k_p3": H4("c1 c3 cb2"),
        "k_p4": H4("c1 c2 c3"), "k_m2": H4("c1 cb1 cb2", MIN3, "si.c2.len")}
# k_p 44, k_pi 19 (474: only code/len/sj; code needs three more neighbours where pcode/more are
# dead), k_a 56, k_m 23 (473), k_p2 44, k_p3 44, k_p4 66, k_m2 23 (473).
# eleventh round (on k_pi): more of code's neighbours between *pcode = code and the switch.
TB = ("                        if ((t = fn_803D7224(p)) & 0xCC) {\n", "                        if ((t = SfdMpvResult(fn_803D7224(p))) & 0xCC) {\n")
SW = ("    switch (fn_803D7224(q)) {\n", "    switch (SfdMpvResult(fn_803D7224(q))) {\n")
_d.update({"tb": TB, "sw": SW})
REPL = {"l_1": H4("c1 c3 cb1 cb2 tb sw", MINPI), "l_2": H4("c1 c3 cb1 cb2 tb", MINPI),
        "l_3": H4("c1 c3 cb1 cb2 sw", MINPI), "l_4": H4("c1 c3 cb1 tb sw", MINPI),
        "l_5": H4("c1 c3 cb2 tb sw", MINPI), "l_6": H4("c1 cb1 cb2 tb sw", MINPI),
        "l_7": H4("c3 cb1 cb2 tb sw", MINPI), "l_8": H4("c1 c2 c3 cb1 cb2 tb sw", MINPI)}
# l_1..l_7 19, l_8 58: an identity wrap on a call result assigned to a variable adds no node.
# twelfth round (on k_pi without the no-op wraps): code's neighbours from identity wraps used as
# arguments or compared (a copy that stays a coalesced node, live where code is).
_d.update({
    "w1a": ("0xCC));\n                if (pos != NULL) {", "0xCC));\n                if (SfdMpvPtr(pos) != NULL) {"),
    "w1b": ("0xCC));\n            if (pos != NULL) {", "0xCC));\n            if (SfdMpvPtr(pos) != NULL) {"),
    "w3": ("            fn_803EF498(hn, sj, pos, r);", "            fn_803EF498(hn, sj, SfdMpvPtr(pos), r);"),
    "a1": ("fn_803F7368(&si, code, q)", "fn_803F7368(&si, SfdMpvResult(code), q)"),
    "a2": ("    fn_803EF4F4(hn, sj, &q, &r);", "    fn_803EF4F4(hn, SfdMpvResult(sj), &q, &r);"),
    "ca1": ("                    c = fn_803D7224(pos);\n                    goto found2;", "                    c = fn_803D7224(SfdMpvPtr(pos));\n                    goto found2;"),
    "ca2": ("                c = fn_803D7224(pos);\n            } else {\n                pos = NULL;\n            }\nfound2",
            "                c = fn_803D7224(SfdMpvPtr(pos));\n            } else {\n                pos = NULL;\n            }\nfound2"),
})
REPL = {"m_k": H4("", MINPI), "m_w1": H4("w1a w1b", MINPI), "m_w3": H4("w3", MINPI), "m_a1": H4("a1", MINPI),
        "m_a2": H4("a2", MINPI), "m_ca": H4("ca1 ca2", MINPI), "m_w1w3": H4("w1a w1b w3", MINPI),
        "m_caw3": H4("ca1 ca2 w3", MINPI), "m_a12": H4("a1 a2", MINPI)}
# m_k (k_pi without the no-op wraps) 19; m_w1, m_w3, m_a1, m_a2, m_ca, m_w1w3, m_caw3, m_a12 all 19
# (no node added).
# thirteenth round: other copies that may stay as coalesced nodes where code is live.
_d.update({
    "tb2": ("if ((t = fn_803D7224(p)) & 0xCC)", "if (SfdMpvResult(t = fn_803D7224(p)) & 0xCC)"),
    "fbt": ("                            c = t;\n", "                            c = SfdMpvResult(t);\n"),
    "end1": ("            end = si.c1.data + si.c1.len;\n", "            end = SfdMpvPtr(si.c1.data + si.c1.len);\n"),
    "end2": ("            end = si.c2.data + si.c2.len;\n", "            end = SfdMpvPtr(si.c2.data + si.c2.len);\n"),
    "rend": ("            r = end;\n", "            r = SfdMpvPtr(end);\n"),
    "qpos": ("            q = pos;\n", "            q = SfdMpvPtr(pos);\n"),
    "s3": ("                if ((t = fn_803D7224(p)) & 0xCE)", "                if ((t = SfdMpvResult(fn_803D7224(p))) & 0xCE)"),
})
REPL = {"n_tb2": H4("tb2", MINPI), "n_fbt": H4("fbt", MINPI), "n_end": H4("end1 end2", MINPI),
        "n_rend": H4("rend", MINPI), "n_qpos": H4("qpos", MINPI), "n_s3": H4("s3", MINPI)}
# n_tb2, n_fbt, n_end, n_rend, n_qpos 19 (no node); n_s3 54 (code +1 but n1 too).
# fourteenth round: later webs of declared variables where code is live and pcode/more dead (a
# call result kept in err, the switch value kept in c).
_d.update({
    "err": ("    if (fn_803F7368(&si, code, q) != 0) {\n", "    if ((err = fn_803F7368(&si, code, q)) != 0) {\n"),
    "errw": ("    if (fn_803F7368(&si, code, q) != 0) {\n", "    if ((err = SfdMpvResult(fn_803F7368(&si, code, q))) != 0) {\n"),
    "swc": ("    switch (fn_803D7224(q)) {\n", "    c = fn_803D7224(q);\n    switch (c) {\n"),
    "swe": ("    switch (fn_803D7224(q)) {\n", "    err = fn_803D7224(q);\n    switch (err) {\n"),
})
REPL = {"o_err": H4("err", MINPI), "o_errw": H4("errw", MINPI), "o_swc": H4("swc", MINPI),
        "o_swe": H4("swe", MINPI), "o_err_swc": H4("err swc", MINPI), "o_errw_swc": H4("errw swc", MINPI)}
# o_err, o_errw, o_swc, o_swe, o_err_swc, o_errw_swc 19 (code's degree 70 in all: a result kept in
# a variable dead after its test is copy-propagated).
# fifteenth round (on m_k): FIND1's loop indexing tmp1 (p as the optimizer's induction temp,
# numbered with the back end's), with and without lim.
def H5(edits, base=None):
    old, new = (base or H4("", MINPI))[0]
    for o, n in edits:
        assert o in new, o
        new = new.replace(o, n, 1)
    return [(old, new)]


_LP = "            p = tmp1;\n            for (i = 0; i < lim; p++, i++) {\n                if ((t = fn_803D7224(p)) & 0xCE) {"
IX = [(_LP, "            for (i = 0; i < lim; i++) {\n                if ((t = fn_803D7224(&tmp1[i])) & 0xCE) {"),
      ("    u8 *p;\n    s32 lim;\n", "    s32 lim;\n")]
IXN = [("            lim = n1 + n2 - 3;\n" + _LP,
        "            for (i = 0; i < n1 + n2 - 3; i++) {\n                if ((t = fn_803D7224(&tmp1[i])) & 0xCE) {"),
       ("    u8 *p;\n    s32 lim;\n", "")]
IXP = [(_LP, "            for (i = 0; i < lim; i++) {\n                if ((t = fn_803D7224(tmp1 + i)) & 0xCE) {"),
       ("    u8 *p;\n    s32 lim;\n", "    s32 lim;\n")]
REPL = {"p_ix": H5(IX), "p_ixn": H5(IXN), "p_ixp": H5(IXP)}
# p_ix 26, p_ixn 28, p_ixp 26 (the index loop keeps 474 instructions; carried on in
# probes/CRI_sfd_mpv_W60C2f.py with the shared macro).
