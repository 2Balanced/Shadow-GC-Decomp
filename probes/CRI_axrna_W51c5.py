"""Wave 51 (C5): fn_803CDEC0's DMA wait loops reload the flag (volatile)."""
SCORE = ["fn_803CDEC0", "fn_803CDC54", "fn_803CE78C", "fn_803CEA60"]
NL = chr(10)
REPL = {
 "base": [],
 "vcast": [("        while (hn->dma_data[i] != 0) {", "        while (*(volatile int *)&hn->dma_data[i] != 0) {"), ("        while (hn->dma_flash[i] != 0) {", "        while (*(volatile int *)&hn->dma_flash[i] != 0) {")],
 "vfield": [("    int dma_data[2];        /* 0x60 */", "    volatile int dma_data[2]; /* 0x60 */")],
}
SCORE = ["fn_803CDC54"]
H0 = "static void axrna_vol_all(AxrnaHn *hn, int vol) {" + NL + "    int i;" + NL
REPL.update({
 "swap": [(H0, "static void axrna_vol_all(int vol, AxrnaHn *hn) {" + NL + "    int i;" + NL), ("    axrna_vol_all(hn, vol);", "    axrna_vol_all(vol, hn);")],
 "hcopy": [(H0, "static void axrna_vol_all(AxrnaHn *hn0, int vol) {" + NL + "    AxrnaHn *hn = hn0;" + NL + "    int i;" + NL)],
 "hcopy2": [(H0, "static void axrna_vol_all(AxrnaHn *hn0, int vol) {" + NL + "    int i;" + NL + "    AxrnaHn *hn = hn0;" + NL)],
 "vcopy": [(H0, "static void axrna_vol_all(AxrnaHn *hn, int vol0) {" + NL + "    int vol = vol0;" + NL + "    int i;" + NL)],
 "vcopy2": [(H0, "static void axrna_vol_all(AxrnaHn *hn, int vol0) {" + NL + "    int i;" + NL + "    int vol = vol0;" + NL)],
 "uns": [(H0, "static void axrna_vol_all(AxrnaHn *hn, int vol) {" + NL + "    unsigned int i;" + NL)],
 "ptr": [(H0 + "    for (i = 0; i < hn->nch; i++) {" + NL + "        fn_803CDB50();" + NL + "        if (hn->vc[i] != 0) {" + NL + "            fn_8038A358(hn->vc[i], vol);", "static void axrna_vol_all(AxrnaHn *hn, int vol) {" + NL + "    int i;" + NL + "    void **vc = (void **)hn->vc;" + NL + "    for (i = 0; i < hn->nch; i++, vc++) {" + NL + "        fn_803CDB50();" + NL + "        if (*vc != 0) {" + NL + "            fn_8038A358(*vc, vol);")],
})
CALL = "    hn->vol = vol;" + NL + "    axrna_vol_all(hn, vol);" + NL
LOOP = "    for (i = 0; i < hn->nch; i++) {" + NL + "        fn_803CDB50();" + NL + "        if (hn->vc[i] != 0) {" + NL + "            fn_8038A358(hn->vc[i], vol);" + NL + "        }" + NL + "        fn_803CDB30();" + NL + "    }" + NL
FH = "void fn_803CDC54(AxrnaHn *hn, int vol) {" + NL
REPL.update({
 "inplace": [(FH, FH + "    int i;" + NL), (CALL, "    hn->vol = vol;" + NL + LOOP)],
 "inplace_v": [(FH, FH + "    int i;" + NL), ("    vol = MIN(vol, 0);" + NL + "    vol = MAX(vol, -999);" + NL, "    vol = MIN(vol, 0);" + NL + "    vol = MAX(vol, -999);" + NL), (CALL, "    hn->vol = vol;" + NL + LOOP)],
 "inplace_hv": [(FH, FH + "    int i;" + NL), (CALL, "    hn->vol = vol;" + NL + LOOP.replace("fn_8038A358(hn->vc[i], vol)", "fn_8038A358(hn->vc[i], hn->vol)"))],
})
CL = "    vol = MIN(vol, 0);" + NL + "    vol = MAX(vol, -999);" + NL + "    if (vol == hn->vol) {" + NL + "        return;" + NL + "    }" + NL + CALL
CL2 = "    v = MIN(vol, 0);" + NL + "    v = MAX(v, -999);" + NL + "    if (v == hn->vol) {" + NL + "        return;" + NL + "    }" + NL + "    hn->vol = v;" + NL + LOOP.replace("vol)", "v)")
REPL.update({
 "vi": [(FH, FH + "    int v;" + NL + "    int i;" + NL), (CL, CL2)],
 "iv": [(FH, FH + "    int i;" + NL + "    int v;" + NL), (CL, CL2)],
})
SCORE = ["fn_803CE78C"]
W1 = ("            for (j = 0; j < 200; j++) {" + NL + "                if (hn->dma_data[i] == 0) {" + NL + "                    break;" + NL + "                }" + NL + "                axrna_wait(100000);" + NL + "            }" + NL)
W2 = W1.replace("dma_data", "dma_flash")
D = "void fn_803CE78C(AxrnaHn *hn, int sw) {" + NL + "    int i;" + NL + "    int j;" + NL
def mk(init1, init2, body, decl="    int k;"):
    return [(D, D + decl + NL), (W1, W1.replace("            for (j = 0; j < 200; j++) {", init1).replace("                axrna_wait(100000);", body)), (W2, W2.replace("            for (j = 0; j < 200; j++) {", init2).replace("                axrna_wait(100000);", body))]
