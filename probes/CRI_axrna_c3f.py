SYMBOLS = {"fn_803CE3B8": "void fn_803CE3B8(AxrnaHn *hn) {"}
BODY = """    if (vc == 0) {
        return;
    }
    pos = AXRNA_VC_POS(vc) - hn->adr[hn->nch_tr - 1];
    hn->lastpos = pos;
    axrna_log[axrna_log_idx++] = pos;
    if (axrna_log_idx == 32) {
        axrna_log_idx = 0;
    }
    if (pos < 0 || pos > hn->size) {
        for (;;) {
        }
    }
    if (wpos == -1) {
        if (pos == 0) {
            n = 0;
        } else {
            hn->wpos = 0;
            wpos = 0;
        }
    }
    if (wpos != -1) {
        if (pos > wpos) {
            n = pos - wpos;
        } else {
            n = AXRNA_RING - (wpos - pos);
        }
    }
    n = n / 2048 * 2048;
    if (n <= 0) {
        return;
    }
    for (i = 0; i < hn->nch_tr; i++) {
        hn->sjo[i]->vtbl->getChunk(hn->sjo[i], 1, n * 2, &ck);
        hn->sjo[i]->vtbl->putChunk(hn->sjo[i], 0, &ck);
    }
    hn->wpos += n;
    if (hn->wpos >= AXRNA_RING) {
        hn->wpos -= AXRNA_RING;
    }
"""
import itertools
decls = {"i": "    int i;\n", "n": "    int n;\n", "pos": "    int pos;\n", "wpos": "    int wpos = hn->wpos;\n",
         "vc": "    void *vc = hn->vc[hn->nch_tr - 1];\n", "ck": "    AxrnaCk ck;\n"}
V = {}
for perm in [("i","n","pos","wpos","vc","ck"), ("wpos","vc","pos","n","i","ck"), ("pos","wpos","vc","n","i","ck"),
             ("i","n","wpos","pos","vc","ck"), ("n","i","pos","wpos","vc","ck"), ("ck","i","n","pos","wpos","vc"),
             ("i","n","vc","pos","wpos","ck"), ("i","pos","n","wpos","vc","ck"), ("i","n","pos","vc","wpos","ck")]:
    V["_".join(perm)] = "".join(decls[k] for k in perm) + BODY
BODIES = {"fn_803CE3B8": V}
V2 = {}
for perm in [("n","wpos","pos","vc","i","ck"), ("n","wpos","pos","vc","ck","i"), ("n","i","wpos","pos","vc","ck"),
             ("wpos","pos","vc","n","i","ck"), ("n","wpos","i","pos","vc","ck")]:
    V2["_".join(perm)] = "".join(decls[k] for k in perm) + BODY
V2["nb"] = "    int i;\n    int n;\n    int wpos = hn->wpos;\n    int pos;\n    void *vc = hn->vc[hn->nch_tr - 1];\n    AxrnaCk ck;\n    int nb;\n" + BODY.replace("    for (i = 0; i < hn->nch_tr; i++) {\n        hn->sjo[i]->vtbl->getChunk(hn->sjo[i], 1, n * 2, &ck);", "    nb = n * 2;\n    for (i = 0; i < hn->nch_tr; i++) {\n        hn->sjo[i]->vtbl->getChunk(hn->sjo[i], 1, nb, &ck);")
BODIES = {"fn_803CE3B8": V2}
