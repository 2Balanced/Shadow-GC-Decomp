INL = """static inline void mps_InitHn(MpsHn *hn, int n) {
    int i;
    for (i = 0; i < n; i++) {
        hn[i].stat = 1;
    }
}
"""
CALL = "    mps_InitHn(mps_work->hn, n);\n"
def v(inl, call):
    return [(INL, inl), (CALL, call)]
REPL = {
    "f1": v("""static inline void mps_InitHn(MpsWork *work) {
    int i;
    for (i = 0; i < work->count; i++) {
        work->hn[i].stat = 1;
    }
}
""", "    mps_InitHn(mps_work);\n"),
    "f2": v("""static inline void mps_InitHn(MpsWork *work) {
    int i;
    MpsHn *hn = work->hn;
    for (i = 0; i < work->count; i++) {
        hn[i].stat = 1;
    }
}
""", "    mps_InitHn(mps_work);\n"),
    "f3": v("""static inline void mps_InitHn(MpsHn *hn, int n) {
    int i = 0;
    if (n > 0) {
        do {
            hn[i].stat = 1;
        } while (++i < n);
    }
}
""", CALL),
    "f4": v("""static inline void mps_InitHn(MpsHn *hn, int n) {
    int i;
    for (i = 0; i < n; i++) {
        hn[i].stat = 1;
    }
    if (i < n) {
        return;
    }
}
""", CALL),
    "f5": v("""static inline void mps_InitHn(MpsHn *hn, int n) {
    int i;
    i = 0;
    while (i < n) {
        hn[i++].stat = 1;
    }
}
""", CALL),
    "f6": v("""static inline void mps_InitHn(MpsHn *hn, int n) {
    int i;
    for (i = 0; i < n; i++) {
        hn[i].stat = 1;
    }
}
""", "    hn = mps_work->hn;\n    mps_InitHn(hn, mps_work->count);\n"),
    "f7": v("""static inline void mps_InitHn(MpsWork *work, int n) {
    int i;
    for (i = 0; i < n; i++) {
        work->hn[i].stat = 1;
    }
}
""", "    mps_InitHn(mps_work, n);\n"),
}
SCORE = ["fn_803D4F90"]
