import itertools
NL = chr(10)
H0 = "static void axrna_vol_all(AxrnaHn *hn, int vol) {" + NL + "    int i;" + NL + "    for (i = 0; i < hn->nch; i++) {"
C0 = "    axrna_vol_all(hn, vol);"
P = {"i": "int i", "vol": "int vol", "hn": "AxrnaHn *hn"}
REPL = {}
for perm in itertools.permutations(["i", "vol", "hn"]):
    name = "_".join(perm)
    REPL[name] = [(H0, "static void axrna_vol_all(%s) {" % ", ".join(P[p] for p in perm) + NL + "    for (; i < hn->nch; i++) {"),
                  (C0, "    axrna_vol_all(%s);" % ", ".join("0" if p == "i" else p for p in perm))]
    REPL[name + "_si"] = [(H0, "static inline void axrna_vol_all(%s) {" % ", ".join(P[p] for p in perm) + NL + "    for (; i < hn->nch; i++) {"),
                  (C0, "    axrna_vol_all(%s);" % ", ".join("0" if p == "i" else p for p in perm))]
SCORE = ["fn_803CDC54"]
