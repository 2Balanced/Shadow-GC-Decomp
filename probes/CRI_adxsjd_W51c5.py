"""Wave 51 (C5): fn_803B6C6C, n (v77, a call-result temp) takes r28 ahead of the hoisted constant."""
SCORE = ["fn_803B6C6C"]
NL = chr(10)
N1 = "    n = fn_803B666C(sjd);" + NL + "    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {"
REPL = {
 "base": [],
 "non": [(N1, "    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < fn_803B666C(sjd)) {")],
 "non2": [(N1, "    if (fn_803B666C(sjd) > sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2) {")],
 "sjo": [(N1, "    n = fn_803B666C(sjd);" + NL + "    sji = sjd->sjo[0];" + NL + "    if (sji->vtbl->f24(sji, 0) / 2 < n) {")],
 "nfirst": [("    s32 n;" + NL + "    s32 len;" + NL, "    s32 len;" + NL + "    s32 n;" + NL)],
 "ninner": [("    s32 n;" + NL, ""), (N1, "    {" + NL + "    s32 n = fn_803B666C(sjd);" + NL + "    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {"), ("        return;" + NL + "    }" + NL + "    if (fn_803BAAA0(adxb) == 10) {", "        return;" + NL + "    }" + NL + "    }" + NL + "    if (fn_803BAAA0(adxb) == 10) {")],
 "lenk": [("    s32 len;" + NL + "    s32 k;" + NL, "    s32 k;" + NL + "    s32 len;" + NL)],
 "lenfirst": [("    s32 n;" + NL + "    s32 len;" + NL + "    s32 k;" + NL, "    s32 len;" + NL + "    s32 k;" + NL + "    s32 n;" + NL)],
}
F = "void fn_803B6C6C(AdxsjdObj *sjd) {"
I1 = "inline s32 adxsjd_nsmpl(AdxsjdObj *s) { return fn_803B666C(s); }" + NL + F
I2 = "inline s32 adxsjd_nsmpl(AdxsjdObj *s) { s32 r = fn_803B666C(s); return r; }" + NL + F
I3 = "inline s32 adxsjd_half(AdxsjdObj *s) { return s->sjo[0]->vtbl->f24(s->sjo[0], 0) / 2; }" + NL + F
REPL.update({
 "inl1": [(F, I1), ("    n = fn_803B666C(sjd);", "    n = adxsjd_nsmpl(sjd);")],
 "inl2": [(F, I2), ("    n = fn_803B666C(sjd);", "    n = adxsjd_nsmpl(sjd);")],
 "inl3": [(F, I3), (N1, "    n = fn_803B666C(sjd);" + NL + "    if (adxsjd_half(sjd) < n) {")],
 "inl13": [(F, I1 + NL + I3.replace(F, "")), (N1, "    n = adxsjd_nsmpl(sjd);" + NL + "    if (adxsjd_half(sjd) < n) {")],
})
REPL.update({
 "direct": [("    n = fn_803B666C(sjd);", "    n = fn_803BA9FC(sjd->adxb);")],
 "direct_non": [(N1, "    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < fn_803BA9FC(sjd->adxb)) {")],
 "f34direct": [("    if (sjd->f34 >= fn_803B6648(sjd)) {", "    if (sjd->f34 >= fn_803BA9F4(sjd->adxb)) {")],
 "both": [("    if (sjd->f34 >= fn_803B6648(sjd)) {", "    if (sjd->f34 >= fn_803BA9F4(sjd->adxb)) {"), ("    n = fn_803B666C(sjd);", "    n = fn_803BA9FC(sjd->adxb);")],
 "inl666c": [("s32 fn_803B666C(AdxsjdObj *sjd) {" + NL + "    return fn_803BA9FC(sjd->adxb);", "s32 fn_803B666C(AdxsjdObj *sjd) {" + NL + "    s32 r = fn_803BA9FC(sjd->adxb);" + NL + "    return r;")],
})
L = "                sji->vtbl->f18(sji, 1, 0x7FFFFFFF, &sjd->ck);"
D = "    s32 len;" + NL + "    s32 k;" + NL
REPL.update({
 "big": [(D, "    s32 len;" + NL + "    s32 big;" + NL + "    s32 k;" + NL), (L, "                sji->vtbl->f18(sji, 1, big, &sjd->ck);"), ("        if (sjd->f9c != 0) {" + NL + "            do {", "        if (sjd->f9c != 0) {" + NL + "            big = 0x7FFFFFFF;" + NL + "            do {")],
 "big2": [(D, "    s32 len;" + NL + "    s32 big;" + NL + "    s32 k;" + NL), (L, "                sji->vtbl->f18(sji, 1, big, &sjd->ck);"), ("        if (sjd->f9c != 0) {" + NL + "            do {", "        big = 0x7FFFFFFF;" + NL + "        if (sjd->f9c != 0) {" + NL + "            do {")],
 "big3": [(D, "    s32 len;" + NL + "    s32 k;" + NL + "    s32 big;" + NL), (L, "                sji->vtbl->f18(sji, 1, big, &sjd->ck);"), ("        if (sjd->f9c != 0) {" + NL + "            do {", "        if (sjd->f9c != 0) {" + NL + "            big = 0x7FFFFFFF;" + NL + "            do {")],
})
END = "        return;" + NL + "    }" + NL + "    if (fn_803BAAA0(adxb) == 10) {"
REPL.update({
 "cast": [("    n = fn_803B666C(sjd);", "    n = (s32)fn_803B666C(sjd);")],
 "castu": [("    n = fn_803B666C(sjd);", "    n = (s32)(u32)fn_803B666C(sjd);")],
 "constblk": [("    s32 n;" + NL, ""), (N1, "    {" + NL + "    const s32 n = fn_803B666C(sjd);" + NL + "    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {"), (END, "        return;" + NL + "    }" + NL + "    }" + NL + "    if (fn_803BAAA0(adxb) == 10) {")],
 "constfn": [("    s32 n;" + NL, "    s32 n;" + NL), ("s32 fn_803B666C(AdxsjdObj *sjd) {" + NL + "    return fn_803BA9FC(sjd->adxb);", "s32 fn_803B666C(AdxsjdObj *sjd) {" + NL + "    return (s32)fn_803BA9FC(sjd->adxb);")],
})
DD = "    s16 hdrlen;" + NL + "    s32 n;" + NL
REPL.update({
 "constblk": [(DD, "    s16 hdrlen;" + NL), (N1, "    {" + NL + "    const s32 n = fn_803B666C(sjd);" + NL + "    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {"), (END, "        return;" + NL + "    }" + NL + "    }" + NL + "    if (fn_803BAAA0(adxb) == 10) {")],
 "blk": [(DD, "    s16 hdrlen;" + NL), (N1, "    {" + NL + "    s32 n = fn_803B666C(sjd);" + NL + "    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {"), (END, "        return;" + NL + "    }" + NL + "    }" + NL + "    if (fn_803BAAA0(adxb) == 10) {")],
 "twopath": [(N1, "    n = 0;" + NL + "    if (sjd->f34 >= 0) n = fn_803B666C(sjd);" + NL + "    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {")],
})
F34 = "    if (sjd->f34 >= fn_803B6648(sjd)) {"
REPL.update({
 "init0": [(DD, "    s16 hdrlen;" + NL + "    s32 n = 0;" + NL)],
 "f34n": [(F34, "    if (sjd->f34 >= (n = fn_803B6648(sjd))) {")],
 "f34n2": [(F34, "    n = fn_803B6648(sjd);" + NL + "    if (sjd->f34 >= n) {")],
 "top0": [("    if (sjd->f3c >= 0 && sjd->f40 >= sjd->f3c && sjd->f48 != NULL) {", "    n = 0;" + NL + "    if (sjd->f3c >= 0 && sjd->f40 >= sjd->f3c && sjd->f48 != NULL) {")],
})
for prag in ["opt_propagation off", "opt_lifetimes off", "opt_dead_assignments off", "opt_common_subs off", "opt_pointer_analysis on"]:
    k = prag.split()[0]
    REPL["P_" + k] = [(F, "#pragma " + prag + NL + F), ("s32 fn_803B6F84(void *obj,", "#pragma " + k + " reset" + NL + "s32 fn_803B6F84(void *obj,")]
