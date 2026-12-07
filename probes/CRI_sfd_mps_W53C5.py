SCORE = ["fn_803F322C"]
OLD = open("src/CRI/sfd_mps.c", encoding="utf-8").read().replace("\r\n", "\n")
FN = "s32 fn_803F322C(SfdMpsHn *hn) {\n"
DECL_OLD = "    s32 used;\n    s32 skip;\n"
DECL_SW = "    s32 skip;\n    s32 used;\n"
LOOP_OLD = """        e = fn_803EF8B8(hn, hn->sjin, &si);
        if (e == 0) {
            len = si.c1.len;
            e = 0;
            rest = len + si.c2.len;
            buf = si.c1.data;
        }
        err = e;
"""
INL = """static inline s32 SfdMpsGetIn(SfdMpsHn *hn, u8 **buf, s32 *len, s32 *rest) {
    SfdSjInfo si;
    s32 e;
    e = fn_803EF8B8(hn, hn->sjin, &si);
    if (e != 0) {
        return e;
    }
    *len = si.c1.len;
    *rest = si.c1.len + si.c2.len;
    *buf = si.c1.data;
    return 0;
}

"""
LOOP_INL = "        err = SfdMpsGetIn(hn, &buf, &len, &rest);\n"
Z_OLD = "    err = 0;\n    tskip = 0;\n    tused = 0;\n"
REPL = {"base": []}
REPL["sw"] = [(DECL_OLD, DECL_SW)]
REPL["inl"] = [(LOOP_OLD, LOOP_INL), (FN, INL + FN), ("    SfdSjInfo si;\n    u8 *buf;", "    u8 *buf;")]
REPL["inl_sw"] = REPL["inl"] + REPL["sw"]
REPL["z1"] = REPL["inl_sw"] + [(Z_OLD, "    err = tskip = tused = 0;\n")]
REPL["z2"] = REPL["inl_sw"] + [(Z_OLD, "    tused = tskip = err = 0;\n")]
REPL["z3"] = REPL["inl_sw"] + [(Z_OLD, "    err = 0;\n    tskip = err;\n    tused = err;\n")]
_s = OLD.index(FN)
_e = OLD.index("\n}\n", _s) + 3
FOLD = OLD[_s:_e]
INL2 = """static inline s32 SfdMpsGetIn(SfdMpsHn *hn, u8 **buf, s32 *len, s32 *rest) {
    SfdSjInfo si;
    s32 e;
    e = fn_803EF8B8(hn, hn->sjin, &si);
    if (e != 0) {
        return e;
    }
    *len = si.c1.len;
    *rest = *len + si.c2.len;
    *buf = si.c1.data;
    return 0;
}

"""
LOOPI = """static inline s32 SfdMpsReadAll(SfdMpsHn *hn, s32 *ptused, s32 *ptskip) {
    s32 err;
    s32 tskip;
    s32 tused;
    s32 lim;
    u8 *buf;
    s32 len;
    s32 rest;
    s32 skip;
    s32 used;
    s32 e;
    err = 0;
    tskip = 0;
    tused = 0;
    lim = 0x7FFFFFFF;
    while (tused < lim) {
        err = SfdMpsGetIn(hn, &buf, &len, &rest);
        if (err != 0) {
            break;
        }
        err = fn_803F2BB8(hn, buf, len, &used, &skip, rest);
        if (err != 0) {
            break;
        }
        if (used == 0) {
            break;
        }
        e = fn_803EF558(hn, hn->sjin, used);
        err = 0;
        if (e != 0) {
            err = e;
        }
        if (err != 0) {
            break;
        }
        tskip += skip;
        tused += used;
    }
    *ptused = tused;
    *ptskip = tskip;
    return err;
}

"""
FNEW = """s32 fn_803F322C(SfdMpsHn *hn) {
    s32 err;
    s32 tskip;
    s32 tused;
    s32 b;
    s32 a;
    void *mps;
    s32 fa;
    s32 fv;
    s32 fp;
    fa = fn_803EF280(hn, hn->sja);
    fv = fn_803EF280(hn, hn->sjv);
    fp = fn_803EF280(hn, hn->sjp);
    if ((fa & fv & fp) == 1) {
        return 0;
    }
    mps = hn->work->mps;
    fn_803D4818(mps, fn_803FC0D8(hn, 0x55), fn_803FC0D8(hn, 0x56));
    err = SfdMpsReadAll(hn, &tused, &tskip);
    if (hn->ent[0].sj != NULL) {
        fn_803EF068(hn->ent[0].sj, &a, &b);
        hn->x988 = fn_803EF03C(hn->x988, a);
        hn->x990 += tused;
        hn->x998 += tskip;
    }
    if (hn->x048 == 2) {
        fn_803F1CB0(hn);
    }
    return err;
}
"""
REPL["r1"] = [(FOLD, INL2 + LOOPI + FNEW)]
REPL["r2"] = [(FOLD, INL2 + FNEW.replace("    err = SfdMpsReadAll(hn, &tused, &tskip);\n", LOOPI.split("{\n",1)[1].split("    *ptused")[0].replace("    u8 *buf", "    {\n    u8 *buf") + "    }\n").replace("    s32 err;\n    s32 tskip;\n    s32 tused;\n    s32 b;", "    s32 err;\n    s32 tskip;\n    s32 tused;\n    s32 lim;\n    s32 b;"))]
LOOPI3 = LOOPI.replace("    s32 skip;\n    s32 used;\n", "    s32 used;\n    s32 skip;\n")
TAIL_OLD = """    if (hn->ent[0].sj != NULL) {
        fn_803EF068(hn->ent[0].sj, &a, &b);
        hn->x988 = fn_803EF03C(hn->x988, a);
        hn->x990 += tused;
        hn->x998 += tskip;
    }
"""
TAILI = """static inline void SfdMpsAddNum(SfdMpsHn *hn, s32 tused, s32 tskip) {
    s32 a;
    s32 b;
    if (hn->ent[0].sj != NULL) {
        fn_803EF068(hn->ent[0].sj, &a, &b);
        hn->x988 = fn_803EF03C(hn->x988, a);
        hn->x990 += tused;
        hn->x998 += tskip;
    }
}

"""
FNEW3 = FNEW.replace(TAIL_OLD, "    SfdMpsAddNum(hn, tused, tskip);\n").replace("    s32 b;\n    s32 a;\n", "")
REPL["r3"] = [(FOLD, INL2 + LOOPI3 + FNEW)]
REPL["r4"] = [(FOLD, INL2 + LOOPI3 + TAILI + FNEW3)]
REPL["r5"] = [(FOLD, INL2 + LOOPI3 + TAILI.replace("    s32 a;\n    s32 b;\n", "    s32 b;\n    s32 a;\n") + FNEW3)]
D3 = "    s32 err;\n    s32 tskip;\n    s32 tused;\n    s32 lim;\n    u8 *buf;\n    s32 len;\n    s32 rest;\n"
assert D3 in LOOPI3
def rd(order):
    return LOOPI3.replace(D3, "".join("    %s;\n" % x for x in order))
