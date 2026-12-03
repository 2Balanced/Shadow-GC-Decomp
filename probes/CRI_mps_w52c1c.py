INL = "static inline void mps_InitHn(MpsHn *hn, int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n}\n"
INL2 = "static inline int mps_InitHn(MpsHn *hn, int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n    return i;\n}\n"
B = "    mps_InitHn(mps_work->hn, n);\n"
REPL = {}
for k, call in (("lt", "    if (mps_InitHn(mps_work->hn, n) < n) {\n        return;\n    }\n"),
                ("ne", "    if (mps_InitHn(mps_work->hn, n) != n) {\n        return;\n    }\n"),
                ("lt0", "    if (mps_InitHn(mps_work->hn, n) < n) {\n        return 0;\n    }\n"),
                ("ltm", "    if (mps_InitHn(mps_work->hn, n) < n) {\n        return -1;\n    }\n"),
                ("var", "    i = mps_InitHn(mps_work->hn, n);\n    if (i < n) {\n        return;\n    }\n")):
    REPL[k] = [(INL, INL2), (B, call)]
REPL["inl_ret"] = [(INL, "static inline void mps_InitHn(MpsHn *hn, int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n    if (i < n) {\n        return;\n    }\n}\n")]
SCORE = ["fn_803D4F90"]
