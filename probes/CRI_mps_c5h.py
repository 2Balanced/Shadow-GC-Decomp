INL = """static inline void mps_InitHn(MpsHn *hn, int n) {
    int i;
    for (i = 0; i < n; i++) {
        hn[i].stat = 1;
    }
}
"""
def body(b, ret="void"):
    return [(INL, INL.replace("        hn[i].stat = 1;\n", b).replace("static inline void", "static inline " + ret))]
REPL = {
    "d1": body("        hn[i].stat = 1;\n        if (hn[i].stat != 1) {\n            return;\n        }\n"),
    "d2": body("        hn[i].stat = 1;\n        if (hn[i].stat != 1) {\n            break;\n        }\n"),
    "d3": [(INL, INL.replace("        hn[i].stat = 1;\n    }\n}\n", "        hn[i].stat = 1;\n    }\n    return 0;\n}\n").replace("static inline void", "static inline int").replace("        hn[i].stat = 1;\n", "        hn[i].stat = 1;\n        if (hn[i].stat != 1) {\n            return -1;\n        }\n"))],
    "d4": [(INL, INL.replace("        hn[i].stat = 1;\n    }\n}\n", "        hn[i].stat = 1;\n    }\n    return 0;\n}\n").replace("static inline void", "static inline int").replace("        hn[i].stat = 1;\n", "        hn[i].stat = 1;\n        if (hn[i].stat != 1) {\n            return -1;\n        }\n")),
           ("    mps_InitHn(mps_work->hn, n);\n    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n", "    if (mps_InitHn(mps_work->hn, n) != 0) {\n        return -1;\n    }\n    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n")],
}
SCORE = ["fn_803D4F90"]