O1 = ["s32 len", "s32 err", "u8 *buf", "s32 tused", "s32 rest", "s32 tskip", "s32 lim"]
REPL["d1"] = [(FOLD, INL2 + rd(O1) + TAILI + FNEW3)]
REPL["d2"] = [(FOLD, INL2 + rd(["s32 lim"] + O1[:-1]) + TAILI + FNEW3)]
L4 = rd(O1).replace("static inline s32 SfdMpsReadAll(SfdMpsHn *hn,", "static inline s32 SfdMpsReadAll(void *obj,").replace("    s32 lim;\n", "    s32 lim;\n    SfdMpsHn *hn = obj;\n", 1)
REPL["d3"] = [(FOLD, INL2 + L4 + TAILI + FNEW3)]
L5 = rd(O1).replace("static inline s32 SfdMpsReadAll(SfdMpsHn *hn,", "static inline s32 SfdMpsReadAll(void *obj,").replace("    s32 lim;\n", "    s32 lim;\n    SfdMpsHn *hn;\n", 1).replace("    err = 0;\n", "    hn = obj;\n    err = 0;\n")
REPL["d4"] = [(FOLD, INL2 + L5 + TAILI + FNEW3)]
L6 = LOOPI3.replace("static inline s32 SfdMpsReadAll(SfdMpsHn *hn,", "static inline s32 SfdMpsReadAll(void *obj,").replace("    s32 e;\n", "    s32 e;\n    SfdMpsHn *hn = obj;\n", 1)
REPL["d5"] = [(FOLD, INL2 + L6 + TAILI + FNEW3)]
L7 = LOOPI3.replace("static inline s32 SfdMpsReadAll(SfdMpsHn *hn,", "static inline s32 SfdMpsReadAll(void *obj,").replace("    s32 err;\n", "    SfdMpsHn *hn = obj;\n    s32 err;\n", 1)
REPL["d6"] = [(FOLD, INL2 + L7 + TAILI + FNEW3)]
