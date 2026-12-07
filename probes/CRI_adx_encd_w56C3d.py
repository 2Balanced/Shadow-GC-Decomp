"""Wave 56 (C3): fn_803BEA78 (w2d_b2 form): retail loads next->f0a and next->f08 before both stores."""
import os, importlib.util
SCORE = ["fn_803BEA78"]
_sp = importlib.util.spec_from_file_location("w56", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_adx_encd_w56C3.py"))
_w = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_w)
BASE = _w.REPL["w2d_b2"]
ST = "                enc->f88[i] = next->f08;\n                enc->f8c[i] = next->f0a;\n"
FN = "s32 fn_803BEA78(AdxEncObj *enc) {\n"
GH = "static inline void adxenc_GetHist(s16 *h1, s16 *h2, s16 a, s16 b) {\n    *h1 = a;\n    *h2 = b;\n}\n\n"
GH2 = "static inline void adxenc_GetHist(AdxEncObj *enc, s32 i, s16 a, s16 b) {\n    enc->f88[i] = a;\n    enc->f8c[i] = b;\n}\n\n"
GH3 = "static inline void adxenc_GetHist(AdxEncObj *enc, s32 ch, s16 a, s16 b) {\n    enc->f88[ch] = a;\n    enc->f8c[ch] = b;\n}\n\n"
REPL = {
 "base": BASE,
 "g1": BASE + [(FN, GH + FN), (ST, "                adxenc_GetHist(&enc->f88[i], &enc->f8c[i], next->f08, next->f0a);\n")],
 "g2": BASE + [(FN, GH2 + FN), (ST, "                adxenc_GetHist(enc, i, next->f08, next->f0a);\n")],
 "g3": BASE + [(FN, GH3 + FN), (ST, "                adxenc_GetHist(enc, i, next->f08, next->f0a);\n")],
 "g4": BASE + [(FN, GH2 + FN), (ST, "                adxenc_GetHist(enc, i, pred->next->f08, pred->next->f0a);\n")],
 "s1": BASE + [(ST, "                enc->f8c[i] = next->f0a;\n                enc->f88[i] = next->f08;\n")],
}
BASEA = _w.REPL["w2a_b2"]
for k in ("g1", "g2", "g3"):
    REPL[k + "a"] = BASEA + REPL[k][len(BASE):]
