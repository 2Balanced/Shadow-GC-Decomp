# Wave 56 (C6): fn_803CE78C under opt_propagation off (keeps the wait loop's entry test k < n with
# k's zero in a register, as retail) with the loops' walked pointers written out.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
F = "void fn_803CE78C(AxrnaHn *hn, int sw) {\n"
a = SRC.index(F)
e = SRC.index("/* Destroy. */")
FN = SRC[a:e]
STEP = "#define AXRNA_STEP(h, n) ((h) = (AxrnaHn *)((char *)(h) + (n)))\n"
ON1 = """        for (i = 0; i < hn->nch_tr; i++) {
            hn->sjo[i]->vtbl->reset(hn->sjo[i]);
            memset(&hn->ck_in[i], 0, sizeof(AxrnaCk));
            memset(&hn->ck_out[i], 0, sizeof(AxrnaCk));
            memset(&hn->arq[i], 0, sizeof(AxrnaArq));
            hn->dma_data[i] = 0;
        }
"""
assert ON1 in FN
ON_A = """        for (i = 0; i < hn->nch_tr; i++) {
            h4->sjo[0]->vtbl->reset(h4->sjo[0]);
            memset(&h8->ck_in[0], 0, sizeof(AxrnaCk));
            memset(&h8->ck_out[0], 0, sizeof(AxrnaCk));
            memset(&h32->arq[0], 0, sizeof(AxrnaArq));
            h4->dma_data[0] = 0;
            AXRNA_STEP(h32, 32);
            AXRNA_STEP(h4, 4);
            AXRNA_STEP(h8, 8);
        }
"""
OFF1 = """        for (i = 0; i < hn->nch_tr; i++) {
            for (j = 0; j < 200; j++) {
                if (hn->dma_data[i] == 0) {"""
assert OFF1 in FN
OFF_A = """        for (i = 0; i < hn->nch_tr; i++) {
            for (j = 0; j < 200; j++) {
                if (h->dma_data[0] == 0) {"""
OFF2 = "                if (hn->dma_flash[i] == 0) {"
assert OFF2 in FN
OFF_B = "                if (h->dma_flash[0] == 0) {"
END = "A-RAM did not finish.\\n\");\n                return;\n            }\n        }\n"
assert FN.count(END) == 1, FN.count(END)
i2 = FN.rindex(END)
END_A = "A-RAM did not finish.\\n\");\n                return;\n            }\n            AXRNA_STEP(h, 4);\n        }\n"
DECL = "    int i;\n    int j;\n"
assert DECL in FN


def mk(decl, prag=True, on=ON_A):
    f = FN[:i2] + END_A + FN[i2 + len(END):]
    f = f.replace(ON1, on).replace(OFF1, OFF_A).replace(OFF2, OFF_B).replace(DECL, decl, 1)
    if prag:
        f = "#pragma opt_propagation off\n" + f + "#pragma opt_propagation reset\n"
    return [(FN, STEP + f)]


D1 = "    int i;\n    int j;\n    AxrnaHn *h = hn;\n    AxrnaHn *h4 = hn;\n    AxrnaHn *h8 = hn;\n    AxrnaHn *h32 = hn;\n"
REPL = {
    "d1": mk(D1),
    "d2": mk("    AxrnaHn *h = hn;\n    AxrnaHn *h4 = hn;\n    AxrnaHn *h8 = hn;\n    AxrnaHn *h32 = hn;\n    int i;\n    int j;\n"),
    "d1np": mk(D1, False),
}
SCORE = ["fn_803CE78C"]
