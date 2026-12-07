# Wave 56 (C6): fn_803CE78C's last row: retail zeroes the first retry counter and the first wait's
# counter with two li (li r8,0; li r9,0) but copies the zero in the second preheader (li r8,0;
# mr r9,r8); here both are copies.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
L1 = """        for (j = 0; j < 200; j++) {
            if (h->dma_data[0] == 0) {
                break;
            }
            axrna_wait(100000);
        }
"""
assert L1 in SRC
W = "static void axrna_wait(int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n    }\n}\n"
assert W in SRC
SIG = "static inline void axrna_tr_off(AxrnaHn *hn) {\n    int j;\n"
assert SIG in SRC
CALL = "        axrna_tr_off(hn);\n"
assert CALL in SRC
W2 = "static void axrna_wait2(int n) {\n    int i;\n    for (i = 0; i < n; i++) {\n    }\n}\n"
REPL = {
    "sep": [(L1, "        j = 0;\n" + L1.replace("for (j = 0;", "for (;"))],
    "wh": [(L1, "        j = 0;\n        while (j < 200) {\n            if (h->dma_data[0] == 0) {\n                break;\n            }\n            axrna_wait(100000);\n            j++;\n        }\n")],
    "par": [(SIG, "static inline void axrna_tr_off(AxrnaHn *hn, int j) {\n"), (CALL, "        axrna_tr_off(hn, 0);\n"),
            (L1, L1.replace("for (j = 0;", "for (;"))],
    "par2": [(SIG, "static inline void axrna_tr_off(AxrnaHn *hn, int j) {\n"), (CALL, "        axrna_tr_off(hn, 0);\n")],
    "w2s": [(W, W + "static void axrna_wait2(int n) {\n    short i;\n    for (i = 0; i < n; i++) {\n    }\n}\n"), (L1, L1.replace("axrna_wait(", "axrna_wait2("))],
    "w2p": [(W, W + "static void axrna_wait2(int i, int n) {\n    for (; i < n; i++) {\n    }\n}\n"), (L1, L1.replace("axrna_wait(100000)", "axrna_wait2(0, 100000)"))],
    "w2c": [(W, W + "static void axrna_wait2(int n) {\n    int i = 0;\n    for (; i < n; i++) {\n    }\n}\n"), (L1, L1.replace("axrna_wait(", "axrna_wait2("))],
    "jcast": [(L1, L1.replace("for (j = 0;", "for (j = (int)0U;"))],
    "jneg": [(L1, L1.replace("for (j = 0;", "for (j = -0;"))],
}
SCORE = ["fn_803CE78C"]
