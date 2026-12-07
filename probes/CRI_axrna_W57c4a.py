# Wave 57 (C4): fn_803CE78C's last row. pcode CSE (wave 52, C5) turns the hoisted wait counter's
# li into mr only when the retry counter's register is a compiler temporary: a function's own
# declared local (first web) is outside that range, a later web or an inline's local inside it.
# Retail: li/li in the first retry (the counter a caller's declared local, first web), li/mr in the
# second (a later web of the same variable). Variants: the inline takes the caller's counter by
# pointer and uses it for both retries (or the first only).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
DECL = "static inline void axrna_tr_off(AxrnaHn *hn) {\n    int j;\n    int m;\n"
assert SRC.count(DECL) == 1
CALL = "        axrna_tr_off(hn);\n"
assert SRC.count(CALL) == 1
FDECL = "    AxrnaHn *h32;\n    int i;\n    if (hn == 0) {\n"
assert SRC.count(FDECL) == 1
M2 = ("        for (m = 0; m < 200; m++) {", "        if (m == 200) {")
J2 = ("        for (j = 0; j < 200; j++) {", "        if (j == 200) {")
for s in M2:
    assert SRC.count(s) == 1
L1 = J2
def ptr_both(where):
    r = [(DECL, "static inline void axrna_tr_off(AxrnaHn *hn, int *pj) {\n    int m;\n"),
         (CALL, "        axrna_tr_off(hn, &j);\n"),
         (FDECL, FDECL.replace("    int i;\n", where))]
    r += [(J2[0], "        for (*pj = 0; *pj < 200; (*pj)++) {"), (J2[1], "        if (*pj == 200) {")]
    r += [(M2[0], "        for (*pj = 0; *pj < 200; (*pj)++) {"), (M2[1], "        if (*pj == 200) {")]
    return r
def ptr_first(where):
    r = [(DECL, "static inline void axrna_tr_off(AxrnaHn *hn, int *pj) {\n    int m;\n"),
         (CALL, "        axrna_tr_off(hn, &j);\n"),
         (FDECL, FDECL.replace("    int i;\n", where))]
    r += [(J2[0], "        for (*pj = 0; *pj < 200; (*pj)++) {"), (J2[1], "        if (*pj == 200) {")]
    return r
REPL = {
    "pb_ji": ptr_both("    int j;\n    int i;\n"),
    "pb_ij": ptr_both("    int i;\n    int j;\n"),
    "pf_ji": ptr_first("    int j;\n    int i;\n"),
    "pf_ij": ptr_first("    int i;\n    int j;\n"),
}
SCORE = ["fn_803CE78C"]
