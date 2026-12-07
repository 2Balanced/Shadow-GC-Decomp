# Wave 56 (C6): fn_803CE78C under opt_propagation off with the walked pointers written out
# (build/t/fn78c_a.c): the wait loop written in the caller (k and the count as its locals), and the
# declaration order of h (the DMA-wait walker), i, j, k, n and the reset loop's pointers G.
# Retail colours the volatiles h r4, nch r6, i r7, j r8, k r9.
import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
F = "void fn_803CE78C(AxrnaHn *hn, int sw) {\n"
a = SRC.index(F)
e = SRC.index("#pragma opt_propagation reset\n", a)
FN = SRC[a:e]
DECL = "    AxrnaHn *h;\n    AxrnaHn *h4;\n    AxrnaHn *h8;\n    AxrnaHn *h32;\n    int i;\n    int j;\n"
assert DECL in FN
W = "                axrna_wait(100000);\n"
assert FN.count(W) == 2
WK = "                for (k = 0; k < n; k++) {\n                }\n"
D = {"H": "    AxrnaHn *h;\n", "G": "    AxrnaHn *h4;\n    AxrnaHn *h8;\n    AxrnaHn *h32;\n",
     "i": "    int i;\n", "j": "    int j;\n", "k": "    int k;\n", "n": "    int n;\n"}
NSET = "    } else if (sw == 0) {\n        h = hn;\n"
assert NSET in FN
REPL = {}
for perm in itertools.permutations("HGijkn"):
    if perm.index("G") > perm.index("i"):
        continue
    d = "".join(D[c] for c in perm)
    f = FN.replace(DECL, d).replace(W, WK).replace(NSET, "    } else if (sw == 0) {\n        n = 100000;\n        h = hn;\n")
    REPL["".join(perm)] = [(FN, f)]
SCORE = ["fn_803CE78C"]
