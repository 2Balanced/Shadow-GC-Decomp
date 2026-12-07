# Wave 56 (C6): fn_803CE78C's reset loop: the order of the three pointer steps, the counter's
# increment and the dma_data store (retail: li r0,0; addi h32; stw; addi h4; addi i; addi h8).
import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
OLD = """        for (i = 0; i < hn->nch_tr; i++) {
            h4->sjo[0]->vtbl->reset(h4->sjo[0]);
            memset(&h8->ck_in[0], 0, sizeof(AxrnaCk));
            memset(&h8->ck_out[0], 0, sizeof(AxrnaCk));
            memset(&h32->arq[0], 0, sizeof(AxrnaArq));
            h4->dma_data[0] = 0;
            h32 = (AxrnaHn *)((char *)h32 + 32);
            h4 = (AxrnaHn *)((char *)h4 + 4);
            h8 = (AxrnaHn *)((char *)h8 + 8);
        }
"""
assert OLD in SRC
HEAD = """            h4->sjo[0]->vtbl->reset(h4->sjo[0]);
            memset(&h8->ck_in[0], 0, sizeof(AxrnaCk));
            memset(&h8->ck_out[0], 0, sizeof(AxrnaCk));
            memset(&h32->arq[0], 0, sizeof(AxrnaArq));
"""
S = {"s": "            h4->dma_data[0] = 0;\n",
     "a": "            h32 = (AxrnaHn *)((char *)h32 + 32);\n",
     "b": "            h4 = (AxrnaHn *)((char *)h4 + 4);\n",
     "c": "            h8 = (AxrnaHn *)((char *)h8 + 8);\n",
     "i": "            i++;\n"}
REPL = {}
for perm in itertools.permutations("sabci"):
    if perm.index("s") > perm.index("b"):
        continue
    body = "".join(S[c] for c in perm)
    new = "        for (i = 0; i < hn->nch_tr;) {\n" + HEAD + body + "        }\n"
    REPL["".join(perm)] = [(OLD, new)]
for perm in itertools.permutations("abc"):
    body = S["s"] + "".join(S[c] for c in perm)
    new = "        for (i = 0; i < hn->nch_tr; i++) {\n" + HEAD + body + "        }\n"
    REPL["f" + "".join(perm)] = [(OLD, new)]
SCORE = ["fn_803CE78C"]
