"""Wave 54 (C3): fn_803B6C6C, len as another web of n (retail gives both r28)."""
SCORE = ["fn_803B6C6C"]
A = "void fn_803B6C6C(AdxsjdObj *sjd) {\n"
LOOP = """                len = sjd->ck.len;
                if (len == 0) {
                    return;
                }
                for (k = 0; k < len; k++) {"""
WH = "            } while (k >= len);\n"
DL = "    s16 hdrlen;\n    s32 n;\n    s32 len;\n"
REPL = {
 "n": [(LOOP, LOOP.replace("len", "n").replace("sjd->ck.n", "sjd->ck.len")), (WH, WH.replace("len", "n")),
       (DL, "    s16 hdrlen;\n    s32 n;\n")],
}
for nm, prag in [("lo", "opt_lifetimes off"), ("po", "opt_propagation off"), ("cs", "opt_common_subs off"), ("li", "opt_loop_invariants off")]:
    REPL["n_" + nm] = REPL["n"] + [(A, "#pragma %s\n" % prag + A), ("    fn_803BA870(adxb);\n}\n", "    fn_803BA870(adxb);\n}\n#pragma %s reset\n" % prag.split()[0])]
NN = "    n = fn_803B666C(sjd);\n    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {\n"
DS = {"after_k": ("    s32 k;\n", "    s32 k;\n    s32 m;\n"),
      "before_n": ("    s16 hdrlen;\n    s32 n;\n", "    s16 hdrlen;\n    s32 m;\n    s32 n;\n"),
      "first": ("    ADXB adxb = sjd->adxb;\n    SJ sji = sjd->sji;\n    SjChunk rest;\n    s16 hdrlen;\n", "    s32 m;\n    ADXB adxb = sjd->adxb;\n    SJ sji = sjd->sji;\n    SjChunk rest;\n    s16 hdrlen;\n")}
for k, d in DS.items():
    REPL["m_" + k] = [d, (NN, NN.replace("n = ", "m = ").replace("< n)", "< m)"))]
REPL["len_res"] = [(NN, NN.replace("n = ", "len = ").replace("< n)", "< len)"))]
REPL["k_res"] = [(NN, NN.replace("n = ", "k = ").replace("< n)", "< k)"))]
PO = [(A, "#pragma opt_propagation off\n" + A), ("    fn_803BA870(adxb);\n}\n", "    fn_803BA870(adxb);\n}\n#pragma opt_propagation reset\n")]
for k in list(REPL):
    if k.startswith("m_") or k in ("len_res", "k_res"):
        REPL[k + "_po"] = REPL[k] + PO
REPL["base_po"] = PO
REPL["base_lopo"] = PO + [(A, "#pragma opt_lifetimes off\n" + A), ("    fn_803BA870(adxb);\n}\n", "    fn_803BA870(adxb);\n}\n#pragma opt_lifetimes reset\n")]
