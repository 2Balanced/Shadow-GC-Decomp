# Wave 55 (C6): fn_803CE78C, spellings of the wait loop that might keep its entry test.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
OLDW = "static void axrna_wait(int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n    }\n}\n"
V = {
 "nn": "static void axrna_wait(int n) {\n    int i;\n    n = n;\n    for (i = 0; i < n; i++) {\n    }\n}\n",
 "m": "static void axrna_wait(int n) {\n    int i;\n    int m = n;\n    for (i = 0; i < m; i++) {\n    }\n}\n",
 "reg": "static void axrna_wait(int n) {\n    register int i;\n    for (i = 0; i < n; i++) {\n    }\n}\n",
 "null": "static void axrna_wait(int n) {\n    int i;\n    for (i = 0; i < n; i++)\n        ;\n}\n",
 "long": "static void axrna_wait(long n) {\n    long i;\n    for (i = 0; i < n; i++) {\n    }\n}\n",
 "pre": "static void axrna_wait(int n) {\n    int i;\n    for (i = 0; i < n; ++i) {\n    }\n}\n",
 "inl": "static inline void axrna_wait(int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n    }\n}\n",
 "dec": "static void axrna_wait(int n) {\n    int i;\n    i = 0;\n    for (; i < n; i++) {\n    }\n}\n",
 "i0n": "static void axrna_wait(int i, int n) {\n    for (; i < n; i++) {\n    }\n}\n",
 "cnt": "static void axrna_wait(int n) {\n    int i;\n    for (i = 0; i != n; i++) {\n    }\n}\n",
 "le": "static void axrna_wait(int n) {\n    int i;\n    for (i = 1; i <= n; i++) {\n    }\n}\n",
 "vol": "static void axrna_wait(int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n        ;\n    }\n}\n",
 "mac": None,
}
REPL = {}
for k, v in V.items():
    if v is None:
        continue
    r = [(OLDW, v)]
    if k == "i0n":
        r.append(("axrna_wait(100000)", "axrna_wait(0, 100000)"))
        r.append(("axrna_wait(100000)", "axrna_wait(0, 100000)"))
    REPL[k] = r
REPL["mac"] = [("                axrna_wait(100000);\n", "                for (k = 0; k < 100000; k++) {\n                }\n"), ("                axrna_wait(100000);\n", "                for (k = 0; k < 100000; k++) {\n                }\n"), ("void fn_803CE78C(AxrnaHn *hn, int sw) {\n    int i;\n    int j;\n", "void fn_803CE78C(AxrnaHn *hn, int sw) {\n    int i;\n    int j;\n    int k;\n")]
SCORE = ["fn_803CE78C"]
