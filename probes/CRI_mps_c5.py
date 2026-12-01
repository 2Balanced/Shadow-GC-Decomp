FN = """int fn_803D4F90(int n, MpsWork *work) {
    MpsHn *hn;
    int i;
"""
BODY = """    mps_ResetErr(mps_work);
    mps_work->count = n;
    hn = mps_work->hn;
    for (i = 0; i < n; i++) {
        hn[i].stat = 1;
    }
"""
INL1 = """static inline void mps_InitHn(MpsHn *hn, int n) {
    int i;
    for (i = 0; i < n; i++) {
        hn[i].stat = 1;
    }
}

"""
INL2 = """static inline void mps_InitHn(MpsWork *work, int n) {
    int i;
    MpsHn *hn;
    work->count = n;
    hn = work->hn;
    for (i = 0; i < n; i++) {
        hn[i].stat = 1;
    }
}

"""
INL3 = """static inline void mps_InitHn(MpsWork *work, int n) {
    int i;
    MpsHn *hn;
    mps_ResetErr(work);
    work->count = n;
    hn = work->hn;
    for (i = 0; i < n; i++) {
        hn[i].stat = 1;
    }
}

"""
INL4 = """static inline void mps_InitHn(int n) {
    int i;
    for (i = 0; i < n; i++) {
        mps_work->hn[i].stat = 1;
    }
}

"""
REPL = {
    "x1": [(BODY, "    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    mps_InitHn(mps_work->hn, n);\n"), (FN, INL1 + FN)],
    "x1b": [(BODY, "    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    hn = mps_work->hn;\n    mps_InitHn(hn, n);\n"), (FN, INL1 + FN)],
    "x2": [(BODY, "    mps_ResetErr(mps_work);\n    mps_InitHn(mps_work, n);\n"), (FN, INL2 + FN)],
    "x3": [(BODY, "    mps_InitHn(mps_work, n);\n"), (FN, INL3 + FN)],
    "x4": [(BODY, "    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    mps_InitHn(n);\n"), (FN, INL4 + FN)],
}
SCORE = ["fn_803D4F90"]
X1 = (BODY, "    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    mps_InitHn(mps_work->hn, n);\n")
TAIL = "    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n}"
REPL.update({
    "x5": [X1, (FN, INL1.replace("    }\n}\n", "    }\n    return;\n}\n") + FN)],
    "x6": [X1, (FN, INL1.replace("    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n", "    i = 0;\n    while (i < n) {\n        hn[i].stat = 1;\n        i++;\n    }\n") + FN)],
    "x7": [(BODY + TAIL, "    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    return mps_InitHn(mps_work->hn, n);\n}"),
           (FN, INL1.replace("static inline void", "static inline int").replace("    }\n}\n", "    }\n" + TAIL[:-2].replace("    return 0;", "    return 0;\n}")[:-1] + "\n") + FN)],
    "x8": [X1, (FN, INL1.replace("    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n", "    for (i = 0; i < n; i++) {\n        hn->stat = 1;\n        hn++;\n    }\n") + FN)],
})
INL7 = """static inline int mps_InitHn(MpsHn *hn, int n) {
    int i;
    for (i = 0; i < n; i++) {
        hn[i].stat = 1;
    }
    fn_803D4870();
    fn_803D4B20();
    return 0;
}

"""
INL9 = INL7.replace("static inline int", "static inline void").replace("    return 0;\n", "")
REPL.update({
    "x7": [(BODY + TAIL, "    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    return mps_InitHn(mps_work->hn, n);\n}"), (FN, INL7 + FN)],
    "x9": [(BODY + TAIL, "    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    mps_InitHn(mps_work->hn, n);\n    return 0;\n}"), (FN, INL9 + FN)],
    "x10": [(BODY, "    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    mps_InitHn(mps_work->hn, n);\n"), (FN, INL1.replace("static inline void", "static inline int").replace("    }\n}\n", "    }\n    return 0;\n}\n") + FN)],
})
LOOP = "    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n"
def inl(loop, extra_rep=None):
    return INL1.replace(LOOP, loop)
REPL.update({
    "y1": [X1, (FN, inl("    if (n > 0) {\n        i = 0;\n        do {\n            hn[i].stat = 1;\n            i++;\n        } while (i < n);\n    }\n") + FN)],
    "y2": [X1, (FN, inl("    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n        continue;\n    }\n") + FN)],
    "y3": [X1, (FN, inl("    for (i = 0; ; i++) {\n        if (i >= n) {\n            return;\n        }\n        hn[i].stat = 1;\n    }\n") + FN)],
    "y4": [X1, (FN, inl("    for (i = 0; ; i++) {\n        if (i >= n) {\n            break;\n        }\n        hn[i].stat = 1;\n    }\n") + FN)],
    "y5": [X1, (FN, inl("    for (i = 0; i < n; i++) {\n        hn[i].stat = 1;\n    }\n    return;\n") + FN)],
    "y6": [(BODY + TAIL, "    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    if (mps_InitHn(mps_work->hn, n) != 0) {\n        return -1;\n    }\n    fn_803D4870();\n    fn_803D4B20();\n    return 0;\n}"), (FN, INL1.replace("static inline void", "static inline int").replace("    }\n}\n", "    }\n    return 0;\n}\n") + FN)],
})
REPL.update({
    "z1": [(BODY, "    i = 0;\n    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    hn = mps_work->hn;\n    for (; i < n; i++) {\n        hn[i].stat = 1;\n    }\n")],
    "z2": [(BODY, "    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    hn = mps_work->hn;\n    i = 0;\n    while (i < n) {\n        hn[i].stat = 1;\n        i++;\n    }\n")],
    "z3": [(BODY, "    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    for (i = 0; i < n; i++) {\n        mps_work->hn[i].stat = 1;\n    }\n")],
    "z4": [(BODY, "    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    hn = mps_work->hn;\n    for (i = 0; i < mps_work->count; i++) {\n        hn[i].stat = 1;\n    }\n")],
    "z5": [(BODY, "    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    hn = mps_work->hn;\n    for (i = 0; i < n; i++) {\n        hn->stat = 1;\n        hn++;\n    }\n")],
})
W2 = """static inline int mps_InitWork(int n, MpsWork *work) {
    mps_work = work;
    fn_804022CC(work, 0, (sizeof(MpsWork) + (n - 1) * sizeof(MpsHn)) / 4);
    mps_ResetErr(mps_work);
    mps_work->count = n;
    mps_InitHn(mps_work->hn, n);
    fn_803D4870();
    fn_803D4B20();
    return 0;
}

"""
OLDB = """    mps_work = work;
    fn_804022CC(work, 0, (sizeof(MpsWork) + (n - 1) * sizeof(MpsHn)) / 4);
""" + BODY + TAIL
REPL.update({
    "w2": [(OLDB, "    return mps_InitWork(n, work);\n}"), (FN, INL1 + W2 + FN)],
    "w3": [(OLDB, "    mps_InitWork(n, work);\n    return 0;\n}"), (FN, INL1 + W2 + FN)],
    "w4": [(OLDB, OLDB.replace(BODY, "    mps_ResetErr(mps_work);\n    mps_work->count = n;\n    mps_InitHn(mps_work->hn, n);\n").replace("    return 0;\n}", "    return 0;\n    return 0;\n}")), (FN, INL1 + FN)],
})
