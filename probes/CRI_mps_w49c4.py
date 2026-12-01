# Wave 49 (agent c4): fn_803D4F90's dead 'b; b' after the handle loop.
INL = """static inline void mps_InitHn(MpsHn *hn, int n) {
    int i;
    for (i = 0; i < n; i++) {
        hn[i].stat = 1;
    }
}
"""
CALL = "    mps_InitHn(mps_work->hn, n);\n    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n}\n"
INLI = INL.replace("static inline void", "static inline int").replace("    }\n}\n", "    }\n    return 0;\n}\n")
REPL = {
    "ret1": [(INL, INLI), (CALL, "    {\n        int ret = mps_InitHn(mps_work->hn, n);\n        if (ret != 0) {\n            return ret;\n        }\n    }\n    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n}\n")],
    "ret2": [(INL, INLI), (CALL, "    if (mps_InitHn(mps_work->hn, n) != 0) {\n        return;\n    }\n    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n}\n")],
    "sw1": [(CALL, "    switch (n) {\n    default:\n        mps_InitHn(mps_work->hn, n);\n        break;\n    }\n    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n}\n")],
    "ret3": [(INL, INLI), (CALL, "    if (mps_InitHn(mps_work->hn, n)) {\n        return 0;\n    }\n    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n}\n")],
    "ret4": [(INL, INL.replace("    }\n}\n", "    }\n    return;\n}\n")), (CALL, "    mps_InitHn(mps_work->hn, n);\n    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n}\n")],
    "goto1": [(CALL, "    mps_InitHn(mps_work->hn, n);\n    goto done;\n    return;\ndone:\n    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n}\n")],
    "goto2": [(CALL, "    mps_InitHn(mps_work->hn, n);\n    goto done;\n    return 0;\ndone:\n    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n}\n")],
}
SCORE = ["fn_803D4F90"]
