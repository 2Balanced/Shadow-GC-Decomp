"""Wave 56 (C3): fn_803BEA78 on w56C3g c3 (GetHist, EncCh and Pad inlines): the kept sji as an
inline local numbered after the loop pointers, a written n."""
import os, importlib.util
SCORE = ["fn_803BEA78"]
def _load(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)), n + ".py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
_g = _load("CRI_adx_encd_w56C3g")
BASE = _g.REPL["c3"]
HD = "static inline s32 adxenc_read(AdxEncObj *enc, SJ *sji, s16 **buf, s32 n) {\n    SjChunk ck;\n    s32 m = 0;\n    s32 i;\n\n    sji = (SJ *)sji;\n"
def hd(sig, decl, body):
    return "static inline s32 adxenc_read(%s) {\n%s\n%s" % (sig, decl, body)
S0 = "AdxEncObj *enc, SJ *sji, s16 **buf, s32 n"
S1 = "AdxEncObj *enc, SJ *sjp, s16 **buf, s32 n"
D0 = "    SjChunk ck;\n    s32 m = 0;\n    s32 i;\n"
V = {
 "n1": hd(S0, D0, "    sji = (SJ *)sji;\n    n = (s32)n;\n"),
 "n2": hd(S0, D0, "    n = (s32)n;\n    sji = (SJ *)sji;\n"),
 "l1": hd(S1, "    SJ *sji;\n" + D0, "    sjp = (SJ *)sjp;\n    sji = sjp;\n"),
 "l2": hd(S1, "    SjChunk ck;\n    SJ *sji;\n    s32 m = 0;\n    s32 i;\n", "    sjp = (SJ *)sjp;\n    sji = sjp;\n"),
 "l3": hd(S1, D0 + "    SJ *sji;\n", "    sjp = (SJ *)sjp;\n    sji = sjp;\n"),
 "l4": hd(S1, "    SJ *sji;\n" + D0, "    sji = (SJ *)sjp;\n"),
 "l5": hd(S1, D0 + "    SJ *sji;\n", "    sji = (SJ *)sjp;\n"),
 "l6": hd("AdxEncObj *enc, s16 **buf, s32 n", "    SJ *sji;\n" + D0, "    sji = enc->sji;\n"),
 "l7": hd("AdxEncObj *enc, s16 **buf, s32 n", D0 + "    SJ *sji;\n", "    sji = enc->sji;\n"),
}
REPL = {}
for k, h in V.items():
    r = BASE + [(HD, h)]
    if k in ("l6", "l7"):
        r = r + [("adxenc_read(enc, enc->sji, buf, n)", "adxenc_read(enc, buf, n)")]
    REPL[k] = r
    if k.startswith("l"):
        REPL[k + "n"] = [(a, b.replace("\n\n", "\n\n    n = (s32)n;\n", 1)) if a == HD else (a, b) for a, b in r]
