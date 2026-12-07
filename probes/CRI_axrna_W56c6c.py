# Wave 56 (C6): fn_803CE78C under opt_propagation off, walked pointers block-scoped (retail sets
# them inside each branch), the step order of the reset loop's three pointers.
import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
F = "void fn_803CE78C(AxrnaHn *hn, int sw) {\n"
a = SRC.index(F)
e = SRC.index("/* Destroy. */")
FN = SRC[a:e]
STEP = "#define AXRNA_STEP(h, n) ((h) = (AxrnaHn *)((char *)(h) + (n)))\n"
ON1 = """        fn_803CDB50();
        for (i = 0; i < hn->nch_tr; i++) {
            hn->sjo[i]->vtbl->reset(hn->sjo[i]);
            memset(&hn->ck_in[i], 0, sizeof(AxrnaCk));
            memset(&hn->ck_out[i], 0, sizeof(AxrnaCk));
            memset(&hn->arq[i], 0, sizeof(AxrnaArq));
            hn->dma_data[i] = 0;
        }
"""
assert ON1 in FN
OFF1 = """        for (i = 0; i < hn->nch_tr; i++) {
            for (j = 0; j < 200; j++) {
                if (hn->dma_data[i] == 0) {"""
assert OFF1 in FN
OFF2 = "                if (hn->dma_flash[i] == 0) {"
OFF_B = "                if (h->dma_flash[0] == 0) {"
END = "A-RAM did not finish.\\n\");\n                return;\n            }\n        }\n"
assert FN.count(END) == 1
i2 = FN.rindex(END)
END_A = "A-RAM did not finish.\\n\");\n                return;\n            }\n            AXRNA_STEP(h, 4);\n        }\n"
STEPS = {"a": "            AXRNA_STEP(h4, 4);\n", "b": "            AXRNA_STEP(h8, 8);\n", "c": "            AXRNA_STEP(h32, 32);\n"}


def on_block(order, decl_order, init_after):
    d = ""
    for n in decl_order:
        d += "        AxrnaHn *%s%s;\n" % (n, "" if init_after else " = hn")
    body = d + "        fn_803CDB50();\n"
    if init_after:
        for n in decl_order:
            body += "        %s = hn;\n" % n
    body += """        for (i = 0; i < hn->nch_tr; i++) {
            h4->sjo[0]->vtbl->reset(h4->sjo[0]);
            memset(&h8->ck_in[0], 0, sizeof(AxrnaCk));
            memset(&h8->ck_out[0], 0, sizeof(AxrnaCk));
            memset(&h32->arq[0], 0, sizeof(AxrnaArq));
            h4->dma_data[0] = 0;
"""
    for k in order:
        body += STEPS[k]
    body += "        }\n"
    return body


def mk(order="cab", decl_order=("h4", "h8", "h32"), init_after=False, prag=True):
    f = FN[:i2] + END_A + FN[i2 + len(END):]
    f = f.replace(ON1, on_block(order, decl_order, init_after))
    f = f.replace(OFF1, "        AxrnaHn *h = hn;\n" + OFF1.replace("hn->dma_data[i]", "h->dma_data[0]"))
    f = f.replace(OFF2, OFF_B)
    if prag:
        f = "#pragma opt_propagation off\n" + f + "#pragma opt_propagation reset\n"
    return [(FN, STEP + f)]


REPL = {}
for order in itertools.permutations("abc"):
    REPL["o" + "".join(order)] = mk("".join(order))
for dord in itertools.permutations(("h4", "h8", "h32")):
    REPL["d" + "_".join(dord)] = mk("cab", dord)
    REPL["i" + "_".join(dord)] = mk("cab", dord, True)
SCORE = ["fn_803CE78C"]
