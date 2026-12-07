import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
H = "static void axrna_vol_all(AxrnaHn *hn, int vol) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
C0 = "    axrna_vol_all(hn, vol);"
P = {"i": "int i", "vol": "int vol", "hn": "AxrnaHn *hn"}
REPL = {}
for perm in itertools.permutations(["i", "vol", "hn"]):
    nm = "_".join(perm)
    f = F.replace(H, "static void axrna_vol_all(%s) {\n" % ", ".join(P[p] for p in perm)).replace("    int i;\n", "").replace("for (i = 0; ", "for (; ")
    REPL[nm] = [(F, f), (C0, "    axrna_vol_all(%s);" % ", ".join("0" if p == "i" else p for p in perm))]
SCORE = ["fn_803CDC54"]
