SYMBOLS = {"fn_803CDEC0": "void fn_803CDEC0(AxrnaHn *hn) {"}
DATA = """static void axrna_trans_data(AxrnaHn *hn) {
    int i;
    int n;
    for (i = 0; i < hn->nch_tr; i++) {
        AxrnaCk ck_in, rest_in, ck_out, rest_out;
        if (hn->vc[i] == 0 || hn->dma_data[i] != 0) {
            continue;
        }
        hn->sjo[i]->vtbl->getChunk(hn->sjo[i], 0, 0x2000, &ck_out);
        hn->sji[i]->vtbl->getChunk(hn->sji[i], 1, ck_out.len, &ck_in);
        n = MIN(ck_in.len, ck_out.len) / 32 * 32;
        fn_803CAEE4(&ck_out, n, &ck_out, &rest_out);
        hn->sjo[i]->vtbl->ungetChunk(hn->sjo[i], 0, &rest_out);
        fn_803CAEE4(&ck_in, n, &ck_in, &rest_in);
        hn->sji[i]->vtbl->ungetChunk(hn->sji[i], 1, &rest_in);
        if (n == 0) {
            return;
        }
        if (ck_in.len != ck_out.len) {
            for (;;) {
            }
        }
        hn->ck_in[i] = ck_in;
        hn->ck_out[i] = ck_out;
        hn->tr_data = (unsigned long)n >> 1;
        DCFlushRange(hn->ck_in[i].data, hn->ck_in[i].len);
        hn->dma_data[i] = 1;
        fn_803836F4(&hn->arq[i], hn->owner[i], 0, 1, (unsigned long)ck_in.data,
                    (unsigned long)ck_out.data, n, fn_803CE2DC);
        while (hn->dma_data[i] != 0) {
        }
    }
}

"""
FLASH = """static void axrna_trans_flash(AxrnaHn *hn) {
    int i;
    int n;
    for (i = 0; i < hn->nch_tr; i++) {
        AxrnaCk ck, rest;
        if (hn->dma_flash[i] != 0) {
            continue;
        }
        hn->sjo[i]->vtbl->getChunk(hn->sjo[i], 0, 0x2000, &ck);
        n = ck.len / 32 * 32;
        fn_803CAEE4(&ck, n, &ck, &rest);
        hn->sjo[i]->vtbl->ungetChunk(hn->sjo[i], 0, &rest);
        if (n == 0) {
            return;
        }
        hn->ck_out[i] = ck;
        hn->tr_flash = (unsigned long)n >> 1;
        DCFlushRange(axrna_zero, 0x1000);
        hn->dma_flash[i] = 1;
        fn_803836F4(&hn->arq[i], hn->owner[i], 0, 1, (unsigned long)axrna_zero,
                    (unsigned long)ck.data, n, fn_803CE210);
        while (hn->dma_flash[i] != 0) {
        }
    }
}

"""
XTRA = {"fn_803CDEC0": DATA + FLASH}
MAIN = """    if (hn == 0) {
        return;
    }
    if (axrna_get_play(hn) == 1) {
        fn_803CE3B8(hn);
    }
    if (axrna_get_tr(hn) == 1) {
        axrna_trans_data(hn);
    } else if (axrna_get_play(hn) == 1 && hn->total_flash < hn->size) {
        axrna_trans_flash(hn);
    }
"""
BODIES = {"fn_803CDEC0": {"inl2": MAIN}}
