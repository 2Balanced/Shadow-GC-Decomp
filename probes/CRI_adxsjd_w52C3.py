SCORE = ["fn_803B6C6C"]
NL = chr(10)
DECL = "    s32 len;" + NL + "    s32 k;" + NL
LOOP = """            do {
                sji->vtbl->f18(sji, 1, 0x7FFFFFFF, &sjd->ck);
                len = sjd->ck.len;
                if (len == 0) {
                    return;
                }
                for (k = 0; k < len; k++) {
                    if ((s8)sjd->ck.data[k] != 0) {
                        break;
                    }
                }
                fn_803CAEE4(&sjd->ck, k, &sjd->ck, &rest);
                sji->vtbl->f20(sji, 0, &sjd->ck);
                sji->vtbl->f1c(sji, 1, &rest);
            } while (k >= len);
"""
F = "void fn_803B6C6C(AdxsjdObj *sjd) {"
INL1 = """static inline s32 adxsjd_skip(SJ sji, AdxsjdObj *sjd, SjChunk *rest) {
    s32 len;
    s32 k;
    sji->vtbl->f18(sji, 1, 0x7FFFFFFF, &sjd->ck);
    len = sjd->ck.len;
    if (len == 0) {
        return -1;
    }
    for (k = 0; k < len; k++) {
        if ((s8)sjd->ck.data[k] != 0) {
            break;
        }
    }
    fn_803CAEE4(&sjd->ck, k, &sjd->ck, rest);
    sji->vtbl->f20(sji, 0, &sjd->ck);
    sji->vtbl->f1c(sji, 1, rest);
    return k >= len;
}

"""
REPL = {
 "blk": [(DECL, "    s32 k;" + NL), ("            do {" + NL, "            do {" + NL + "                s32 len;" + NL)],
 "blk2": [(DECL, "    s32 k;" + NL), ("        if (sjd->f9c != 0) {" + NL, "        if (sjd->f9c != 0) {" + NL + "            s32 len;" + NL)],
 "inl": [(DECL, ""), (F, INL1 + F), (LOOP, """            s32 r;
            do {
                r = adxsjd_skip(sji, sjd, &rest);
                if (r < 0) {
                    return;
                }
            } while (r);
""")],
 "inl2": [(DECL, ""), (F, INL1.replace("    s32 len;\n    s32 k;\n", "    s32 k;\n    s32 len;\n") + F), (LOOP, """            s32 r;
            do {
                r = adxsjd_skip(sji, sjd, &rest);
                if (r < 0) {
                    return;
                }
            } while (r);
""")],
 "lenk2": [(DECL, "    s32 k;" + NL + "    s32 len;" + NL)],
 "ksk": [(DECL, "    s32 k;" + NL), ("    SjChunk rest;" + NL + "    s16 hdrlen;", "    s32 len;" + NL + "    SjChunk rest;" + NL + "    s16 hdrlen;")],
 "kfirst": [(DECL, "    s32 k;" + NL), ("    ADXB adxb = sjd->adxb;" + NL, "    s32 len;" + NL + "    ADXB adxb = sjd->adxb;" + NL)],
}
BODYV = """    do {
        sji->vtbl->f18(sji, 1, 0x7FFFFFFF, &sjd->ck);
        len = sjd->ck.len;
        if (len == 0) {
            return;
        }
        for (k = 0; k < len; k++) {
            if ((s8)sjd->ck.data[k] != 0) {
                break;
            }
        }
        fn_803CAEE4(&sjd->ck, k, &sjd->ck, rest);
        sji->vtbl->f20(sji, 0, &sjd->ck);
        sji->vtbl->f1c(sji, 1, rest);
    } while (k >= len);
}

"""
CALL = "            adxsjd_skip_zero(sjd, sji, &rest);\n"
for nm, decl in (("v_lk", "    s32 len;\n    s32 k;\n"), ("v_kl", "    s32 k;\n    s32 len;\n")):
    for pn, params in (("a", "AdxsjdObj *sjd, SJ sji, SjChunk *rest"), ("b", "SJ sji, AdxsjdObj *sjd, SjChunk *rest")):
        args = "sjd, sji, &rest" if pn == "a" else "sji, sjd, &rest"
        REPL[nm + pn] = [(DECL, ""), (F, "static inline void adxsjd_skip_zero(" + params + ") {\n" + decl + BODYV + F), (LOOP, CALL.replace("sjd, sji, &rest", args))]
        REPL[nm + pn + "k"] = [(DECL, "    s32 k;\n"), (F, "static inline void adxsjd_skip_zero(" + params + ") {\n" + decl + BODYV + F), (LOOP, CALL.replace("sjd, sji, &rest", args))]
