"""Wave 54 (C3): fn_803BE848 put16's lha/lwz order."""
SCORE = ['fn_803BE848']
O = "        *(s16 *)ck.data = *(s16 *)v;\n"
A = "s32 fn_803BE848(AdxEncObj *enc) {\n"
E = "    for (i = 0; i < pad; i++) {\n        adxenc_put(sjo, &b, 1);\n    }\n    return n;\n}\n"
def prag(p):
    return [(A, "#pragma %s\n" % p + A), (E, E + "#pragma %s reset\n" % p.split()[0])]
REPL = {
 "m_po": [(O, "        s16 *d = (s16 *)ck.data;\n        *d = *(s16 *)v;\n")] + prag("opt_propagation off"),
 "m2_po": [(O, "        s16 *d;\n        d = (s16 *)ck.data;\n        *d = *(s16 *)v;\n")] + prag("opt_propagation off"),
 "memcpy": [(O, "        memcpy(ck.data, v, 2);\n")],
 "po": prag("opt_propagation off"),
 "lo": prag("opt_lifetimes off"),
 "cs": prag("opt_common_subs off"),
 "da": prag("opt_dead_assignments off"),
 "s16p": [("static inline void adxenc_put16(SJ sj, void *v) {", "static inline void adxenc_put16(SJ sj, s16 *v) {"), (O, "        *(s16 *)ck.data = *v;\n")],
 "u16p": [("static inline void adxenc_put16(SJ sj, void *v) {", "static inline void adxenc_put16(SJ sj, u16 *v) {"), (O, "        *(u16 *)ck.data = *v;\n")],
 "val": [("static inline void adxenc_put16(SJ sj, void *v) {", "static inline void adxenc_put16(SJ sj, s16 v) {"), (O, "        *(s16 *)ck.data = v;\n"),
         ("    adxenc_put16(sjo, &w);\n    w = pad;\n    adxenc_put16(sjo, &w);\n", "    adxenc_put16(sjo, w);\n    w = pad;\n    adxenc_put16(sjo, w);\n")],
}
FA = "s32 fn_803BF188(AdxEncObj *enc, s32 ch) {\n"
FE = "        adxenc_Decode(pred->next, d);\n        src++;\n    }\n    return 0;\n}\n"
def fprag(p):
    return [(FA, "#pragma %s\n" % p + FA), (FE, FE + "#pragma %s reset\n" % p.split()[0])]
QV = "        v = q * pred->rscale;\n"
for p in ["opt_propagation off", "opt_lifetimes off", "opt_common_subs off", "opt_dead_assignments off", "opt_loop_invariants off", "opt_strength_reduction off", "opt_pointer_analysis on"]:
    REPL["F_" + p.split()[0]] = fprag(p)
REPL["F_q1"] = [(QV, "        v = pred->rscale * q;\n")]
REPL["F_q2"] = [(QV, "        v = (double)q * pred->rscale;\n")]
REPL["F_q3"] = [(QV, "        v = q * (double)pred->rscale;\n")]
REPL["F_q4"] = [(QV, "        v = (s32)q * pred->rscale;\n")]
REPL["F_rs"] = [("        pred->rscale = 32767.0 / pred->maxerr;\n", "        pred->rscale = 32767.0 / (double)pred->maxerr;\n")]
SCORE.append('fn_803BF188')
L2 = "    adxenc_SetHist(pred->next, enc->f88[ch], enc->f8c[ch]);\n    for (i = 0; i < enc->f44; i++) {\n"
REPL["F_dec"] = [(L2, "    adxenc_SetHist(dec, enc->f88[ch], enc->f8c[ch]);\n    for (i = 0; i < enc->f44; i++) {\n")]
REPL["F_j"] = [("    s32 code;\n\n    adxenc_SetHist(pred, enc->f88[ch]", "    s32 code;\n    s32 j;\n\n    adxenc_SetHist(pred, enc->f88[ch]"),
               (L2, "    adxenc_SetHist(pred->next, enc->f88[ch], enc->f8c[ch]);\n    for (j = 0; j < enc->f44; j++) {\n"),
               ("        adxenc_Predict(pred, i, s);\n        q = adxenc_GetErr(pred, i);\n", "        adxenc_Predict(pred, j, s);\n        q = adxenc_GetErr(pred, j);\n"),
               ("        pred->code[i] = code;\n", "        pred->code[j] = code;\n")]
REPL["F_i0"] = [(L2, "    adxenc_SetHist(pred->next, enc->f88[ch], enc->f8c[ch]);\n    i = 0;\n    for (; i < enc->f44; i++) {\n")]
REPL["F_rsv"] = [("    if (pred->maxerr == 0) {\n        pred->rscale = 32767.0;\n    } else {\n        pred->rscale = 32767.0 / pred->maxerr;\n    }\n",
                  "    pred->rscale = (pred->maxerr == 0) ? 32767.0 : 32767.0 / pred->maxerr;\n")]
SH = "    adxenc_SetHist(pred->next, enc->f88[ch], enc->f8c[ch]);\n"
REPL["G_ep"] = [(L2, L2.replace("pred->next", "enc->pred[ch]->next"))]
REPL["G_d2"] = [(L2, "    dec = pred->next;\n" + L2.replace("pred->next", "dec"))]
REPL["G_ord"] = [(L2, "    adxenc_SetHist(pred->next, enc->f88[ch], enc->f8c[ch]);\n    i = 0;\n    while (i < enc->f44) {\n"), ("        src++;\n    }\n    return 0;", "        src++;\n        i++;\n    }\n    return 0;")]
OUT = "    u8 *out = enc->f2a8[ch] - 1;\n"
HA = "void fn_803BEF54(AdxEncObj *enc, s32 ch) {\n"
HE = "        *out |= (s8)((u8)(code << (8 - enc->f54)) >> (8 - enc->f54) << (enc->f54 * (per - nib++)));\n    }\n}\n"
def hprag(p):
    return [(HA, "#pragma %s\n" % p + HA), (HE, HE + "#pragma %s reset\n" % p.split()[0])]
