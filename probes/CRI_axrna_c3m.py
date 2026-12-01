SYMBOLS = {"fn_803CDC54": "void fn_803CDC54(AxrnaHn *hn, int vol) {"}
V = {}
V["vn_nest"] = """    int i;
    if (hn != 0) {
        vol = MIN(vol, 0);
        vol = MAX(vol, -999);
        if (vol != hn->vol) {
            hn->vol = vol;
            for (i = 0; i < hn->nch; i++) {
                fn_803CDB50();
                if (hn->vc[i] != 0) {
                    fn_8038A358(hn->vc[i], vol);
                }
                fn_803CDB30();
            }
        }
    }
"""
V["vn_nest2"] = """    int i;
    if (hn == 0) {
        return;
    }
    vol = MIN(vol, 0);
    vol = MAX(vol, -999);
    if (vol != hn->vol) {
        hn->vol = vol;
        for (i = 0; i < hn->nch; i++) {
            fn_803CDB50();
            if (hn->vc[i] != 0) {
                fn_8038A358(hn->vc[i], vol);
            }
            fn_803CDB30();
        }
    }
"""
V["vn_store_after"] = """    int i;
    if (hn == 0) {
        return;
    }
    vol = MIN(vol, 0);
    vol = MAX(vol, -999);
    if (vol == hn->vol) {
        return;
    }
    for (i = 0; i < hn->nch; i++) {
        fn_803CDB50();
        if (hn->vc[i] != 0) {
            fn_8038A358(hn->vc[i], vol);
        }
        fn_803CDB30();
    }
    hn->vol = vol;
"""
V["vn_two"] = """    int i;
    int v;
    if (hn == 0) {
        return;
    }
    v = MIN(vol, 0);
    vol = MAX(v, -999);
    if (vol == hn->vol) {
        return;
    }
    hn->vol = vol;
    for (i = 0; i < hn->nch; i++) {
        fn_803CDB50();
        if (hn->vc[i] != 0) {
            fn_8038A358(hn->vc[i], vol);
        }
        fn_803CDB30();
    }
"""
BODIES = {"fn_803CDC54": V}
XTRA = {"fn_803CDC54": """static int axrna_min(int a, int b) {
    return a < b ? a : b;
}

static int axrna_max(int a, int b) {
    return a > b ? a : b;
}

static int axrna_clamp(int v, int lo, int hi) {
    v = MIN(v, hi);
    return MAX(v, lo);
}

"""}
T = """    if (vol == hn->vol) {
        return;
    }
    hn->vol = vol;
    for (i = 0; i < hn->nch; i++) {
        fn_803CDB50();
        if (hn->vc[i] != 0) {
            fn_8038A358(hn->vc[i], vol);
        }
        fn_803CDB30();
    }
"""
H = "    int i;\n    if (hn == 0) {\n        return;\n    }\n"
V2 = {}
V2["mm_nested"] = H + "    vol = axrna_max(axrna_min(vol, 0), -999);\n" + T
V2["mm_two"] = H + "    vol = axrna_min(vol, 0);\n    vol = axrna_max(vol, -999);\n" + T
V2["clamp"] = H + "    vol = axrna_clamp(vol, -999, 0);\n" + T
V2["mm_maxonly"] = H + "    vol = MIN(vol, 0);\n    vol = axrna_max(vol, -999);\n" + T
BODIES = {"fn_803CDC54": V2}
V3 = {}
H2 = "    int i;\n    if (hn == 0) {\n        return;\n    }\n    vol = MIN(vol, 0);\n    vol = MAX(vol, -999);\n    if (vol == hn->vol) {\n        return;\n    }\n    hn->vol = vol;\n"
BODY = "        fn_803CDB50();\n        if (hn->vc[i] != 0) {\n            fn_8038A358(hn->vc[i], vol);\n        }\n        fn_803CDB30();\n"
V3["w_while"] = H2 + "    i = 0;\n    while (i < hn->nch) {\n" + BODY + "        i++;\n    }\n"
V3["w_pre"] = H2 + "    for (i = 0; i < hn->nch; ++i) {\n" + BODY + "    }\n"
V3["w_vcloc"] = H2 + "    for (i = 0; i < hn->nch; i++) {\n        void *vc;\n        fn_803CDB50();\n        vc = hn->vc[i];\n        if (vc != 0) {\n            fn_8038A358(vc, vol);\n        }\n        fn_803CDB30();\n    }\n"
V3["w_novar_store"] = "    int i;\n    if (hn == 0) {\n        return;\n    }\n    vol = MIN(vol, 0);\n    vol = MAX(vol, -999);\n    if (hn->vol == vol) {\n        return;\n    }\n    hn->vol = vol;\n    for (i = 0; i < hn->nch; i++) {\n" + BODY + "    }\n"
BODIES = {"fn_803CDC54": V3}
