# Wave 55 (C6): fn_803CE78C, the wait loop's counter.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
OLDW = "static void axrna_wait(int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n    }\n}\n"
REPL = {"base": []}
SCORE = ["fn_803CE78C"]
F = SRC[SRC.index("void fn_803CE78C(AxrnaHn *hn, int sw) {"):]
F = F[:F.index("\n}\n") + 3]
W1 = "            for (j = 0; j < 200; j++) {\n                if (hn->dma_data[i] == 0) {\n                    break;\n                }\n                axrna_wait(100000);\n            }\n            if (j == 200) {\n"
W2 = W1.replace("dma_data", "dma_flash")
HELP = {
 "pi": ("static int axrna_dma_wait(int *flag) {\n    int j;\n    for (j = 0; j < 200; j++) {\n        if (*flag == 0) {\n            break;\n        }\n        axrna_wait(100000);\n    }\n    return j;\n}\n\n", "            if (axrna_dma_wait(&hn->dma_data[i]) == 200) {\n", "            if (axrna_dma_wait(&hn->dma_flash[i]) == 200) {\n"),
 "pj": ("static void axrna_dma_wait(int *flag, int *pj) {\n    for (*pj = 0; *pj < 200; (*pj)++) {\n        if (*flag == 0) {\n            break;\n        }\n        axrna_wait(100000);\n    }\n}\n\n", "            axrna_dma_wait(&hn->dma_data[i], &j);\n            if (j == 200) {\n", "            axrna_dma_wait(&hn->dma_flash[i], &j);\n            if (j == 200) {\n"),
 "vi": ("static int axrna_dma_wait(volatile int *flag) {\n    int j;\n    for (j = 0; j < 200; j++) {\n        if (*flag == 0) {\n            break;\n        }\n        axrna_wait(100000);\n    }\n    return j;\n}\n\n", "            if (axrna_dma_wait(&hn->dma_data[i]) == 200) {\n", "            if (axrna_dma_wait(&hn->dma_flash[i]) == 200) {\n"),
}
WAITS = {
 "w0": OLDW,
 "wp": "static void axrna_wait(int n) {\n    int i;\n    i = 0;\n    while (i < n) {\n        i++;\n    }\n}\n",
}
for hk, (h, c1, c2) in HELP.items():
    for wk, w in WAITS.items():
        nf = F.replace(W1, c1).replace(W2, c2)
        if hk != "pj":
            nf = nf.replace("    int j;\n", "", 1)
        REPL[hk + wk] = [(OLDW, w + "\n" + h), (F, nf)]
WK = {
 "kp": ("static void axrna_wait(int *pk, int n) {\n    for (*pk = 0; *pk < n; (*pk)++) {\n    }\n}\n", "axrna_wait(&k, 100000)"),
 "kpn": ("static void axrna_wait(int n, int *pk) {\n    for (*pk = 0; *pk < n; (*pk)++) {\n    }\n}\n", "axrna_wait(100000, &k)"),
 "kv": ("static void axrna_wait(int k, int n) {\n    for (; k < n; k++) {\n    }\n}\n", "axrna_wait(0, 100000)"),
}
for kk, (w, call) in WK.items():
    for dk in ("ijk", "ikj", "kij"):
        decl = "".join("    int %s;\n" % c for c in dk)
        nf = F.replace("    int i;\n    int j;\n", decl if kk != "kv" else "    int i;\n    int j;\n", 1).replace("axrna_wait(100000)", call)
        REPL[kk + dk] = [(OLDW, w), (F, nf)]
        if kk == "kv":
            break
for pr in ("opt_propagation", "opt_loop_invariants", "opt_strength_reduction", "opt_dead_code", "opt_unroll_loops", "opt_lifetimes", "opt_common_subs"):
    REPL["wp_" + pr] = [(OLDW, "#pragma %s off\n" % pr + OLDW + "#pragma %s reset\n" % pr)]
for pr in ("opt_propagation",):
    REPL["fp_" + pr] = [(F, "#pragma %s off\n" % pr + F + "#pragma %s reset\n" % pr)]
