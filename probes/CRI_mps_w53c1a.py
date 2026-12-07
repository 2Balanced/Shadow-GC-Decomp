OLD = """    mps_InitHn(mps_work->hn, n);
    fn_803D4870();
    fn_803D4B20();
    return 0;
}"""
HN = "    hn = mps_work->hn;\n"
REPL = {
    "s1": [(OLD, HN + "    for (i = 0; ; i++) {\n        if (i >= n) {\n            fn_803D4870();\n            fn_803D4B20();\n            return 0;\n        }\n        hn[i].stat = 1;\n    }\n}")],
    "s2": [(OLD, HN + "    i = 0;\n    while (1) {\n        if (i < n) {\n            hn[i].stat = 1;\n            i++;\n            continue;\n        }\n        fn_803D4870();\n        fn_803D4B20();\n        return 0;\n    }\n}")],
    "s3": [(OLD, HN + "    for (i = 0; ; i++) {\n        if (i >= n) {\n            break;\n        }\n        hn[i].stat = 1;\n    }\n    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n}")],
    "s4": [(OLD, HN + "    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n    if (i >= n) {\n        fn_803D4870();\n        fn_803D4B20();\n        return 0;\n    }\n}")],
    "s5": [(OLD, HN + "    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n    if (i == n) {\n        fn_803D4870();\n        fn_803D4B20();\n        return 0;\n    }\n}")],
    "s6": [(OLD, HN + "    i = 0;\n    loop:\n    if (i < n) {\n        hn[i].stat = 1;\n        i++;\n        goto loop;\n    }\n    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n}")],
}
SCORE = ["fn_803D4F90"]
