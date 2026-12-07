SCORE = ["fn_803F21C4"]
OLD = open("src/CRI/sfd_mps.c", encoding="utf-8").read().replace("\r\n", "\n")
_s = OLD.index("#pragma opt_common_subs off\ns32 fn_803F21C4(")
_e = OLD.index("#pragma opt_common_subs reset\n", _s) + len("#pragma opt_common_subs reset\n")
FOLD = OLD[_s:_e]
INL = """static inline s32 SfdMpsSend(SfdMpsHn *hn, s32 a, u8 *buf, s32 len) {
    SfdMpsOut o;
    SfdSj *sj;
    void (*fn1)(void *hn, s32 a);
    void (*fn2)(void *obj, s32 a);
    void *obj;
    s32 ok;
    if (hn->sjp == 8) {
        return 1;
    }
    fn_803EFB70(hn, hn->sjp, a, &o);
    sj = o.sj;
    fn1 = o.fn1;
    fn2 = o.fn2;
    obj = o.obj;
    if (sj == NULL) {
        return 1;
    }
    ok = SfdMpsPut(sj, buf, len);
    if (ok == 1) {
        if (fn1 != NULL) {
            fn1(hn, a);
        }
        if (fn2 != NULL) {
            fn2(obj, a);
        }
    }
    return ok;
}

"""
FN = """s32 fn_803F21C4(SfdMpsHn *hn, s32 a, u8 *buf, s32 len, s64 pts) {
    s32 out;
    if (fn_803F11A4(hn, a, buf, len, &out) != 0) {
        if (out != 0) {
            SfdMpsSend(hn, 0, buf - 0x12, len + 0x12);
        }
        return 1;
    }
    return SfdMpsSend(hn, a, buf, len);
}
"""
REPL = {"base": []}
REPL["a"] = [(FOLD, INL + "#pragma opt_common_subs off\n" + FN + "#pragma opt_common_subs reset\n")]
REPL["b"] = [(FOLD, INL + FN)]
PUT = """static inline s32 SfdMpsPut2(SfdSj *sj, u8 *src, s32 n) {
    SfdChunk ck2;
    SfdChunk ck1;
    s32 rest;
    if (sj->vt->getnum(sj, 0) < n) {
        return 0;
    }
    sj->vt->getchunk(sj, 0, n, &ck1);
    fn_803D35D4(ck1.data, src, ck1.len);
    sj->vt->putchunk(sj, 1, &ck1);
    if (ck1.len == 0) {
        return 0;
    }
    rest = n - ck1.len;
    src += ck1.len;
    if (rest > 0) {
        sj->vt->getchunk(sj, 0, rest, &ck2);
        fn_803D35D4(ck2.data, src, ck2.len);
        sj->vt->putchunk(sj, 1, &ck2);
        if (ck2.len != rest) {
            lbl_805CADD0++;
        }
    }
    return 1;
}

"""
INL2 = INL.replace("SfdMpsPut(sj", "SfdMpsPut2(sj")
REPL["c"] = [(FOLD, PUT + INL2 + FN)]
PUT3 = PUT.replace("    s32 rest;\n", "    s32 rest;\n    u8 *p;\n").replace("    src += ck1.len;\n", "    p = src + ck1.len;\n").replace("ck2.data, src,", "ck2.data, p,")
REPL["d"] = [(FOLD, PUT3 + INL2 + FN)]
PUT4 = PUT.replace("SfdMpsPut2(SfdSj *sj, u8 *src, s32 n)", "SfdMpsPut2(SfdSj *sj, u8 *src, s32 len)").replace("    s32 rest;\n", "    s32 n = len;\n").replace("rest", "n").replace("getnum(sj, 0) < n", "getnum(sj, 0) < len").replace("getchunk(sj, 0, n, &ck1)", "getchunk(sj, 0, len, &ck1)").replace("    n = n - ck1.len;\n", "    n -= ck1.len;\n")
REPL["e"] = [(FOLD, PUT4 + INL2 + FN)]
REPL["f"] = [(FOLD, INL.replace("u8 *buf, s32 len) {", "u8 *buf, u32 len) {") + FN)]
REPL["g"] = [(FOLD, INL.replace("u8 *buf, s32 len) {", "u8 *buf, u32 len) {") + "#pragma opt_common_subs off\n" + FN + "#pragma opt_common_subs reset\n")]
REPL["h"] = [(FOLD, PUT.replace("u8 *src, s32 n)", "u8 *src, u32 n)").replace("    s32 rest;\n", "    s32 rest;\n").replace("getnum(sj, 0) < n", "getnum(sj, 0) < (s32)n") + INL2 + FN)]
REPL["i"] = [(FOLD, INL.replace("    ok = SfdMpsPut(sj, buf, len);", "    ok = SfdMpsPut(sj, buf, (s32)len);").replace("u8 *buf, s32 len) {", "u8 *buf, u32 len) {") + FN)]
BODY_A = """    if (sj->vt->getnum(sj, 0) < n) {
        return 0;
    }
    sj->vt->getchunk(sj, 0, n, &ck1);
"""
def putv(name, body, decl=""):
    p = PUT.replace("    s32 rest;\n", decl).replace("rest", "n").replace("    n = n - ck1.len;\n", "    n -= ck1.len;\n")
    assert BODY_A in p
    p = p.replace(BODY_A, body)
    REPL[name] = [(FOLD, p + INL2 + FN)]
putv("j", """    m = n;
    if (sj->vt->getnum(sj, 0) < m) {
        return 0;
    }
    sj->vt->getchunk(sj, 0, m, &ck1);
""", "    s32 m;\n")
putv("k", """    if (sj->vt->getnum(sj, 0) >= n) {
        sj->vt->getchunk(sj, 0, n, &ck1);
    } else {
        return 0;
    }
""")
putv("l", """    if (n > sj->vt->getnum(sj, 0)) {
        return 0;
    }
    sj->vt->getchunk(sj, 0, n, &ck1);
""")
putv("m", """    s32 m = n;
    if (sj->vt->getnum(sj, 0) < m) {
        return 0;
    }
    sj->vt->getchunk(sj, 0, m, &ck1);
""")
REPL["n"] = [(FOLD, INL + FN.replace("SfdMpsSend(hn, 0, buf - 0x12, len + 0x12);", "SfdMpsSend(hn, 0, buf -= 0x12, len += 0x12);"))]
REPL["o"] = [(FOLD, INL + FN.replace("            SfdMpsSend(hn, 0, buf - 0x12, len + 0x12);", "            buf -= 0x12;\n            len += 0x12;\n            SfdMpsSend(hn, 0, buf, len);"))]
