LOOP = "    mps_InitHn(mps_work->hn, n);\n"
CALLS = "    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n"
REPL = {
    "m1": [(LOOP, "    do {\n        mps_InitHn(mps_work->hn, n);\n    } while (0);\n")],
    "m2": [(CALLS, "    do {\n        fn_803D4870();\n        fn_803D4B20();\n    } while (0);\n    return 0;\n")],
    "m3": [(LOOP, "    mps_InitHn(mps_work->hn, n);\n    goto end;\nend:\n")],
    "m4": [(CALLS, "    switch (0) {\n    default:\n        fn_803D4870();\n        fn_803D4B20();\n    }\n    return 0;\n")],
    "m5": [(LOOP, "    for (i = 0; i < n; i++) {\n        mps_work->hn[i].stat = 1;\n        continue;\n    }\n")],
    "m6": [(CALLS, "    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n    return;\n")],
    "m7": [(LOOP, "    {\n        MpsHn *q = mps_work->hn;\n        for (i = 0; i < n; i++) {\n            q[i].stat = 1;\n        }\n        if (i < 0) {\n            return;\n        }\n    }\n")],
    "m8": [("static inline void mps_InitHn(MpsHn *hn, int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n}",
            "static inline void mps_InitHn(MpsHn *hn, int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n    return;\n}"),
           (LOOP, "    do {\n        mps_InitHn(mps_work->hn, n);\n    } while (0);\n")],
}
SCORE = ["fn_803D4F90"]
