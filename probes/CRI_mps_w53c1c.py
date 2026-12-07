B = "    mps_InitHn(mps_work->hn, n);\n"
REPL = {
 "e1": [(B, "    if (n >= 0) {\n        mps_InitHn(mps_work->hn, n);\n    } else {\n        return;\n    }\n")],
 "e2": [(B, "    if (n > 0) {\n        mps_InitHn(mps_work->hn, n);\n    } else if (n == 0) {\n    } else {\n        return;\n    }\n")],
 "e3": [(B, "    if (mps_work != 0) {\n        mps_InitHn(mps_work->hn, n);\n    } else {\n        return;\n    }\n")],
 "e4": [(B, "    if (n > 0) {\n        mps_InitHn(mps_work->hn, n);\n    } else if (n <= 0) {\n    } else {\n        return;\n    }\n")],
 "e5": [(B, "    if (n <= 0) {\n    } else if (n > 0) {\n        mps_InitHn(mps_work->hn, n);\n    } else {\n        return;\n    }\n")],
 "e6": [(B, "    mps_InitHn(mps_work->hn, n);\n    for (;;) {\n        break;\n        return;\n    }\n")],
 "e7": [(B, "    if (1) {\n        mps_InitHn(mps_work->hn, n);\n    } else {\n        return;\n    }\n")],
}
SCORE = ["fn_803D4F90"]
