SCORE = ["fn_803F2BB8"]
OLD = open("src/CRI/sfd_mps.c", encoding="utf-8").read().replace("\r\n", "\n")
_s = OLD.index("static inline s32 SfdMpsIsEnd(")
_e = OLD.index("static inline s32 SfdMpsAllZero(")
INLS = OLD[_s:_e]
_s2 = OLD.index("s32 fn_803F2BB8(SfdMpsHn *hn, u8 *buf, s32 len, s32 *used, s32 *skip, s32 rest) {")
_e2 = OLD.index("\n}\n", _s2) + 3
FOLD = OLD[_s2:_e2]
CANREAD = """static inline s32 SfdMpsIsEnd(SfdMpsHn *hn, s32 code) {
    if (code != 0x80000) {
        return 0;
    }
    if (fn_803F0864(hn) != 0 || fn_803F080C(hn) != 0) {
        return 0;
    }
    return 1;
}

static inline s32 SfdMpsCanRead(SfdMpsHn *hn, s32 code, s32 len, s32 rest) {
    s32 end;
    if (SfdMpsIsEnd(hn, code) != 0) {
        SfdMpsSetAll(hn);
        return 0;
    }
    if (rest < 4) {
        SfdMpsChkEnd(hn, &end);
        if (end != 0) {
            return 0;
        }
    }
    if (len < 0x40) {
        if (code == 0x10000 || code == 0x40000) {
            SfdMpsChkEnd(hn, NULL);
            return 0;
        }
        return 1;
    }
    return 1;
}

"""
TAILI = """static inline void SfdMpsSkipHdr(SfdMpsHn *hn, s32 len, s32 hlen, s32 *used, s32 *skip) {
    s32 end;
    SfdMpsChkEnd(hn, &end);
    if (end == 0 && len > hn->x028) {
        if (hlen > 0) {
            *used = hlen;
            *skip = hlen;
        } else {
            *used = 1;
            *skip = 1;
        }
    }
}

"""
F = FOLD
F = F.replace("    u32 code = 0;\n", "    s32 code = 0;\n")
F = F.replace("    s32 end;\n    s32 pused;\n    s32 res;\n", "    s32 pused;\n    s32 res;\n")
F = F.replace("    s32 hlen;\n    u32 flags;\n", "    u32 flags;\n    s32 hlen;\n")
F = F.replace("""        SfdMpsChkEnd(hn, &end);
        if (end == 0 && len > hn->x028) {
            if (hlen > 0) {
                *used = hlen;
                *skip = hlen;
            } else {
                *used = 1;
                *skip = 1;
            }
        }
        return err;""", """        SfdMpsSkipHdr(hn, len, hlen, used, skip);
        return err;""")