REPL.update({
 "ngt": [(N1, "    n = fn_803B666C(sjd);" + NL + "    if (n > sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2) {")],
 "half": [(DD, DD + "    s32 half;" + NL), (N1, "    n = fn_803B666C(sjd);" + NL + "    half = sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2;" + NL + "    if (half < n) {")],
 "halfgt": [(DD, DD + "    s32 half;" + NL), (N1, "    n = fn_803B666C(sjd);" + NL + "    half = sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2;" + NL + "    if (n > half) {")],
 "deadret": [("            if (hdrlen > sjd->ck.len) {" + NL + "                sji->vtbl->f1c(sji, 1, &sjd->ck);" + NL, "            if (hdrlen > sjd->ck.len) {" + NL + "                n = 0;" + NL + "                sji->vtbl->f1c(sji, 1, &sjd->ck);" + NL)],
})
LOOP_OLD = ["                len = sjd->ck.len;" + NL + "                if (len == 0) {", "                for (k = 0; k < len; k++) {", "            } while (k >= len);"]
REPL.update({
 "nlen": [(LOOP_OLD[0], "                n = sjd->ck.len;" + NL + "                if (n == 0) {"), (LOOP_OLD[1], "                for (k = 0; k < n; k++) {"), (LOOP_OLD[2], "            } while (k >= n);")],
 "nlen2": [(DD + "    s32 len;" + NL, DD), (LOOP_OLD[0], "                n = sjd->ck.len;" + NL + "                if (n == 0) {"), (LOOP_OLD[1], "                for (k = 0; k < n; k++) {"), (LOOP_OLD[2], "            } while (k >= n);")],
})
