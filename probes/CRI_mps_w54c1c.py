INL = """static inline void mps_InitHn(MpsHn *hn, int n) {
    int i;
    for (i = 0; i < n; i++) {
        hn[i].stat = 1;
    }
}"""
def body(b):
    return [(INL, "static inline void mps_InitHn(MpsHn *hn, int n) {\n    int i;\n" + b + "}")]
REPL = {
 "r1": body("    if (n <= 0) {\n        return;\n    }\n    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n"),
 "r2": body("    if (n > 0) {\n        for (i = 0; i < n; i++) {\n            hn[i].stat = 1;\n        }\n    } else {\n        return;\n    }\n"),
 "r3": body("    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n    if (i < n) {\n        return;\n    }\n"),
 "r4": body("    if (n > 0) {\n        i = 0;\n        do {\n            hn[i].stat = 1;\n        } while (++i < n);\n    } else {\n        return;\n    }\n"),
 "r5": body("    i = 0;\n    if (i < n) {\n        for (; i < n; i++) {\n            hn[i].stat = 1;\n        }\n    } else {\n        return;\n    }\n"),
}
SCORE = ["fn_803D4F90"]
