"""Wave 56 (C3): fn_803BEA78 with the reader's sji parameter written (kept as retail's hoisted
&enc->sji), then the predictor in locals and declaration orders."""
SCORE = ["fn_803BEA78"]
RD = "    s32 m = 0;\n    s32 i;\n\n    for (i = 0; i < enc->nch; i++) {\n        m = (u32)sji[i]"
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
PL3 = """                fn_803BF188(enc, i);
                pred = enc->pred[i];
                enc->f290[i] = pred->scale;
                enc->f298[i] = pred->rscale;
                enc->f88[i] = pred->next->f08;
                enc->f8c[i] = pred->next->f0a;
"""
D = "    s16 *buf[2];\n    s32 n;\n    s32 i;\n\n    do {\n"
W = [(RD, "    s32 m = 0;\n    s32 i;\n\n    sji = (SJ *)sji;\n    for (i = 0; i < enc->nch; i++) {\n        m = (u32)sji[i]")]
REPL = {"w": W}
for dk, d in {"a": "    s16 *buf[2];\n    s32 n;\n    s32 i;\n    AdxEncPred *pred;\n    AdxEncPred *next;\n\n    do {\n",
              "b": "    s16 *buf[2];\n    AdxEncPred *pred;\n    AdxEncPred *next;\n    s32 n;\n    s32 i;\n\n    do {\n",
              "c": "    AdxEncPred *pred;\n    AdxEncPred *next;\n    s16 *buf[2];\n    s32 n;\n    s32 i;\n\n    do {\n",
              "d": "    s16 *buf[2];\n    s32 n;\n    s32 i;\n    AdxEncPred *next;\n    AdxEncPred *pred;\n\n    do {\n"}.items():
    REPL["w2" + dk] = W + [(D, d), (PL, PL2)]
    REPL["w3" + dk] = W + [(D, d.replace("    AdxEncPred *next;\n", "")), (PL, PL3)]
NB = "        n = enc->f3c - enc->f30;\n        if (enc->f44 < n) {\n            n = enc->f44;\n        }\n        buf[0] = enc->f90[0];\n        buf[1] = enc->f90[1];\n"
B1 = "        buf[0] = enc->f90[0];\n        buf[1] = enc->f90[1];\n        n = enc->f3c - enc->f30;\n        if (enc->f44 < n) {\n            n = enc->f44;\n        }\n"
B2 = "        n = enc->f3c - enc->f30;\n        buf[0] = enc->f90[0];\n        buf[1] = enc->f90[1];\n        if (enc->f44 < n) {\n            n = enc->f44;\n        }\n"
for k in list(REPL):
    if k.startswith("w2"):
        REPL[k + "_b1"] = REPL[k] + [(NB, B1)]
        REPL[k + "_b2"] = REPL[k] + [(NB, B2)]
