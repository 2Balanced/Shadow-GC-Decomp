INL = "static inline void mps_InitHn(MpsHn *hn, int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n}\n"
B = "    mps_InitHn(mps_work->hn, n);\n"
def inl(t, ret, extra=""):
    return "static inline int mps_InitHn(MpsHn *hn, %s n) {\n    int i;\n%s    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n    return %s;\n}\n" % (t, extra, ret)
REPL = {}
for tk, t in (("i", "int"), ("u", "unsigned int"), ("l", "long")):
    for rk, r in (("n", "n"), ("i", "i")):
        for ck, c in (("ne", "    if (mps_InitHn(mps_work->hn, n) != n) {\n        return;\n    }\n"),
                      ("ne0", "    if (mps_InitHn(mps_work->hn, n) != n) {\n        return 0;\n    }\n")):
            REPL[tk + rk + ck] = [(INL, inl(t, r)), (B, c)]
    REPL[tk + "w"] = [(INL, inl(t, "n", "    n = n;\n")), (B, "    if (mps_InitHn(mps_work->hn, n) != n) {\n        return;\n    }\n")]
SCORE = ["fn_803D4F90"]
