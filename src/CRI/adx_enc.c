/* CRI ADX: the ADX encoder's handles, 0x803BD688-0x803BE194 (bss 0x805A8478-0x805AA608): init and
 * shutdown counters, a pool of 16 per-channel predictor states (0x90 bytes), 16 small records, and
 * eight encoder handles (0x2F8 bytes) with their server. The block encoder itself is in
 * adx_encd.c; adxt_svr.c's fn_803BD238 drives these entry points. Functions keep their fn_
 * symbols.
 * NonMatching: fn_803BDAB8 (the create, 0x624 bytes with its expanded allocators) is not written
 * yet; fn_803BD6E4 has retail's instructions with the handle, the output joint and the counter in
 * other saved registers (41 rows; declaration orders tried). */
#include "CRI/c1.h"

extern void *memset(void *dst, int val, u32 n);
extern void fn_803BC218(void);
extern void fn_803BC1F8(void);
extern void fn_803BC8E4(s32 cutoff, s32 sfreq, s16 *k1, s16 *k2);
extern s32 fn_803BE194(void *enc, SJ sjo);
extern s32 fn_803BEA78(void *enc);
extern s32 fn_803BE848(void *enc);

typedef struct AdxEncPred {
    s8 used;                  /* 0x00 */
    u8 pad01[3];
    s16 k1;                   /* 0x04 */
    s16 k2;                   /* 0x06 */
    u8 pad08[0x88 - 0x08];
    struct AdxEncPred *next;  /* 0x88 */
    u8 pad8c[0x90 - 0x8C];
} AdxEncPred;

typedef struct AdxEncObj {
    s8 used;                  /* 0x000 */
    s8 stat;                  /* 0x001 */
    s8 nch8;                  /* 0x002 */
    s8 eos;                   /* 0x003 */
    SJ sji[2];                /* 0x004 */
    SJ sjo;                   /* 0x00C */
    u8 pad10[0x28 - 0x10];
    s32 f28;                  /* 0x028 */
    s32 f2c;                  /* 0x02C */
    s32 f30;                  /* 0x030 */
    s32 f34;                  /* 0x034 */
    s32 f38;                  /* 0x038 */
    s32 f3c;                  /* 0x03C */
    s32 f40;                  /* 0x040 */
    s32 f44;                  /* 0x044 */
    s32 f48;                  /* 0x048 */
    s32 f4c;                  /* 0x04C */
    s32 f50;                  /* 0x050 */
    s32 f54;                  /* 0x054 */
    s32 nch;                  /* 0x058 */
    s32 sfreq;                /* 0x05C */
    s32 f60;                  /* 0x060 */
    s32 cutoff;               /* 0x064 */
    s32 blkbytes;             /* 0x068 */
    u8 pad6c[0x80 - 0x6C];
    AdxEncPred *pred[2];      /* 0x080 */
    s16 f88[2];               /* 0x088 */
    s16 f8c[2];               /* 0x08C */
    u8 pad90[0x2C8 - 0x90];
    s16 f2c8[2];              /* 0x2C8 */
    s16 f2cc[2];              /* 0x2CC */
    u8 pad2d0[0x2F8 - 0x2D0];
} AdxEncObj;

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

void fn_803BD688(void) {
    s32 i;

    for (i = 0; i < 8; i++) {
        if (lbl_805A8E48[i].used == 1) {
            fn_803BD6E4(&lbl_805A8E48[i]);
        }
    }
}

void fn_803BD6E4(AdxEncObj *enc) {
    SjChunk ck;
    s16 k2;
    s16 k1;
    SJ sjo;
    s32 i;
    s32 n;
    AdxEncPred *pred;

    if (enc->stat == 1) {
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
            pred->k1 = k1;
            pred->k2 = k2;
            pred->next->k1 = k1;
            pred->next->k2 = k2;
        }
        enc->stat = 2;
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
