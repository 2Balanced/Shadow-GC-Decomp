SYMBOLS = {"fn_803CE210": "void fn_803CE210(AxrnaArq *req) {"}
T = """    if (hn->dma_flash[ch] == 1) {
        hn->sjo[ch]->vtbl->putChunk(hn->sjo[ch], 1, &hn->ck_out[ch]);
        hn->dma_flash[ch] = 0;
        if (ch == hn->nch_tr - 1) {
            hn->total_flash += hn->tr_flash;
        }
    }
"""
V = {}
V["a"] = """    AxrnaHn *hn = &axrna_hn[(int)(req->owner & 0x7FFFFFFF) / 2];
    int ch = (int)(req->owner & 0x7FFFFFFF) % 2;
""" + T
V["b"] = """    int ch;
    AxrnaHn *hn;
    int own = req->owner & 0x7FFFFFFF;
    ch = own % 2;
    hn = &axrna_hn[own / 2];
""" + T
V["c"] = """    AxrnaHn *hn;
    int ch;
    int own = req->owner & 0x7FFFFFFF;
    hn = &axrna_hn[own / 2];
    ch = own % 2;
""" + T
V["d"] = """    int own = req->owner & 0x7FFFFFFF;
    AxrnaHn *hn = &axrna_hn[own / 2];
    int ch = own % 2;
""" + T
V["e"] = """    int own;
    int ch;
    AxrnaHn *hn;
    own = req->owner & 0x7FFFFFFF;
    hn = &axrna_hn[own / 2];
    ch = own % 2;
""" + T
V["f"] = """    int own = req->owner & 0x7FFFFFFF;
    AxrnaHn *hn = axrna_hn + own / 2;
    int ch = own % 2;
""" + T
V["g"] = """    int own = req->owner & 0x7FFFFFFF;
    int idx = own / 2;
    int ch = own % 2;
    AxrnaHn *hn = &axrna_hn[idx];
""" + T
V["h"] = """    int own = req->owner & 0x7FFFFFFF;
    int ch = own % 2;
    int idx = own / 2;
    AxrnaHn *hn = &axrna_hn[idx];
""" + T
BODIES = {"fn_803CE210": V}
