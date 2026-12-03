B = "    mps_InitHn(mps_work->hn, n);\n"
REPL = {}
for k, c in (("le0", "    if (n <= 0) {\n        return 0;\n    }\n"), ("le", "    if (n <= 0) {\n        return;\n    }\n"),
             ("lt1", "    if (n < 1) {\n        return -1;\n    }\n"), ("wz", "    if (mps_work->count <= 0) {\n        return 0;\n    }\n"),
             ("cnt", "    if (mps_work->count != n) {\n        return;\n    }\n")):
    REPL[k] = [(B, B + c)]
SCORE = ["fn_803D4F90"]
