SCORE = ["fn_803F2BB8"]
OLD = open("src/CRI/sfd_mps.c", encoding="utf-8").read().replace("\r\n", "\n")
REPL = {"base": []}
SK_CALL = "        SfdMpsSkipHdr(hn, len, &hlen, used, skip);\n"
SK_BODY = """        if (SfdMpsInEnd(hn) == 0 && len > hn->x028) {
            if (hlen > 0) {
                *used = hlen;
                *skip = hlen;
            } else {
                *used = 1;
                *skip = 1;
            }
        }
"""
SK_BODY2 = """        SfdMpsChkEnd(hn, &end2);
        if (end2 == 0 && len > hn->x028) {
            if (hlen > 0) {
                *used = hlen;
                *skip = hlen;
            } else {
                *used = 1;
                *skip = 1;
            }
        }
"""
AT_CALL = "            if (len > 0 && len < 4 && SfdMpsAtEnd(hn, p + len) != 0) {\n                cnt += len;\n            }\n"
AT_BODY = """            if (len > 0 && len < 4) {
                SfdMpsHn *e = (SfdMpsHn *)((u8 *)hn + hn->sjin * sizeof(SfdMpsEnt));
                if ((e->ent[0].x10 != 0 || (e->ent[0].x20 == 0 && e->ent[0].x24 == 0)) && p + len == e->ent[0].buf + e->ent[0].size) {
                    cnt += len;
                }
            }
"""
REPL["sk"] = [(SK_CALL, SK_BODY)]
REPL["at"] = [(AT_CALL, AT_BODY)]
REPL["skat"] = [(SK_CALL, SK_BODY), (AT_CALL, AT_BODY)]
_s = OLD.index("    } else if (code == 0) {\n") + len("    } else if (code == 0) {\n")
_e = OLD.index("    } else if ((flags & 0x40000) == 0) {\n")
BLK = OLD[_s:_e]
FIND = """static inline void SfdMpsFindTop(SfdMpsHn *hn, u8 *buf, s32 len, s32 *skip) {
    s32 cnt;
    u8 *p;
    *skip = 0;
    p = buf;
    if (len >= hn->x028 + 3 && SfdMpsAllZero(buf, hn->x028) != 0) {
        *skip = hn->x028;
        return;
    }
    for (cnt = 0; len >= 4; cnt++, p++, len--) {
        if (fn_803D4874(p) & 0xD0000) {
            *skip = cnt;
            return;
        }
    }
    if (len > 0 && len < 4 && SfdMpsAtEnd(hn, p + len) != 0) {
        cnt += len;
    }
    *skip = cnt;
}

"""
ADD = """static inline void SfdMpsAddSkip(SfdMpsHn *hn, SfdMpsWork *w, s32 *used, s32 *skip) {
    s32 n;
    *used = *skip;
    n = *skip;
    if (n > 0 && w->x158 >= 0) {
        if (w->x158 >= hn->x028) {
            w->x158 += n;
        } else if (w->x158 + n > hn->x028) {
            *skip = n - (hn->x028 - w->x158);
            w->x158 = hn->x028 + *skip;
        } else {
            w->x158 += n;
            *skip = 0;
        }
    }
}

"""
_fi = OLD.index("s32 fn_803F2BB8(SfdMpsHn *hn, u8 *buf")
FNHEAD = "s32 fn_803F2BB8(SfdMpsHn *hn, u8 *buf"
FOUND_I = BLK.index("    found:\n")
REPL["f1"] = [(BLK, "        SfdMpsFindTop(hn, buf, len, skip);\n" + BLK[FOUND_I + len("    found:\n"):]), (FNHEAD, FIND + FNHEAD)]
REPL["f2"] = [(BLK, BLK[:FOUND_I] + "    found:\n        SfdMpsAddSkip(hn, w, used, skip);\n"), (FNHEAD, ADD + FNHEAD)]
REPL["f3"] = [(BLK, "        SfdMpsFindTop(hn, buf, len, skip);\n        SfdMpsAddSkip(hn, w, used, skip);\n"), (FNHEAD, FIND + ADD + FNHEAD)]
KH = "static inline void SfdMpsKeepHdr("
REPL["f1"] = [(BLK, "        SfdMpsFindTop(hn, buf, len, skip);\n" + BLK[FOUND_I + len("    found:\n"):]), (KH, FIND + KH)]
REPL["f3"] = [(BLK, "        SfdMpsFindTop(hn, buf, len, skip);\n        SfdMpsAddSkip(hn, w, used, skip);\n"), (KH, FIND + ADD + KH)]
C2 = "    fn_803D47C4(mps, fn_803FC0D8(hn, 0x57), fn_803FC0D8(hn, 0x58));\n    fn_803D4770(mps, fn_803FC0D8(hn, 0x5B), fn_803FC0D8(hn, 0x5C));\n"
assert C2 in OLD
F2R = REPL["f2"]
SETC = """static inline void SfdMpsSetCond(SfdMpsHn *hn, void *mps) {
    fn_803D47C4(mps, fn_803FC0D8(hn, 0x57), fn_803FC0D8(hn, 0x58));
    fn_803D4770(mps, fn_803FC0D8(hn, 0x5B), fn_803FC0D8(hn, 0x5C));
}

"""
SETC2 = """static inline void SfdMpsSetA(SfdMpsHn *hn, void *mps) {
    fn_803D47C4(mps, fn_803FC0D8(hn, 0x57), fn_803FC0D8(hn, 0x58));
}

static inline void SfdMpsSetB(SfdMpsHn *hn, void *mps) {
    fn_803D4770(mps, fn_803FC0D8(hn, 0x5B), fn_803FC0D8(hn, 0x5C));
}

"""
REPL["m1"] = F2R + [(C2, "    SfdMpsSetCond(hn, mps);\n"), (KH, SETC + KH)]
REPL["m2"] = F2R + [(C2, "    SfdMpsSetA(hn, mps);\n    SfdMpsSetB(hn, mps);\n"), (KH, SETC2 + KH)]
REPL["m3"] = F2R + [(C2, "    {\n        s32 b = fn_803FC0D8(hn, 0x58);\n        s32 a = fn_803FC0D8(hn, 0x57);\n        fn_803D47C4(mps, a, b);\n        b = fn_803FC0D8(hn, 0x5C);\n        a = fn_803FC0D8(hn, 0x5B);\n        fn_803D4770(mps, a, b);\n    }\n")]
REPL["m4"] = F2R + [(C2, "    SfdMpsSetCond(hn, w->mps);\n"), (KH, SETC + KH)]
