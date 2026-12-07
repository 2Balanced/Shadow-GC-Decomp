"""Wave 54 (C3): fn_803B6C6C loop shapes (the hoisted 0x80000000 against len)."""
SCORE = ["fn_803B6C6C"]
DO = "            do {\n"
WH = "            } while (k >= len);\n"
REPL = {
 "for": [(DO, "            for (;;) {\n"), (WH, "                if (k < len) {\n                    break;\n                }\n            }\n")],
 "while1": [(DO, "            while (1) {\n"), (WH, "                if (k < len) {\n                    break;\n                }\n            }\n")],
 "whk": [(DO, "            k = len = 0;\n            while (k >= len) {\n"), (WH, "            }\n")],
 "goto": [(DO, "        again:\n"), (WH, "            if (k >= len) {\n                goto again;\n            }\n")],
}
A = "void fn_803B6C6C(AdxsjdObj *sjd) {\n"
E = "    fn_803BA888(adxb, sjd->ck.data, sjd->ck.len);\n    fn_803BA870(adxb);\n}\n"
LO = [(A, "#pragma opt_lifetimes off\n" + A), (E, E + "#pragma opt_lifetimes reset\n")]
REPL["lo"] = LO
D = "    s16 hdrlen;\n    s32 n;\n    s32 len;\n    s32 k;\n"
REPL["lo_nlast"] = LO + [(D, "    s16 hdrlen;\n    s32 len;\n    s32 k;\n    s32 n;\n")]
REPL["lo_nfirst"] = LO + [(D, "    s16 hdrlen;\n    s32 len;\n    s32 k;\n"), ("    ADXB adxb = sjd->adxb;\n    SJ sji = sjd->sji;\n    SjChunk rest;\n", "    s32 n;\n    ADXB adxb = sjd->adxb;\n    SJ sji = sjd->sji;\n    SjChunk rest;\n")]
NN = "    n = fn_803B666C(sjd);\n    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {\n"
REPL["lo_lenres"] = LO + [(NN, NN.replace("n = ", "len = ").replace("< n)", "< len)"))]
REPL["lo_hdr"] = LO + [(NN, NN.replace("n = ", "hdrlen = ").replace("< n)", "< hdrlen)"))]
REPL["lo_n0"] = LO + [("    if (sjd->f3c >= 0 && sjd->f40 >= sjd->f3c && sjd->f48 != NULL) {\n", "    n = 0;\n    if (sjd->f3c >= 0 && sjd->f40 >= sjd->f3c && sjd->f48 != NULL) {\n")]
LOPO = [(A, "#pragma opt_lifetimes off\n#pragma opt_propagation off\n" + A), (E, E + "#pragma opt_propagation reset\n#pragma opt_lifetimes reset\n")]
REPL["lp_lenres"] = LOPO + [(NN, NN.replace("n = ", "len = ").replace("< n)", "< len)"))]
REPL["lp_n0"] = LOPO + [("    if (sjd->f3c >= 0 && sjd->f40 >= sjd->f3c && sjd->f48 != NULL) {\n", "    n = 0;\n    if (sjd->f3c >= 0 && sjd->f40 >= sjd->f3c && sjd->f48 != NULL) {\n")]
REPL["lp_kres"] = LOPO + [(NN, NN.replace("n = ", "k = ").replace("< n)", "< k)"))]
