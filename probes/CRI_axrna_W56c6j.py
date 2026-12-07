# Wave 56 (C6): fn_803CE78C's last row (li r9,0 against mr r9,r8 in the first retry loop's
# preheader): structural forms of the first retry loop only (block scope, inline, do-while, goto).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
L1 = """        for (j = 0; j < 200; j++) {
            if (h->dma_data[0] == 0) {
                break;
            }
            axrna_wait(100000);
        }
        if (j == 200) {
            fn_803CDAC4("E2071701:DMA transfer(data) to A-RAM did not finish.\\n");
            return;
        }
"""
assert SRC.count(L1) == 1
DECL = "static inline void axrna_tr_off(AxrnaHn *hn) {\n    int j;\n    int m;\n"
assert SRC.count(DECL) == 1
SIG = "static inline void axrna_tr_off(AxrnaHn *hn) {\n"
MSG = "            fn_803CDAC4(\"E2071701:DMA transfer(data) to A-RAM did not finish.\\n\");\n            return;\n        }\n"
INL = """static inline int axrna_wait_data(AxrnaHn *h) {
    int j;
    for (j = 0; j < 200; j++) {
        if (h->dma_data[0] == 0) {
            break;
        }
        axrna_wait(100000);
    }
    return j;
}

"""
REPL = {
    "blk1": [(DECL, SIG + "    int m;\n"),
             (L1, "        {\n            int j;\n" + L1.replace("\n        ", "\n            ").replace("        for", "            for", 1) + "        }\n")],
    "inl1": [(DECL, SIG + "    int m;\n"), (SIG, INL + SIG),
             (L1, "        if (axrna_wait_data(h) == 200) {\n" + MSG)],
    "inl1j": [(SIG, INL + SIG),
              (L1, "        j = axrna_wait_data(h);\n        if (j == 200) {\n" + MSG)],
    "dw1": [(L1, """        j = 0;
        do {
            if (h->dma_data[0] == 0) {
                break;
            }
            axrna_wait(100000);
            j++;
        } while (j < 200);
        if (j == 200) {
""" + MSG)],
    "goto1": [(L1, """        j = 0;
    loop1:
        if (h->dma_data[0] != 0) {
            axrna_wait(100000);
            if (++j < 200) {
                goto loop1;
            }
        }
        if (j == 200) {
""" + MSG)],
    "brk1": [(L1, """        for (j = 0; j < 200 && h->dma_data[0] != 0; j++) {
            axrna_wait(100000);
        }
        if (j == 200) {
""" + MSG)],
}
SCORE = ["fn_803CE78C"]
