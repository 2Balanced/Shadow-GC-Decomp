"""Wave 54 (C3): fn_803BEA78 with the input read written in the function (no inline)."""
import os
SCORE = ['fn_803BEA78']
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_encd.c"), encoding="utf-8").read().replace("\r\n", "\n")
a = _s.index("s32 fn_803BEA78(AdxEncObj *enc) {\n")
b = _s.index("\n}\n", a) + 3
FN = _s[a:b]
READ = """        m = 0;
        for (i = 0; i < enc->nch; i++) {
            m = (u32)enc->sji[i]->vtbl->f24(enc->sji[i], 1) / 2;
            if (m < n) {
                m = 0;
                goto done;
            }
        }
        for (i = 0; i < enc->nch; i++) {
            for (m = 0; m < n;) {
                enc->sji[i]->vtbl->f18(enc->sji[i], 1, n * 2, &ck);
                memcpy(buf[i] + m, ck.data, ck.len);
                m += (s16)((u32)ck.len / 2);
                enc->sji[i]->vtbl->f20(enc->sji[i], 0, &ck);
            }
        }
    done:
        if (m == 0) {
"""
CALL = "        if (adxenc_read(enc, enc->sji, buf, n) == 0) {\n"
PL = """                fn_803BF188(enc, i);
                enc->f290[i] = enc->pred[i]->scale;
                enc->f298[i] = enc->pred[i]->rscale;
                enc->f88[i] = enc->pred[i]->next->f08;
                enc->f8c[i] = enc->pred[i]->next->f0a;
"""
PL2 = """                fn_803BF188(enc, i);
                pred = enc->pred[i];
                next = pred->next;
                enc->f290[i] = pred->scale;
                enc->f298[i] = pred->rscale;
                enc->f88[i] = next->f08;
                enc->f8c[i] = next->f0a;
"""
D0 = "    s32 n;\n    s32 i;\n"
REPL = {}
for dk, dv in {"d1": "    s32 n;\n    s32 i;\n    s32 m;\n    SjChunk ck;\n", "d2": "    SjChunk ck;\n    s32 m;\n    s32 n;\n    s32 i;\n",
               "d3": "    s32 n;\n    s32 m;\n    s32 i;\n    SjChunk ck;\n"}.items():
    for pk in ["", "p"]:
        f = FN.replace(CALL, READ).replace(D0, dv)
        if pk:
            f = f.replace(PL, PL2).replace(dv, dv + "    AdxEncPred *pred;\n    AdxEncPred *next;\n")
        REPL[dk + pk] = [(FN, f)]