assert F != FOLD
REPL = {"base": []}
REPL["a"] = [(INLS, CANREAD + TAILI), (FOLD, F)]
REPL["b"] = [(INLS, CANREAD + TAILI), (FOLD, F.replace("    s32 pused;\n    s32 res;\n", "    s32 res;\n    s32 pused;\n"))]
_s3 = OLD.index("static inline s32 SfdMpsAtEnd(")
_e3 = OLD.index("\n}\n", _s3) + 3
ATEND_OLD = OLD[_s3:_e3]
ATEND = """static inline s32 SfdMpsAtEnd(SfdMpsHn *hn, u8 *p) {
    s32 i = hn->sjin;
    if (hn->ent[i].x10 == 0 && (hn->ent[i].x20 != 0 || hn->ent[i].x24 != 0)) {
        return 0;
    }
    if (p == hn->ent[i].buf + hn->ent[i].size) {
        return 1;
    }
    return 0;
}
"""
KEEP = """static inline void SfdMpsKeepHdr(SfdMpsHdr *hdr, SfdMpsSysInfo *sys, u8 *buf, s32 len) {
    u8 *dst;
    s32 n = (len < 0xB0) ? len : 0xB0;
    if (sys->x0c > 0) {
        hdr->syslen = n;
        dst = hdr->sys;
    } else if (sys->x08 > 0) {
        hdr->psmlen = n;
        dst = hdr->psm;
    } else {
        return;
    }
    fn_803D35D4(dst, buf, n);
}

"""
FN = """s32 fn_803F2BB8(SfdMpsHn *hn, u8 *buf, s32 len, s32 *used, s32 *skip, s32 rest) {
    s32 code = 0;
    s32 err = 0;
    SfdMpsWork *w;
    s32 sjin;
    void *mps;
    u32 flags;
    s32 hlen;
    SfdMpsSysInfo sys;
    SfdMpsInfo *info;
    SfdMpsHdr *hdr;
    s32 n;
    s32 cnt;
    u8 *p;
    s32 pused;
    s32 res;
    *used = 0;
    *skip = 0;
    w = hn->work;
    sjin = hn->sjin;
    mps = w->mps;
    if (len >= 4) {
        code = fn_803D4874(buf);
        if (code == 0x80000) {
            if (hn->x1f94 < 0) {
                hn->x1f94 = fn_803EF478(hn, sjin) + 4;
            }
            w->x3c = 1;
        } else if (code != 0) {
            w->x3c = 0;
        }
    }
    if (SfdMpsCanRead(hn, code, len, rest) == 0) {
        return 0;
    }
    if (len >= 4) {
        code = fn_803D4874(buf);
    } else {
        code = 0;
    }
    fn_803D47C4(mps, fn_803FC0D8(hn, 0x57), fn_803FC0D8(hn, 0x58));
    fn_803D4770(mps, fn_803FC0D8(hn, 0x5B), fn_803FC0D8(hn, 0x5C));
    if (fn_803D46EC(mps, buf, len, &hlen, (s32 *)&flags) != 0) {
        err = fn_803F1478(hn, 0xFF000D03);
    }
    if (flags & 0x20000) {
        info = SfdMpsFrmInfo(hn);
        if (info != NULL && info->valid == 0) {
            hdr = &info->hdr;
            fn_803D4970(mps, &sys);
            SfdMpsKeepHdr(hdr, &sys, buf, len);
        }
    }
    if (flags == 0x80000 && fn_803F0864(hn) != 0) {
        hn->work->x20++;
        *used = 4;
        w->x158 = 4;
    } else if (flags == 0x80000 && fn_803F080C(hn) != 0) {
        *used = 4;
        w->x158 = 4;
    } else if (code == 0) {
        *skip = 0;
        p = buf;
        if (len >= hn->x028 + 3 && SfdMpsAllZero(buf, hn->x028) != 0) {
            *skip = hn->x028;
        } else {
            for (cnt = 0; len >= 4; cnt++, p++, len--) {
                if (fn_803D4874(p) & 0xD0000) {
                    *skip = cnt;
                    goto found;
                }
            }
            if (len > 0 && len < 4 && SfdMpsAtEnd(hn, p + len) != 0) {
                cnt += len;
            }
            *skip = cnt;
        }
    found:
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
    } else if ((flags & 0x40000) == 0) {
        SfdMpsSkipHdr(hn, len, hlen, used, skip);
    } else {
        buf += hlen;
        len -= hlen;
        err = fn_803F2900(hn, buf, len, &pused, &res);
        if (res == 1) {
            *used = hlen + pused;
        }
        w->x158 = -1;
    }
    return err;
}
"""
REPL["c"] = [(INLS, CANREAD + TAILI), (ATEND_OLD, ATEND + "\n" + KEEP), (FOLD, FN)]
ATEND2 = """static inline s32 SfdMpsAtEnd(SfdMpsHn *hn, u8 *p) {
    SfdMpsHn *e = (SfdMpsHn *)((u8 *)hn + hn->sjin * sizeof(SfdMpsEnt));
    if (e->ent[0].x10 == 0 && (e->ent[0].x20 != 0 || e->ent[0].x24 != 0)) {
        return 0;
    }
    if (p == e->ent[0].buf + e->ent[0].size) {
        return 1;
    }
    return 0;
}
"""
KEEP2 = """static inline void SfdMpsKeepHdr(SfdMpsHdr *hdr, SfdMpsSysInfo *sys, u8 *buf, s32 len) {
    u8 *dst;
    s32 n = (len < 0xB0) ? len : 0xB0;
    dst = hdr->sys;
    if (sys->x0c > 0) {
        hdr->syslen = n;
    } else if (sys->x08 > 0) {
        hdr->psmlen = n;
        dst += 0xB0;
    } else {
        return;
    }
    fn_803D35D4(dst, buf, n);
}

"""
TAILI2 = TAILI.replace("s32 hlen, s32 *used", "s32 *hlen, s32 *used").replace("if (hlen > 0)", "if (*hlen > 0)").replace("*used = hlen;\n            *skip = hlen;", "*used = *hlen;\n            *skip = *hlen;")
FN2 = FN.replace("SfdMpsSkipHdr(hn, len, hlen, used, skip);", "SfdMpsSkipHdr(hn, len, &hlen, used, skip);")
REPL["d"] = [(INLS, CANREAD + TAILI), (ATEND_OLD, ATEND2 + "\n" + KEEP), (FOLD, FN)]
REPL["e"] = [(INLS, CANREAD + TAILI), (ATEND_OLD, ATEND + "\n" + KEEP2), (FOLD, FN)]
REPL["f"] = [(INLS, CANREAD + TAILI2), (ATEND_OLD, ATEND + "\n" + KEEP), (FOLD, FN2)]
REPL["g"] = [(INLS, CANREAD + TAILI2), (ATEND_OLD, ATEND2 + "\n" + KEEP2), (FOLD, FN2)]
KEEP3 = """static inline void SfdMpsKeepHdr(SfdMpsHdr *hdr, SfdMpsSysInfo *sys, u8 *buf, s32 len) {
    s32 n = (len < 0xB0) ? len : 0xB0;
    if (sys->x0c > 0) {
        hdr->syslen = n;
    } else if (sys->x08 > 0) {
        hdr->psmlen = n;
        hdr = (SfdMpsHdr *)hdr->psm;
    } else {
        return;
    }
    fn_803D35D4(hdr, buf, n);
}

"""
KEEP4 = """static inline void SfdMpsKeepHdr(u8 *dst, SfdMpsSysInfo *sys, u8 *buf, s32 len) {
    s32 n = (len < 0xB0) ? len : 0xB0;
    if (sys->x0c > 0) {
        ((SfdMpsHdr *)dst)->syslen = n;
    } else if (sys->x08 > 0) {
        ((SfdMpsHdr *)dst)->psmlen = n;
        dst += 0xB0;
    } else {
        return;
    }
    fn_803D35D4(dst, buf, n);
}

"""
REPL["h"] = [(INLS, CANREAD + TAILI2), (ATEND_OLD, ATEND2 + "\n" + KEEP3), (FOLD, FN2)]
REPL["i"] = [(INLS, CANREAD + TAILI2), (ATEND_OLD, ATEND2 + "\n" + KEEP4), (FOLD, FN2.replace("SfdMpsKeepHdr(hdr,", "SfdMpsKeepHdr((u8 *)hdr,"))]
KEEP5 = """static inline void SfdMpsKeepHdr(SfdMpsHn *hn, void *mps, u8 *buf, s32 len) {
    SfdMpsSysInfo sys;
    SfdMpsInfo *info;
    SfdMpsHdr *hdr;
    s32 n;
    info = SfdMpsFrmInfo(hn);
    if (info == NULL || info->valid != 0) {
        return;
    }
    hdr = &info->hdr;
    fn_803D4970(mps, &sys);
    n = (len < 0xB0) ? len : 0xB0;
    if (sys.x0c > 0) {
        hdr->syslen = n;
    } else if (sys.x08 > 0) {
        hdr->psmlen = n;
        hdr = (SfdMpsHdr *)hdr->psm;
    } else {
        return;
    }
    fn_803D35D4(hdr, buf, n);
}

"""
OLDBLK = """        info = SfdMpsFrmInfo(hn);
        if (info != NULL && info->valid == 0) {
            hdr = &info->hdr;
            fn_803D4970(mps, &sys);
            SfdMpsKeepHdr(hdr, &sys, buf, len);
        }
"""
FN3 = FN2.replace(OLDBLK, "        SfdMpsKeepHdr(hn, mps, buf, len);\n").replace("    SfdMpsSysInfo sys;\n    SfdMpsInfo *info;\n    SfdMpsHdr *hdr;\n", "")
assert FN3 != FN2
REPL["j"] = [(INLS, CANREAD + TAILI2), (ATEND_OLD, ATEND2 + "\n" + KEEP5), (FOLD, FN3)]
FN4 = FN2.replace(OLDBLK, """        info = SfdMpsFrmInfo(hn);
        if (info != NULL && info->valid == 0) {
            hdr = &info->hdr;
            fn_803D4970(mps, &sys);
            n = (len < 0xB0) ? len : 0xB0;
            if (sys.x0c > 0) {
                hdr->syslen = n;
            } else if (sys.x08 > 0) {
                hdr->psmlen = n;
                hdr = (SfdMpsHdr *)hdr->psm;
            } else {
                goto skiphdr;
            }
            fn_803D35D4(hdr, buf, n);
        }
    skiphdr:
""")
REPL["k"] = [(INLS, CANREAD + TAILI2), (ATEND_OLD, ATEND2), (FOLD, FN4)]
def pro(fn, top, init):
    f = fn.replace("    s32 code = 0;\n    s32 err = 0;\n", top)
    f = f.replace("    *used = 0;\n    *skip = 0;\n", init)
    assert f != fn
    return [(INLS, CANREAD + TAILI2), (ATEND_OLD, ATEND2 + "\n" + KEEP5), (FOLD, f)]
