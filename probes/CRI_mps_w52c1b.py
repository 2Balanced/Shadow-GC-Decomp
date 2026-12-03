B = "    mps_InitHn(mps_work->hn, n);\n"
L = "    hn = mps_work->hn;\n    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n"
REPL = {}
for k, chk in (("a", "    if (i < n) {\n        return;\n    }\n"), ("b", "    if (i < n) {\n        return 0;\n    }\n"),
               ("c", "    if (i != n) {\n        return;\n    }\n"), ("d", "    if (i < n) {\n        return -1;\n    }\n"),
               ("e", "    if (i < n) {\n        return i;\n    }\n"), ("f", "    if (i >= n) {\n        goto ok;\n    }\n    return;\nok:\n")):
    REPL[k] = [(B, L + chk)]
SCORE = ["fn_803D4F90"]
