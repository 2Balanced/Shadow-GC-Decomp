B = "    mps_InitHn(mps_work->hn, n);\n"
H = "    hn = mps_work->hn;\n"
loops = {
 "for": "    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n",
 "brk": "    for (i = 0; ; i++) {\n        if (i >= n) {\n            break;\n        }\n        hn[i].stat = 1;\n    }\n",
 "whl": "    i = 0;\n    while (i < n) {\n        hn[i].stat = 1;\n        i++;\n    }\n",
}
chks = {
 "lt0": "    if (i < n) {\n        return 0;\n    }\n",
 "ne0": "    if (i != n) {\n        return 0;\n    }\n",
 "ge": "    if (i >= n) {\n        fn_803D4870();\n        fn_803D4B20();\n        return 0;\n    }\n    return 0;\n}\n",
}
REPL = {}
for lk, l in loops.items():
    for ck, c in chks.items():
        if ck == "ge":
            REPL[lk + ck] = [(B + "    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n}\n", H + l + c)]
        else:
            REPL[lk + ck] = [(B, H + l + c)]
SCORE = ["fn_803D4F90"]
