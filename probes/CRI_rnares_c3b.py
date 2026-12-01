SYMBOLS = {"fn_803CF3D8": "AxrnaRes *fn_803CF3D8(void) {"}
H = """
    for (i = 0; i < AXRNA_MAX_RES; i++) {
        if (axrna_res[i].used == 0) {
            break;
        }
    }
    if (i == AXRNA_MAX_RES) {
        fn_803CDAC4("E1070313:Not enough RNARES handle.\\n");
        return 0;
    }
"""
B = {}
B["resvar"] = "    int i;\n    AxrnaRes *res;" + H + "    res = &axrna_res[i];\n    res->used = 1;\n    return res;"
B["resvar2"] = "    AxrnaRes *res;\n    int i;" + H + "    res = &axrna_res[i];\n    res->used = 1;\n    return res;"
B["resvar3"] = "    int i;\n    AxrnaRes *res;" + H + "    res = axrna_res + i;\n    res->used = 1;\n    return res;"
BODIES = {"fn_803CF3D8": B}
