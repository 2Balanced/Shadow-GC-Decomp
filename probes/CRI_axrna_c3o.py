SYMBOLS = {"fn_803CDC54": "void fn_803CDC54(AxrnaHn *hn, int vol) {"}
XTRA = {"fn_803CDC54": """static void axrna_vol_all(AxrnaHn *hn, int vol) {
    int i;
    for (i = 0; i < hn->nch; i++) {
        fn_803CDB50();
        if (hn->vc[i] != 0) {
            fn_8038A358(hn->vc[i], vol);
        }
        fn_803CDB30();
    }
}

static void axrna_vol_all2(int vol, AxrnaHn *hn) {
    int i;
    for (i = 0; i < hn->nch; i++) {
        fn_803CDB50();
        if (hn->vc[i] != 0) {
            fn_8038A358(hn->vc[i], vol);
        }
        fn_803CDB30();
    }
}

static int axrna_lim_vol(int vol) {
    vol = MIN(vol, 0);
    vol = MAX(vol, -999);
    return vol;
}

static void axrna_vc_vol(void *vc, int vol) {
    fn_803CDB50();
    if (vc != 0) {
        fn_8038A358(vc, vol);
    }
    fn_803CDB30();
}

"""}
H = "    if (hn == 0) {\n        return;\n    }\n"
CL = "    vol = MIN(vol, 0);\n    vol = MAX(vol, -999);\n"
CMP = "    if (vol == hn->vol) {\n        return;\n    }\n    hn->vol = vol;\n"
LOOP = "    for (i = 0; i < hn->nch; i++) {\n        fn_803CDB50();\n        if (hn->vc[i] != 0) {\n            fn_8038A358(hn->vc[i], vol);\n        }\n        fn_803CDB30();\n    }\n"
V = {}
V["A"] = H + CL + CMP + "    axrna_vol_all(hn, vol);\n"
V["A2"] = H + CL + CMP + "    axrna_vol_all2(vol, hn);\n"
V["B"] = "    int i;\n" + H + "    vol = axrna_lim_vol(vol);\n" + CMP + LOOP
V["C"] = "    int i;\n" + H + CL + CMP + "    for (i = 0; i < hn->nch; i++) {\n        axrna_vc_vol(hn->vc[i], vol);\n    }\n"
V["D"] = H + "    vol = axrna_lim_vol(vol);\n" + CMP + "    axrna_vol_all(hn, vol);\n"
BODIES = {"fn_803CDC54": V}
XTRA["fn_803CDC54"] += """static void axrna_vol1(AxrnaHn *hn, int ch, int vol) {
    fn_803CDB50();
    if (hn->vc[ch] != 0) {
        fn_8038A358(hn->vc[ch], vol);
    }
    fn_803CDB30();
}

static void axrna_vol_loop(AxrnaHn *hn, int vol) {
    int i;
    for (i = 0; i < hn->nch; i++) {
        axrna_vol1(hn, i, vol);
    }
}

"""
V2 = {}
V2["E"] = "    int i;\n" + H + CL + CMP + "    for (i = 0; i < hn->nch; i++) {\n        axrna_vol1(hn, i, vol);\n    }\n"
V2["F"] = H + CL + CMP + "    axrna_vol_loop(hn, vol);\n"
V2["G"] = "    int i;\n" + H + "    vol = axrna_lim_vol(vol);\n" + CMP + "    for (i = 0; i < hn->nch; i++) {\n        axrna_vol1(hn, i, vol);\n    }\n"
BODIES = {"fn_803CDC54": V2}