FIRSTL = "    for (i = 0; i < enc->f44; i++) {\n        err[i] = adxenc_GetErr(pred, i);\n"
VAR = {
 "H_dec": [(OUT, "    u8 *out = enc->f2a8[ch];\n"), (FIRSTL, "    out--;\n" + FIRSTL)],
 "H_amp": [(OUT, "    u8 *out = &enc->f2a8[ch][-1];\n")],
 "H_cast": [(OUT, "    u8 *out = (u8 *)enc->f2a8[ch] - 1;\n")],
 "H_neg": [(OUT, "    u8 *out = enc->f2a8[ch] + -1;\n")],
}
for k, v in list(VAR.items()):
    REPL[k] = v
    REPL[k + "_po"] = v + hprag("opt_propagation off")
    REPL[k + "_lo"] = v + hprag("opt_lifetimes off")
REPL["H_po"] = hprag("opt_propagation off")
SCORE.append('fn_803BEF54')
IFB = "        if (i % per == 0) {\n            nib = 1;\n            *++out = 0;\n        }\n        *out |= "
DCL = "    s32 code;\n\n    for (i = 0; i < enc->f44; i++) {\n        err[i]"
for kt in ["s32"]:
    for init in ["-1"]:
        for form in ["a", "b"]:
            body = ("        if (i % per == 0) {\n            nib = 1;\n            out[++k] = 0;\n        }\n        out[k] |= " if form == "a" else
                    "        if (i % per == 0) {\n            nib = 1;\n            k++;\n            out[k] = 0;\n        }\n        out[k] |= ")
            for pos in ["end", "start"]:
                d = (DCL.replace("    s32 code;\n", "    s32 code;\n    %s k = %s;\n" % (kt, init)) if pos == "end" else
                     DCL)
                r = [(OUT, "    u8 *out = enc->f2a8[ch];\n" + ("    s32 k = -1;\n" if pos == "start" else "")), (IFB, body), (DCL, d)]
                REPL["K_%s_%s" % (form, pos)] = r
                REPL["K_%s_%s_lo" % (form, pos)] = r + hprag("opt_lifetimes off")
KB = REPL["K_a_end"]
HD = "    s16 *err = enc->f110[ch];\n    s16 *qerr = enc->f190[ch];\n    s16 *dec = enc->f210[ch];\n    AdxEncPred *pred = enc->pred[ch];\n    u8 *out = enc->f2a8[ch];\n    s32 per = 8 / enc->f54;\n    s32 nib = 0;\n    s32 i;\n"
import itertools
lines = {"err": "    s16 *err = enc->f110[ch];\n", "qerr": "    s16 *qerr = enc->f190[ch];\n", "dec": "    s16 *dec = enc->f210[ch];\n",
         "pred": "    AdxEncPred *pred = enc->pred[ch];\n", "out": "    u8 *out = enc->f2a8[ch];\n", "per": "    s32 per = 8 / enc->f54;\n",
         "nib": "    s32 nib = 0;\n", "i": "    s32 i;\n"}
orders = {
 "i_bp": ["err", "qerr", "dec", "i", "pred", "out", "per", "nib"],
 "i_first": ["i", "err", "qerr", "dec", "pred", "out", "per", "nib"],
 "per_bp": ["err", "qerr", "dec", "per", "pred", "out", "nib", "i"],
 "per_bp_i": ["err", "qerr", "dec", "i", "per", "pred", "out", "nib"],
 "per_first_i": ["per", "err", "qerr", "dec", "i", "pred", "out", "nib"],
 "i_per_bp": ["err", "qerr", "dec", "per", "i", "pred", "out", "nib"],
}
for k, o in orders.items():
    REPL["L_" + k] = [(HD.replace("    u8 *out = enc->f2a8[ch] - 1;\n", ""), "".join(lines[x] for x in o))]
# apply after KB's OUT replacement: chain KB first
for k in list(REPL):
    if k.startswith("L_"):
        REPL[k] = KB + REPL[k]
orders2 = {
 "M1": ["err", "qerr", "dec", "i", "nib", "per", "pred", "out"],
 "M2": ["err", "qerr", "dec", "i", "nib", "per", "out", "pred"],
 "M3": ["err", "qerr", "dec", "i", "per", "out", "pred", "nib"],
 "M4": ["err", "qerr", "dec", "i", "per", "nib", "pred", "out"],
}
for k, o in orders2.items():
    REPL["N_" + k] = KB + [(HD, "".join(lines[x] for x in o))]
ST = "        out[k] |= (s8)((u8)(code << (8 - enc->f54)) >> (8 - enc->f54) << (enc->f54 * (per - nib++)));\n"
REPL["P_after"] = [(ST, ST.replace("nib++", "nib") + "        nib++;\n")]
REPL["P_before"] = [(ST, "        nib++;\n" + ST.replace("nib++", "(nib - 1)"))]
REPL["P_pre"] = [(ST, ST.replace("(per - nib++)", "(per + 1 - ++nib)"))]
REPL["P_po"] = hprag("opt_propagation off")
REPL["P_lo"] = hprag("opt_lifetimes off")
REPL["P_cs"] = hprag("opt_common_subs off")
REPL["P_da"] = hprag("opt_dead_assignments off")
REPL["P_li"] = hprag("opt_loop_invariants off")
REPL["P_sr"] = hprag("opt_strength_reduction off")
