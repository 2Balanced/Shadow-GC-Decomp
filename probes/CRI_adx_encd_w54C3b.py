"""Wave 54 (C3): fn_803BEA78: &enc->sji kept as a hoisted base, the predictor read once."""
SCORE = ['fn_803BEA78']
A = "s32 fn_803BEA78(AdxEncObj *enc) {\n"
E = "        total += fn_803BED14(enc);\n    } while (enc->f30 < enc->f3c);\n    return total;\n}\n"
def prag(p):
    return [(A, "#pragma %s\n" % p + A), (E, E + "#pragma %s reset\n" % p.split()[0])]
D = "    s32 n;\n    s32 i;\n\n    do {\n"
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
SJ_A = [(D, "    s32 n;\n    s32 i;\n    SJ *sji = enc->sji;\n\n    do {\n"), (CALL, CALL.replace("enc->sji", "sji"))]
SJ_B = [(D, "    SJ *sji = enc->sji;\n    s32 n;\n    s32 i;\n\n    do {\n"), (CALL, CALL.replace("enc->sji", "sji"))]
PR = [(D, D.replace("    s32 i;\n", "    s32 i;\n    AdxEncPred *pred;\n    AdxEncPred *next;\n")), (PL, PL2)]
REPL = {"sja": SJ_A, "sjb": SJ_B, "pr": PR, "sja_pr": SJ_A + PR}
for k in list(REPL):
    REPL[k + "_po"] = REPL[k] + prag("opt_propagation off")
    REPL[k + "_lo"] = REPL[k] + prag("opt_lifetimes off")
REPL["base"] = [(A, A)]
REPL["sja_pr"] = SJ_A + [(D.replace("    s32 i;\n", "    s32 i;\n    SJ *sji = enc->sji;\n"), "    s32 n;\n    s32 i;\n    SJ *sji = enc->sji;\n    AdxEncPred *pred;\n    AdxEncPred *next;\n\n    do {\n"), (PL, PL2)]
