# Wave 49 (agent c4): fn_803B6C6C, the hoisted 0x7FFFFFFF (retail r31) and len (retail r28).
NC = "    n = fn_803B666C(sjd);\n    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {\n"
D = "    s32 n;\n    s32 len;\n    s32 k;\n\n    if (sjd->f3c >= 0"
F = "void fn_803B6C6C(AdxsjdObj *sjd) {\n    ADXB adxb"
INL = "static inline s32 AdxsjdChunkLen(AdxsjdObj *sjd) {\n    return sjd->ck.len;\n}\n\n"
REPL = {
    "nocall1": [(NC, "    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < fn_803B666C(sjd)) {\n"), (D, "    s32 len;\n    s32 k;\n\n    if (sjd->f3c >= 0")],
    "nocall2": [(NC, "    if (fn_803B666C(sjd) > sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2) {\n"), (D, "    s32 len;\n    s32 k;\n\n    if (sjd->f3c >= 0")],
    "nfirst": [(D, "    s32 len;\n    s32 k;\n\n    if (sjd->f3c >= 0"), ("    ADXB adxb = sjd->adxb;\n    SJ sji = sjd->sji;\n    SjChunk rest;\n", "    s32 n;\n    ADXB adxb = sjd->adxb;\n    SJ sji = sjd->sji;\n    SjChunk rest;\n")],
    "ncast": [(NC, "    n = (s32)fn_803B666C(sjd);\n    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {\n")],
    "nblock": [(D, "    s32 len;\n    s32 k;\n\n    if (sjd->f3c >= 0"), (NC, "    {\n    s32 n = fn_803B666C(sjd);\n    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {\n"), ("        sji->vtbl->f1c(sji, 1, &sjd->ck);\n        return;\n    }\n    if (fn_803BAAA0(adxb) == 10)", "        sji->vtbl->f1c(sji, 1, &sjd->ck);\n        return;\n    }\n    }\n    if (fn_803BAAA0(adxb) == 10)")],
    "leninl": [(F, INL + F), ("                len = sjd->ck.len;\n", "                len = AdxsjdChunkLen(sjd);\n")],
    "lenlast": [(D, "    s32 n;\n    s32 k;\n    s32 len;\n\n    if (sjd->f3c >= 0")],
    "lenfirst": [(D, "    s32 n;\n    s32 k;\n\n    if (sjd->f3c >= 0"), ("    ADXB adxb = sjd->adxb;\n    SJ sji = sjd->sji;\n    SjChunk rest;\n", "    s32 len;\n    ADXB adxb = sjd->adxb;\n    SJ sji = sjd->sji;\n    SjChunk rest;\n")],
}
SCORE = ["fn_803B6C6C"]