T2 = "    s32 code;\n    s32 err;\n"
REPL["p1"] = pro(FN3, T2, "    *used = 0;\n    *skip = 0;\n    code = 0;\n    err = 0;\n")
REPL["p2"] = pro(FN3, T2, "    code = 0;\n    err = 0;\n    *used = code;\n    *skip = code;\n")
REPL["p3"] = pro(FN3, T2, "    err = 0;\n    *used = code = 0;\n    *skip = code;\n")
REPL["p4"] = pro(FN3, T2, "    err = 0;\n    *skip = *used = code = 0;\n")
REPL["p5"] = pro(FN3, "    s32 code = 0;\n    s32 err;\n", "    *used = 0;\n    *skip = 0;\n    err = 0;\n")
REPL["p6"] = pro(FN3, "    s32 err = 0;\n    s32 code = 0;\n", "    *used = 0;\n    *skip = 0;\n")
def pro2(fn, top, init, inls, keep=KEEP5):
    f = fn.replace("    s32 code = 0;\n    s32 err = 0;\n", top)
    f = f.replace("    *used = 0;\n    *skip = 0;\n", init)
    return [(INLS, inls), (ATEND_OLD, ATEND2 + "\n" + keep), (FOLD, f)]
P4 = ("    s32 code;\n    s32 err;\n", "    err = 0;\n    *skip = *used = code = 0;\n")
REPL["e3"] = pro2(FN3, P4[0], P4[1], TAILI2 + CANREAD)
CR2 = CANREAD.replace("""    if (rest < 4) {
        SfdMpsChkEnd(hn, &end);
        if (end != 0) {
            return 0;
        }
    }""", """    if (rest < 4 && SfdMpsInEnd(hn) != 0) {
        return 0;
    }""").replace("    s32 end;\n", "", 1)
INEND = """static inline s32 SfdMpsInEnd(SfdMpsHn *hn) {
    s32 end;
    SfdMpsChkEnd(hn, &end);
    return end;
}

"""
REPL["e1"] = pro2(FN3, P4[0], P4[1], INEND + CR2 + TAILI2)
TAILI3 = TAILI2.replace("""    s32 end;
    SfdMpsChkEnd(hn, &end);
    if (end == 0 && len > hn->x028) {""", """    if (SfdMpsInEnd(hn) == 0 && len > hn->x028) {""")
REPL["e4"] = pro2(FN3, P4[0], P4[1], INEND + CANREAD + TAILI3)
REPL["e5"] = pro2(FN3, P4[0], P4[1], INEND + CR2 + TAILI3)
