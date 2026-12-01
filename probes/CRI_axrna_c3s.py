SYMBOLS = {"fn_803CDC54": "void fn_803CDC54(AxrnaHn *hn, int vol) {"}
XTRA = {"fn_803CDC54": """static int axrna_min(int a, int b) {
    return a < b ? a : b;
}

static int axrna_max(int a, int b) {
    return a > b ? a : b;
}

"""}
LOOPV = "    for (i = 0; i < hn->nch; i++) {\n        fn_803CDB50();\n        if (hn->vc[i] != 0) {\n            fn_8038A358(hn->vc[i], v);\n        }\n        fn_803CDB30();\n    }\n"
H = "    if (hn == 0) {\n        return;\n    }\n"
CMPV = "    if (v == hn->vol) {\n        return;\n    }\n    hn->vol = v;\n"
V = {}
V["s1"] = "    int v;\n    int i;\n" + H + "    v = axrna_max(axrna_min(vol, 0), -999);\n" + CMPV + LOOPV
V["s2"] = "    int i;\n    int v;\n" + H + "    v = axrna_max(axrna_min(vol, 0), -999);\n" + CMPV + LOOPV
V["s3"] = "    int v;\n    int i;\n" + H + "    v = MAX(axrna_min(vol, 0), -999);\n" + CMPV + LOOPV
V["s4"] = "    int v;\n    int i;\n" + H + "    v = axrna_max(MIN(vol, 0), -999);\n" + CMPV + LOOPV
V["s5"] = "    int i;\n" + H + "    vol = axrna_max(axrna_min(vol, 0), -999);\n" + CMPV.replace("v", "vol").replace("hn->vol", "hn->vol") + LOOPV.replace(", v)", ", vol)")
BODIES = {"fn_803CDC54": V}
