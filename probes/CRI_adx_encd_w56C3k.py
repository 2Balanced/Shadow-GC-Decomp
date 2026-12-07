"""Wave 56 (C3): fn_803BEA78 matched form: which of its inlines are needed."""
SCORE = ["fn_803BEA78", "fn_803BF188"]
GH = "    adxenc_GetHist(&enc->f88[ch], &enc->f8c[ch], next->f08, next->f0a);\n"
REPL = {
 "base": [],
 "s1": [(GH, "    enc->f88[ch] = next->f08;\n    enc->f8c[ch] = next->f0a;\n")],
 "s2": [("    SJ *sji;\n    SjChunk ck;\n    s32 m = 0;\n    s32 i;\n", "    SjChunk ck;\n    s32 m = 0;\n    s32 i;\n    SJ *sji;\n")],
 "s3": [("        i = sjo->vtbl->f24(sjo, 0) / 18;\n        n = i / enc->nch;\n", "        n = sjo->vtbl->f24(sjo, 0) / 18;\n        i = n / enc->nch;\n        n = i;\n")],
}
