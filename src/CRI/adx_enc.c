/* CRI ADX: the ADX encoder's handles, 0x803BD688-0x803BE194 (bss 0x805A8478-0x805AA608): init and
 * shutdown counters, a pool of 16 per-channel predictor states (0x90 bytes), 16 small history
 * records, and eight encoder handles (0x2F8 bytes) with their server. The block encoder itself is
 * in adx_encd.c; adxt_svr.c's fn_803BD238 drives these entry points. The encoder types are in
 * CRI/c1.h (shared with adx_encd.c). Functions keep their fn_ symbols.
 * Matching. fn_803BD6E4's start branch is an expanded inline function (adxenc_Begin): its locals
 * are coloured ahead of the strength-reduced loop pointers, which gives retail's registers (the
 * handle r31, the counter r30, the output joint r29; traced with tools/alloctrace.py). */
#include "CRI/c1.h"

extern void *memset(void *dst, int val, u32 n);
extern void fn_803BC218(void);
extern void fn_803BC1F8(void);
extern void fn_803BC8E4(s32 cutoff, s32 sfreq, s16 *k1, s16 *k2);
extern s32 fn_803BC298(s32 type, u32 len, u32 ofs, u32 align);
extern s32 fn_803BE194(void *enc, SJ sjo);
extern s32 fn_803BEA78(void *enc);
extern s32 fn_803BE848(void *enc);

s32 lbl_805A8478;
s32 lbl_805A847C;
s32 lbl_805A8480;
volatile s32 lbl_805A8484;
AdxEncPred lbl_805A8488[16];
u8 lbl_805A8D88[16][0xC];
AdxEncObj lbl_805A8E48[8];

/* Never called, so the linker drops it. With small data off GC/2.7 lays out uninitialised globals
 * in the order the code first uses them; this gives retail's order. */
static void adx_enc_order(void) {
    lbl_805A8478 = 0;
    lbl_805A847C = 0;
    lbl_805A8480 = 0;
    lbl_805A8484 = 0;
    lbl_805A8488[0].used = 0;
    lbl_805A8D88[0][0] = 0;
    lbl_805A8E48[0].used = 0;
}

void fn_803BD874(AdxEncObj *enc);

void fn_803BD6E4(AdxEncObj *enc);

/* Sets a predictor's coefficients. */
static void adxenc_SetCoef(AdxEncPred *pred, s16 k1, s16 k2) {
    pred->k1 = k1;
    pred->k2 = k2;
}

void fn_803BD688(void) {
    s32 i;

    for (i = 0; i < 8; i++) {
        if (lbl_805A8E48[i].used == 1) {
            fn_803BD6E4(&lbl_805A8E48[i]);
        }
    }
}

/* Starts an encoder: takes each input's first sample, hands the output to fn_803BE194 and sets
 * the predictors. */
static inline void adxenc_Begin(AdxEncObj *enc) {
    SjChunk ck;
    s16 k1;
    s16 k2;
    AdxEncPred *pred;
    SJ sjo;
    s32 i;
    s32 n;

    sjo = enc->sjo;
    for (i = 0; i < enc->nch; i++) {
        enc->sji[i]->vtbl->f18(enc->sji[i], 1, 2, &ck);
        if (ck.len == 0) {
            break;
        }
        enc->f2c8[i] = enc->f2cc[i] = *(s16 *)ck.data;
        enc->sji[i]->vtbl->f1c(enc->sji[i], 1, &ck);
    }
    if (i < enc->nch) {
        return;
    }
    for (i = 0; i < enc->nch; i++) {
        enc->f88[i] = enc->f2c8[i];
        enc->f8c[i] = enc->f2cc[i];
    }
    n = fn_803BE194(enc, sjo);
    if (n == 0) {
        return;
    }
    enc->f2c += n;
    for (i = 0; i < enc->nch; i++) {
        pred = enc->pred[i];
        fn_803BC8E4((s16)enc->cutoff, enc->sfreq, &k1, &k2);
        adxenc_SetCoef(pred, k1, k2);
        adxenc_SetCoef(pred->next, k1, k2);
    }
    enc->stat = 2;
}

void fn_803BD6E4(AdxEncObj *enc) {
    if (enc->stat == 1) {
        adxenc_Begin(enc);
    } else if (enc->stat == 2) {
        fn_803BD874(enc);
    }
}

void fn_803BD874(AdxEncObj *enc) {
    s32 n;

    for (;;) {
        if (enc->eos != 0) {
            break;
        }
        do {
            n = fn_803BEA78(enc);
            if (n == 0) {
                return;
            }
            enc->f2c += n;
        } while (enc->f30 < enc->f3c);
        enc->eos = 1;
    }
    if (fn_803BE848(enc) > 0) {
        enc->stat = 3;
    }
}

