LOOP = "    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n"
REPL = {
    "b1": [(LOOP, "    for (i = 0; i < n; i++) {\n        (hn + i)->stat = 1;\n    }\n")],
    "b2": [(LOOP, "    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n    return;\n")],
    "b3": [(LOOP, "    if (n <= 0) {\n        return;\n    }\n    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n")],
    "b4": [(LOOP, "    for (i = 0; i < n; i++) {\n        if (1) {\n            hn[i].stat = 1;\n        }\n    }\n")],
    "b5": [(LOOP, "    for (i = 0; i < n; i++) {\n        MpsHn *h = &hn[i];\n        h->stat = 1;\n    }\n")],
    "b6": [(LOOP, "    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n    if (i < 0) {\n        return;\n    }\n")],
    "b7": [("    mps_InitHn(mps_work->hn, n);\n    fn_803D4870();", "    mps_InitHn(mps_work->hn, n);\n    if (n < 0) {\n        return 0;\n    }\n    fn_803D4870();")],
    "b8": [("    mps_InitHn(mps_work->hn, n);\n    fn_803D4870();", "    mps_InitHn(mps_work->hn, n);\n    if (mps_work == 0) {\n        return 0;\n    }\n    fn_803D4870();")],
}
SCORE = ["fn_803D4F90"]
