SYMBOLS = {"fn_803CE78C": "void fn_803CE78C(AxrnaHn *hn, int sw) {"}
src = open('src/CRI/axrna.c', 'rb').read().decode().replace('\r\n', '\n')
i0 = src.index("void fn_803CE78C(AxrnaHn *hn, int sw) {")
j0 = src.index("{", i0) + 1
d = 1; k0 = j0
while d:
    d += {'{': 1, '}': -1}.get(src[k0], 0); k0 += 1
BASE = src[j0:k0-1].replace(chr(92), chr(92)*2)
W = "                axrna_wait(100000);\n"
V = {}
# wait loop reuses the ON branch's counter
b = BASE.replace("    int i;\n    int j;\n", "    int i;\n    int j;\n    int k;\n")
b = b.replace("        for (i = 0; i < hn->nch_tr; i++) {\n            hn->sjo[i]->vtbl->reset(hn->sjo[i]);", "        for (k = 0; k < hn->nch_tr; k++) {\n            hn->sjo[k]->vtbl->reset(hn->sjo[k]);")
b = b.replace("memset(&hn->ck_in[i]", "memset(&hn->ck_in[k]").replace("memset(&hn->ck_out[i]", "memset(&hn->ck_out[k]").replace("memset(&hn->arq[i]", "memset(&hn->arq[k]").replace("            hn->dma_data[i] = 0;\n        }\n        hn->tr_data", "            hn->dma_data[k] = 0;\n        }\n        hn->tr_data")
V["reuse_on"] = b.replace(W, "                for (k = 0; k < 100000; k++) {\n                }\n")
# outer OFF loop uses j, retry loop uses k, wait uses i
b2 = BASE.replace("    int i;\n    int j;\n", "    int i;\n    int j;\n    int k;\n")
V["wait_i_like"] = b2.replace(W, "                for (k = 0; k < 100000; k++) {\n                }\n").replace("        hn->stat |= 1;\n", "        k = 0;\n        hn->stat |= 1;\n")
BODIES = {"fn_803CE78C": V}