B1 = "                for (; k < 100000; k++) {" + NL + "                }"
REPL.update({
 "kA": mk("            for (j = 0, k = 0; j < 200; j++) {", "            for (j = 0, k = 0; j < 200; j++) {", B1),
 "kB": mk("            k = 0;" + NL + "            for (j = 0; j < 200; j++) {", "            j = 0;" + NL + "            k = j;" + NL + "            for (; j < 200; j++) {", B1),
 "kC": mk("            for (k = j = 0; j < 200; j++) {", "            for (k = j = 0; j < 200; j++) {", B1),
 "kD": mk("            for (j = k = 0; j < 200; j++) {", "            for (j = k = 0; j < 200; j++) {", B1),
 "kE": mk("            for (j = 0, k = 0; j < 200; j++) {", "            for (k = j = 0; j < 200; j++) {", B1),
})
REPL.update({
 "blk": mk("            for (j = 0; j < 200; j++) {", "            for (j = 0; j < 200; j++) {", "                {" + NL + "                    int k;" + NL + "                    for (k = 0; k < 100000; k++) {" + NL + "                    }" + NL + "                }", decl=""),
 "fk": mk("            for (j = 0; j < 200; j++) {", "            for (j = 0; j < 200; j++) {", "                for (k = 0; k < 100000; k++) {" + NL + "                }"),
 "fkn": [(D, D + "    int k;" + NL + "    int n = 100000;" + NL)] + mk("            for (j = 0; j < 200; j++) {", "            for (j = 0; j < 200; j++) {", "                for (k = 0; k < n; k++) {" + NL + "                }", decl="")[1:],
 "wk": mk("            for (j = 0; j < 200; j++) {", "            for (j = 0; j < 200; j++) {", "                k = 0;" + NL + "                while (k < 100000) {" + NL + "                    k++;" + NL + "                }"),
})
FF = "void fn_803CE78C(AxrnaHn *hn, int sw) {"
GG = "/* Destroy. */"
for k0 in ["base", "blk", "fk"]:
    for prag in ["opt_propagation off", "opt_loop_invariants off", "opt_strength_reduction off", "opt_lifetimes off"]:
        nm = prag.split()[0]
        REPL[k0 + "_" + nm] = (REPL[k0] if k0 != "base" else []) + [(FF, "#pragma " + prag + NL + FF), (GG, "#pragma " + nm + " reset" + NL + GG)]
