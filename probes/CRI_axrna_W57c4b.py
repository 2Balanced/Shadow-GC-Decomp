# Wave 57 (C4): fn_803CE78C's last row, the wait counters as the caller's declared locals (so the
# first retry's counter is not a compiler temporary and its wait's zero keeps its own li, and j,
# declared first, is coloured before k): the off branch's inline takes j and k by pointer.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
DECL = "static inline void axrna_tr_off(AxrnaHn *hn) {\n    int j;\n    int m;\n"
assert SRC.count(DECL) == 1
CALL = "        axrna_tr_off(hn);\n"
FDECL = "    AxrnaHn *h32;\n    int i;\n    if (hn == 0) {\n"
J2 = ("        for (j = 0; j < 200; j++) {", "        if (j == 200) {")
M2 = ("        for (m = 0; m < 200; m++) {", "        if (m == 200) {")
W = "            axrna_wait(100000);\n"
assert SRC.count(W) == 2
def mk(decl, wait, sig="int *pj, int *pk", args="&j, &k", second="j", extra=""):
    r = [(DECL, "static inline void axrna_tr_off(AxrnaHn *hn, %s) {\n" % sig + extra),
         (CALL, "        axrna_tr_off(hn, %s);\n" % args),
         (FDECL, "    AxrnaHn *h32;\n" + decl + "    if (hn == 0) {\n"),
         (J2[0], "        for (*pj = 0; *pj < 200; (*pj)++) {"), (J2[1], "        if (*pj == 200) {")]
    if second == "j":
        r += [(M2[0], "        for (*pj = 0; *pj < 200; (*pj)++) {"), (M2[1], "        if (*pj == 200) {")]
    else:
        r += [(M2[0], "        for (m = 0; m < 200; m++) {")]
    r += [(W, wait)] if wait else []
    return r
WC = "            for (*pk = 0; *pk < 100000; (*pk)++) {\n            }\n"
REPL = {
    "c_ijk": mk("    int i;\n    int j;\n    int k;\n", WC),
    "c_jki": mk("    int j;\n    int k;\n    int i;\n", WC),
    "c_kji": mk("    int k;\n    int j;\n    int i;\n", WC),
    "c_ijk_m": mk("    int i;\n    int j;\n    int k;\n", WC, second="m", extra="    int m;\n"),
}
SCORE = ["fn_803CE78C"]