void fn_803BD900(AdxEncObj *enc, s32 nch, s32 sfreq, s32 nsmpl) {
    enc->nch = nch;
    enc->sfreq = sfreq;
    enc->f3c = nsmpl;
    enc->f60 = nsmpl;
    enc->f48 = 0x11C;
}

void fn_803BD91C(AdxEncObj *enc) {
    enc->eos = 1;
}

void fn_803BD928(AdxEncObj *enc) {
    SjChunk ck;
    s32 i;
    s32 n;

    for (i = 0; i < enc->nch; i++) {
        n = enc->blkbytes * 2;
        if (n > 0) {
            enc->sji[i]->vtbl->f18(enc->sji[i], 0, n, &ck);
            if (ck.len != n) {
                enc->sji[i]->vtbl->f1c(enc->sji[i], 0, &ck);
                for (;;) {
                }
            }
            memset(ck.data, 0, ck.len);
            enc->sji[i]->vtbl->f20(enc->sji[i], 1, &ck);
        }
    }
    enc->f28 = 0;
    enc->f2c = 0;
    enc->f30 = 0;
    enc->eos = 0;
    enc->stat = 1;
}

static void adxenc_DestroyPred(AdxEncPred *pred) {
    if (pred != NULL) {
        pred->used = 0;
        memset(pred, 0, sizeof(AdxEncPred));
    }
}

void fn_803BDA2C(AdxEncObj *enc) {
    if (enc != NULL) {
        fn_803BC218();
        if (enc->pred[0] != NULL) {
            adxenc_DestroyPred(enc->pred[0]);
        }
        if (enc->pred[1] != NULL) {
            adxenc_DestroyPred(enc->pred[1]);
        }
        memset(enc, 0, 4);
        fn_803BC1F8();
    }
}

/* Takes a free predictor state and a free history record for n samples per block. */
static AdxEncPred *adxenc_CreatePred(s32 n) {
    AdxEncPred *rec;
    AdxEncPred *pred;
    s32 i;
    s32 j;

    for (i = 0; i < 16; i++) {
        rec = (AdxEncPred *)lbl_805A8D88[i];
        if (rec->used == 0) {
            break;
        }
    }
    rec = (i < 16) ? rec : NULL;
    if (rec == NULL) {
        return NULL;
    }
    for (j = 0; j < 16; j++) {
        pred = &lbl_805A8488[j];
        if (pred->used == 0) {
            break;
        }
    }
    pred->n = n;
    pred->next = rec;
    if (j < 16) {
        pred->used = 1;
        return pred;
    }
    return NULL;
}

AdxEncObj *fn_803BDAB8(s32 nch, SJ *sji, SJ sjo) {
    AdxEncObj *enc;
    s32 i;

    for (i = 0; i < 8; i++) {
        if (lbl_805A8E48[i].used == 0) {
            break;
        }
    }
    if (i == 8) {
        return NULL;
    }
    enc = &lbl_805A8E48[i];
    enc->nch8 = nch;
    for (i = 0; i < nch; i++) {
        enc->sji[i] = sji[i];
    }
    enc->sjo = sjo;
    enc->stat = 0;
    enc->f28 = 0;
    enc->f2c = 0;
    enc->f30 = 0;
    enc->f34 = 0x7FFF0000;
    enc->f48 = fn_803BC298(0, 0, 4, 4);
    enc->f4c = 3;
    enc->nch = nch;
    enc->sfreq = 44100;
    enc->f54 = 4;
    enc->f50 = 0x12;
    enc->f44 = (enc->f50 - 2) * 8 / enc->f54;
    enc->f60 = 0x7FFF0000;
    enc->cutoff = 500;
    enc->blkbytes = 0;
    enc->f6c = 0;
    enc->f70 = 0;
    enc->f74 = 0;
    enc->f78 = 0;
    enc->f7c = 0;
    enc->f38 = 0;
    enc->f3c = 0;
    enc->f40 = ((enc->f60 - 1) / enc->f44 + 1) * enc->f44;
    enc->pred[0] = adxenc_CreatePred(enc->f44);
    enc->pred[1] = adxenc_CreatePred(enc->f44);
    enc->f2cc[0] = 0;
    enc->f2c8[0] = 0;
    enc->f2cc[1] = 0;
    enc->f2c8[1] = 0;
    enc->ainf = 0;
    enc->defvol = 0;
    enc->defpan[0] = -0x80;
    enc->defpan[1] = -0x80;
    memset(enc->dataid, 0, sizeof(enc->dataid));
    enc->used = 1;
    return enc;
}

void fn_803BE0DC(void) {
    lbl_805A8484--;
    if (lbl_805A8484 == 0) {
        lbl_805A8478--;
        memset(lbl_805A8E48, 0, sizeof(lbl_805A8E48));
    }
}

void fn_803BE134(void) {
    if (lbl_805A8484 == 0) {
        lbl_805A8478++;
        memset(lbl_805A8E48, 0, sizeof(lbl_805A8E48));
    }
    lbl_805A8484++;
}
