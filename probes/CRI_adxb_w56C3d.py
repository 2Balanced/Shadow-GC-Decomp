"""Wave 56 (C3): fn_803BA2C8 with the callback loop's counter outside the decode-end inline
(research-notes wave 51: a counter that belongs to an inline expansion turns the hoisted zero
into a copy of the counter)."""
SCORE = ["fn_803BA2C8"]
LOOP_IN = """    if (adxb->fdc != NULL) {
        i = 0;
        fn_803BC218();
        pd = adxb->adxpd;
        for (; i < pd->result * 32; i++) {
            lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);
        }
        fn_803BC1F8();
    }
"""
DECL_IN = "    s32 i;\n    s32 t;\n    s32 blk;\n    AdxbDecHn *pd;\n    s32 nch;\n"
CALLSITE = "            adxb_decend(adxb);\n"
FNH = "void fn_803BA2C8(ADXB adxb) {\n"
LOOP_OUT = """            if (adxb->fdc != NULL) {
                pd = adxb->adxpd;
                fn_803BC218();
                for (i = 0; i < pd->result * 32; i++) {
                    lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);
                }
                fn_803BC1F8();
            }
"""
REPL = {}
DECLS = {"ip": "    s32 i;\n    AdxbDecHn *pd;\n\n", "pi": "    AdxbDecHn *pd;\n    s32 i;\n\n"}
INNER = {
 "a": "    s32 t;\n    s32 blk;\n    s32 nch;\n",
 "b": "    s32 t;\n    s32 blk;\n    AdxbDecHn *pd;\n    s32 nch;\n",
}
for dk, dv in DECLS.items():
    for ik, iv in INNER.items():
        r = [(LOOP_IN, ""), (DECL_IN, iv), (CALLSITE, LOOP_OUT + CALLSITE), (FNH, FNH + dv)]
        REPL["O" + dk + ik] = r
        # loop in its own inline with the counter passed in? no: counter in the body, loop in body
        r2 = [(LOOP_IN, ""), (DECL_IN, iv), (CALLSITE, LOOP_OUT.replace("                pd = adxb->adxpd;\n                fn_803BC218();\n                for (i = 0;", "                i = 0;\n                pd = adxb->adxpd;\n                fn_803BC218();\n                for (;") + CALLSITE), (FNH, FNH + dv)]
        REPL["Q" + dk + ik] = r2
CB_P = """static inline void adxb_cb(ADXB adxb, AdxbDecHn *pd, s32 i) {
    for (; i < pd->result * 32; i++) {
        lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);
    }
}

"""
CB_L = """static inline void adxb_cb(ADXB adxb, AdxbDecHn *pd) {
    s32 i;

    for (i = 0; i < pd->result * 32; i++) {
        lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);
    }
}

"""
LOOP_T = """            if (adxb->fdc != NULL) {
                pd = adxb->adxpd;
                fn_803BC218();
                adxb_cb(adxb, pd%s);
                fn_803BC1F8();
            }
"""
ANCH = "static inline void adxb_decend(ADXB adxb) {\n"
for ck, (cb, arg) in {"P": (CB_P, ", 0"), "L": (CB_L, "")}.items():
    for ik, iv in INNER.items():
        r = [(LOOP_IN, ""), (DECL_IN, iv), (CALLSITE, (LOOP_T % arg) + CALLSITE), (FNH, FNH + "    AdxbDecHn *pd;\n\n"), (ANCH, cb + ANCH)]
        REPL["T" + ck + ik] = r
P0 = "#pragma opt_lifetimes off\nvoid fn_803BA2C8(ADXB adxb) {\n"
E0 = "            adxb->stat = 3;\n        }\n    }\n}\n#pragma opt_lifetimes reset\n"
PR = {"L": ["opt_lifetimes"], "LC": ["opt_lifetimes", "opt_common_subs"], "LP": ["opt_lifetimes", "opt_propagation"], "LCP": ["opt_lifetimes", "opt_common_subs", "opt_propagation"], "N": [], "C": ["opt_common_subs"], "P": ["opt_propagation"]}
base = REPL["Oipa"]
for pk, ps in PR.items():
    a = "".join("#pragma %s off\n" % p for p in ps); b = "".join("#pragma %s reset\n" % p for p in ps)
    REPL["Oipa_" + pk] = base[:3] + [(P0, a + FNH + "    s32 i;\n    AdxbDecHn *pd;\n\n"), (E0, E0.replace("#pragma opt_lifetimes reset\n", b))]
import itertools
TBODY = "    t = blk - 1;\n    t = adxb->f70 + t;\n    pad = (blk - 1) - t % blk;\n"
TQ = "    q = t / blk;\n"
TBODYP = "    *tp = blk - 1;\n    *tp = adxb->f70 + *tp;\n    pad = (blk - 1) - *tp % blk;\n"
TQP = "    q = *tp / blk;\n"
ANCH = "static inline void adxb_decend(ADXB adxb) {\n"
for perm in itertools.permutations(["t", "i", "pd"]):
    decl = "".join({"t": "    s32 t;\n", "i": "    s32 i;\n", "pd": "    AdxbDecHn *pd;\n"}[v] for v in perm) + "\n"
    for ik, iv in {"a": "    s32 blk;\n    s32 nch;\n"}.items():
        r = [(LOOP_IN, ""), (DECL_IN, iv), (CALLSITE, LOOP_OUT + "            adxb_decend(adxb, &t);\n"), (ANCH, "static inline void adxb_decend(ADXB adxb, s32 *tp) {\n"), (TBODY, TBODYP), (TQ, TQP), (FNH, FNH + decl)]
        REPL["W" + "".join(v[0] for v in perm)] = r
