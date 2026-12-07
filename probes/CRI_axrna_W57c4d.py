# Wave 57 (C4): fn_803CE78C, the inline off branch with the caller's j (first retry) and k (waits)
# by pointer and m its own: both waits written alike.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
DECL = "static inline void axrna_tr_off(AxrnaHn *hn) {\n    int j;\n    int m;\n"
CALL = "        axrna_tr_off(hn);\n"
FDECL = "    AxrnaHn *h32;\n    int i;\n    if (hn == 0) {\n"
J2 = ("        for (j = 0; j < 200; j++) {", "        if (j == 200) {")
W = "            axrna_wait(100000);\n"
WS = "static void axrna_wait(int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n    }\n}\n"
assert SRC.count(WS) == 1
def mk(wait1, wait2, ws=None, decl="    int i;\n    int j;\n    int k;\n"):
    r = [(DECL, "static inline void axrna_tr_off(AxrnaHn *hn, int *pj, int *pk) {\n    int m;\n"),
         (CALL, "        axrna_tr_off(hn, &j, &k);\n"),
         (FDECL, "    AxrnaHn *h32;\n" + decl + "    if (hn == 0) {\n"),
         (J2[0], "        for (*pj = 0; *pj < 200; (*pj)++) {"), (J2[1], "        if (*pj == 200) {"),
         (W, wait1), (W, wait2)]
    if ws:
        r.append((WS, ws))
    return r
WC = "            for (*pk = 0; *pk < 100000; (*pk)++) {\n            }\n"
WSP = "static void axrna_wait(int n, int *pk) {\n    for (*pk = 0; *pk < n; (*pk)++) {\n    }\n}\n"
REPL = {
    "both": mk(WC, WC),
    "helper": mk("            axrna_wait(100000, pk);\n", "            axrna_wait(100000, pk);\n", WSP),
    "helper_jik": mk("            axrna_wait(100000, pk);\n", "            axrna_wait(100000, pk);\n", WSP, "    int j;\n    int i;\n    int k;\n"),
}
SCORE = ["fn_803CE78C"]
