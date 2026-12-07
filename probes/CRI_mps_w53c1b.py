INL = "static inline void mps_InitHn(MpsHn *hn, int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n}\n"
B = "    mps_InitHn(mps_work->hn, n);\n"
def inl(ret, pre=""):
    return "static inline int mps_InitHn(MpsHn *hn, int n) {\n    int i;\n%s    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n    return %s;\n}\n" % (pre, ret)
REPL = {}
for rk, r in (("0", "0"), ("1", "1")):
    for ck, c in (("eq", "    if (mps_InitHn(mps_work->hn, n) == 0) {\n        return;\n    }\n"),
                  ("ne", "    if (mps_InitHn(mps_work->hn, n) != 0) {\n        return;\n    }\n"),
                  ("eq0", "    if (mps_InitHn(mps_work->hn, n) == 0) {\n        return 0;\n    }\n"),
                  ("ne0", "    if (mps_InitHn(mps_work->hn, n) != 0) {\n        return 0;\n    }\n"),
                  ("ee", "    if (mps_InitHn(mps_work->hn, n) == 0) {\n    } else {\n        return;\n    }\n"),
                  ("ne2", "    if (mps_InitHn(mps_work->hn, n) != 0) {\n    } else {\n        return;\n    }\n")):
        REPL["r" + rk + ck] = [(INL, inl(r)), (B, c)]
SCORE = ["fn_803D4F90"]