for pn, params, args in (("p1", "AdxsjdObj *sjd, SJ sji, SjChunk *rest, s32 max", "sjd, sji, &rest, 0x7FFFFFFF"),
                         ("p2", "s32 max, AdxsjdObj *sjd, SJ sji, SjChunk *rest", "0x7FFFFFFF, sjd, sji, &rest")):
    for dn, decl in (("kl", "    s32 k;\n    s32 len;\n"), ("lk", "    s32 len;\n    s32 k;\n")):
        b = BODYV.replace("0x7FFFFFFF", "max")
        REPL[pn + dn] = [(DECL, ""), (F, "static inline void adxsjd_skip_zero(" + params + ") {\n" + decl + b + F), (LOOP, "            adxsjd_skip_zero(" + args + ");\n")]
        b2 = b.replace("    do {\n", "    max = 0x7FFFFFFF;\n    do {\n", 1)
        REPL[pn + dn + "w"] = [(DECL, ""), (F, "static inline void adxsjd_skip_zero(" + params + ") {\n" + decl + b2 + F), (LOOP, "            adxsjd_skip_zero(" + args + ");\n")]
        b3 = b.replace("    do {\n", "    s32 max = 0x7FFFFFFF;\n    do {\n", 1)
N1 = "    n = fn_803B666C(sjd);\n    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {"
INLS = {
 "n1": "static inline s32 adxsjd_short(AdxsjdObj *sjd, s32 n) {\n    return sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n;\n}\n\n",
 "n2": "static inline s32 adxsjd_short(AdxsjdObj *sjd, s32 n) {\n    n = n;\n    return sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n;\n}\n\n",
 "n3": "static inline s32 adxsjd_short(AdxsjdObj *sjd, s32 n) {\n    s32 room = sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2;\n    return room < n;\n}\n\n",
 "n4": "static inline s32 adxsjd_short(s32 n, AdxsjdObj *sjd) {\n    return sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n;\n}\n\n",
}
for k, v in INLS.items():
    call = "    if (adxsjd_short(sjd, fn_803B666C(sjd))) {" if k != "n4" else "    if (adxsjd_short(fn_803B666C(sjd), sjd)) {"
    REPL[k] = [(F, v + F), (N1, call)]
    REPL[k + "x"] = [(F, v + F), (N1, call), (DECL, "    s32 k;\n    s32 len;\n")]
GET = "static inline s32 adxsjd_cklen(AdxsjdObj *s) {\n    return s->ck.len;\n}\n\n"
LA = "                len = sjd->ck.len;\n"
LOOPC = LOOP.replace("            do {\n", "            do {\n                const s32 len = sjd->ck.len;\n").replace(LA, "")
# len must be visible in while(): do-while scope ends before while; use for(;;) with break
LOOPF = """            for (;;) {
                sji->vtbl->f18(sji, 1, 0x7FFFFFFF, &sjd->ck);
                {
                const s32 len = LENEXPR;
                if (len == 0) {
                    return;
                }
                for (k = 0; k < len; k++) {
                    if ((s8)sjd->ck.data[k] != 0) {
                        break;
                    }
                }
                fn_803CAEE4(&sjd->ck, k, &sjd->ck, &rest);
                sji->vtbl->f20(sji, 0, &sjd->ck);
                sji->vtbl->f1c(sji, 1, &rest);
                if (k < len) {
                    break;
                }
                }
            }
"""
REPL["cf1"] = [(DECL, "    s32 k;\n"), (LOOP, LOOPF.replace("LENEXPR", "sjd->ck.len"))]
REPL["cf2"] = [(DECL, "    s32 k;\n"), (F, GET + F), (LOOP, LOOPF.replace("LENEXPR", "adxsjd_cklen(sjd)"))]
REPL["cf3"] = [(DECL, "    s32 k;\n"), (F, GET + F), (LOOP, LOOPF.replace("LENEXPR", "adxsjd_cklen(sjd)").replace("const s32", "s32"))]
