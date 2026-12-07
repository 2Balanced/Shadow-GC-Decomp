"""Wave 56 (C3): fn_803BEA78 on the GetHist form (w56C3d g1): the per-channel encode and the
padding loop as inlines of their own, separate loop variables, a written n."""
import os, importlib.util
SCORE = ["fn_803BEA78"]
def _load(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)), n + ".py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
_d = _load("CRI_adx_encd_w56C3d")
BASE = _d.REPL["g1"]
FN = "s32 fn_803BEA78(AdxEncObj *enc) {\n"
FL = "    s16 *buf[2];\n    s32 n;\n    s32 i;\n    AdxEncPred *next;\n    AdxEncPred *pred;\n"
LAST = """            for (i = 0; i < enc->nch; i++) {
                fn_803BF188(enc, i);
                pred = enc->pred[i];
                next = pred->next;
                enc->f290[i] = pred->scale;
                enc->f298[i] = pred->rscale;
                adxenc_GetHist(&enc->f88[i], &enc->f8c[i], next->f08, next->f0a);
                fn_803BEF54(enc, i);
            }
"""
ENC = """static inline void adxenc_EncCh(AdxEncObj *enc, s32 ch) {
    AdxEncPred *pred;
    AdxEncPred *next;

    fn_803BF188(enc, ch);
    pred = enc->pred[ch];
    next = pred->next;
    enc->f290[ch] = pred->scale;
    enc->f298[ch] = pred->rscale;
    adxenc_GetHist(&enc->f88[ch], &enc->f8c[ch], next->f08, next->f0a);
    fn_803BEF54(enc, ch);
}

"""
PADL = """            if (n < enc->f44) {
                for (i = 0; i < enc->nch; i++) {
                    if (buf[i] != NULL) {
                        memset(buf[i] + n, 0, (enc->f44 - n) * 2);
                    }
                }
            }
"""
PAD = """static inline void adxenc_Pad(AdxEncObj *enc, s16 **buf, s32 n) {
    s32 i;

    if (n < enc->f44) {
        for (i = 0; i < enc->nch; i++) {
            if (buf[i] != NULL) {
                memset(buf[i] + n, 0, (enc->f44 - n) * 2);
            }
        }
    }
}

"""
RD = "    s32 m = 0;\n    s32 i;\n\n    sji = (SJ *)sji;\n"
V = {
 "c1": [(FN, ENC + FN), (LAST, "            for (i = 0; i < enc->nch; i++) {\n                adxenc_EncCh(enc, i);\n            }\n"),
        (FL, "    s16 *buf[2];\n    s32 n;\n    s32 i;\n")],
 "c2": [(FN, PAD + FN), (PADL, "            adxenc_Pad(enc, buf, n);\n")],
 "c4": [(RD, RD + "    n = n;\n")],
 "c5": [(LAST, LAST.replace("(i = 0; i < enc->nch; i++)", "(ch = 0; ch < enc->nch; ch++)").replace("[i]", "[ch]").replace("enc, i)", "enc, ch)")),
        (FL, FL + "    s32 ch;\n")],
 "c6": [(PADL, PADL.replace("(i = 0; i < enc->nch; i++)", "(j = 0; j < enc->nch; j++)").replace("[i]", "[j]")), (FL, FL + "    s32 j;\n")],
}
V["c3"] = V["c1"] + V["c2"]
V["c7"] = V["c1"] + V["c4"]
V["c8"] = V["c2"] + V["c4"]
V["c9"] = V["c5"] + V["c6"]
FAE = "    } while (enc->f30 < enc->f3c);\n    return total;\n}\n"
REPL = {}
for k, v in V.items():
    REPL[k] = BASE + v
    REPL[k + "_cs"] = BASE + v + [(FN, "#pragma opt_common_subs off\n" + FN), (FAE, FAE + "#pragma opt_common_subs reset\n")]
