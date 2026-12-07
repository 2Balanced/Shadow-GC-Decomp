/* CRI ADX: ADXSJD, the ADX decoder that reads from and writes to stream joints,
 * 0x803B6464-0x803B7808 (rodata 0x805145E0-0x80514668, bss 0x805A64B0-0x805A6F38): sixteen
 * handles of 0xA8 bytes, each wrapping an ADXB decoder (adxb.c); accessors that forward to the
 * decoder while a header has been decoded, the server, the header preparation (adxsjd_decode_prep,
 * named by its own message) and the decode loop, the create, and the init and shutdown. Other
 * functions keep their fn_ symbols. The decoder callback fn_803B6F84 takes its handle as a void *
 * and casts it (the typed parameter gives the handle the wrong saved register).
 * NonMatching (37/39): fn_803B67C0 (the server: the silence and take-back loops written in place
 * give retail's frame, but the loop counters and the decoded-sample counts take other saved
 * registers, ~57 rows; '#pragma opt_lifetimes off' brings it to 32 and was not kept) and
 * fn_803B6C6C (6 rows: the hoisted 0x7FFFFFFF of the zero-skip loop takes r28 where retail has
 * r31).
 * Wave 52 (C3): adxsjd_decode_end and adxsjd_count are `static inline` (plain statics were also
 * emitted out of line, .text +568). fn_803B6C6C: autowant says len (a declared local) must be
 * numbered after the hoisted 0x80000000 (65.5..76.5) or n before it; len as a block local, an
 * inline's local or result, a const block local, the loop as a void inline and the constant as
 * an inline parameter all leave it a frontend-numbered local (probes/CRI_adxsjd_w52C3.py).
 * Wave 54 (C3): fn_803B6C6C's third option (n's call result numbered below the constant) does not
 * come either: the result is always a back-end copy of r3 (v77), whether stored in n, len, k or a
 * fresh local, with opt_lifetimes and opt_propagation off; for/while/goto loop shapes leave the
 * hoisted lis at v65. fn_803B67C0: memset's length is a second node (mr r27,r25) unless memset is
 * declared with an s32 length or opt_lifetimes is off; under opt_lifetimes off colsim wants adxb
 * numbered after the decode-end inline's locals, len above i, and that inline's n between m and
 * n (4 renumberings); adxb read through sjd->adxb in place is worse (86-104 rows)
 * (probes/CRI_adxsjd_w54C3*.py). */
#include "CRI/c1.h"

extern void *memset(void *dst, int val, u32 n);
extern void fn_803BC218(void);
extern void fn_803BC1F8(void);
extern void fn_803BBA60(void);
extern void fn_803BB7F8(ADXB adxb);
extern void fn_803BA81C(ADXB adxb);
extern void fn_803B8690(ADXB adxb);
extern void fn_803B86F4(ADXB adxb, s32 n);
extern void fn_803B8764(ADXB adxb, s32 n);
extern void fn_803BA904(ADXB adxb);
extern void fn_803BA950(ADXB adxb);
extern s32 fn_803BA99C(ADXB adxb, s32 ch);
extern s32 fn_803BA9AC(ADXB adxb);
extern s32 fn_803BA9B4(ADXB adxb);
extern s32 fn_803BA9BC(ADXB adxb);
extern s32 fn_803BA9C4(ADXB adxb);
extern s32 fn_803BA9CC(ADXB adxb);
extern s32 fn_803BA9E4(ADXB adxb);
extern s32 fn_803BA9EC(ADXB adxb);
extern s32 fn_803BA9F4(ADXB adxb);
extern s32 fn_803BA9FC(ADXB adxb);
extern s32 fn_803BAA04(ADXB adxb);
extern s32 fn_803BAA70(ADXB adxb);
extern s32 fn_803BAA98(ADXB adxb);
extern s32 fn_803BAAA0(ADXB adxb);
extern s32 fn_803BC334(u8 *hdr, s32 len, s16 *hdrlen);
extern s32 fn_803BAAA8(ADXB adxb);
extern void fn_803BAAB0(ADXB adxb, s32 (*func)(void *obj, s32 *a, s32 *b, s32 *c), void *obj);
extern s32 fn_803BAABC(ADXB adxb, u8 *buf, s32 len);
extern void fn_803BABD8(ADXB adxb);
extern void fn_803BA1EC(ADXB adxb);
extern s32 fn_803BA8FC(ADXB adxb);
extern s32 fn_803BA7C4(ADXB adxb);
extern s32 fn_803BA7CC(ADXB adxb);
extern void fn_803BA7D4(ADXB adxb);
extern void fn_803BA870(ADXB adxb);
extern void fn_803BA888(ADXB adxb, u8 *buf, s32 len);
extern ADXB fn_803BB84C(s32 nch, void *buf, s32 a, s32 b);
extern s32 fn_803BBAB4(void);
extern void fn_803BD01C(const char *msg1, const char *msg2);
extern void *memcpy(void *dst, const void *src, u32 n);
extern void fn_803CAEE4(SjChunk *src, s32 len, SjChunk *head, SjChunk *rest);
extern void *fn_803C9CA8(SJ sj);
extern s32 fn_803C9BFC(SJ sj);
extern s32 fn_803C9B50(SJ sj);

typedef struct AdxsjdObj {
    s8 used;          /* 0x00 */
    s8 stat;          /* 0x01 */
    s8 nch;           /* 0x02 */
    char f03;         /* 0x03 */
    ADXB adxb;        /* 0x04 */
    SJ sji;           /* 0x08 */
    SJ sjo[2];        /* 0x0C */
    SjChunk ck;       /* 0x14 */
    SjChunk cko[2];   /* 0x1C */
    s32 f2c;          /* 0x2C */
    s32 f30;          /* 0x30 */
    s32 f34;          /* 0x34 */
    s32 f38;          /* 0x38 */
    s32 f3c;          /* 0x3C */
    s32 f40;          /* 0x40 */
    s32 f44;          /* 0x44 */
    void (*f48)(s32 obj); /* 0x48 */
    s32 f4c;          /* 0x4C */
    void (*f50)(s32 obj, s32 ch, u8 *data, s32 len); /* 0x50 */
    s32 f54;          /* 0x54 */
    u8 f58[0x98 - 0x58]; /* 0x58 */
    s32 f98;          /* 0x98 */
    s32 f9c;          /* 0x9C */
    s32 fa0;          /* 0xA0 */
    s32 fa4;          /* 0xA4 */
} AdxsjdObj;

volatile s32 lbl_805A64B0 = 0;
void (*lbl_805A64B4)(ADXB adxb, s32 arg) = NULL;
AdxsjdObj lbl_805A64B8[16];

void fn_803B6464(AdxsjdObj *sjd) {
    fn_803BA904(sjd->adxb);
}

void fn_803B6488(AdxsjdObj *sjd) {
    fn_803BA950(sjd->adxb);
}

void *fn_803B64AC(AdxsjdObj *sjd) {
    return sjd->f58;
}

s32 fn_803B64B4(AdxsjdObj *sjd, s32 ch) {
    if (fn_803BA9B4(sjd->adxb) > 0 && (sjd->stat == 2 || sjd->stat == 3)) {
        return fn_803BA99C(sjd->adxb, ch);
    }
    return -0x80;
}

s32 fn_803B6524(AdxsjdObj *sjd) {
    if (fn_803BA9B4(sjd->adxb) > 0 && (sjd->stat == 2 || sjd->stat == 3)) {
        return fn_803BA9AC(sjd->adxb);
    }
    return 0;
}

s32 fn_803B6584(AdxsjdObj *sjd) {
    return fn_803BA9BC(sjd->adxb);
}

s32 fn_803B65A8(AdxsjdObj *sjd) {
    return fn_803BA9C4(sjd->adxb);
}

s32 fn_803B65CC(AdxsjdObj *sjd) {
    if (sjd == NULL) {
        return 0;
    }
    return fn_803BA9CC(sjd->adxb);
}

s32 fn_803B6600(AdxsjdObj *sjd) {
    return fn_803BA9E4(sjd->adxb);
}

s32 fn_803B6624(AdxsjdObj *sjd) {
    return fn_803BA9EC(sjd->adxb);
}

s32 fn_803B6648(AdxsjdObj *sjd) {
    return fn_803BA9F4(sjd->adxb);
}

s32 fn_803B666C(AdxsjdObj *sjd) {
    return fn_803BA9FC(sjd->adxb);
}

s32 fn_803B6690(AdxsjdObj *sjd) {
    return fn_803BAA04(sjd->adxb);
}

s32 fn_803B66B4(AdxsjdObj *sjd) {
    return fn_803BAA70(sjd->adxb);
}

s32 fn_803B66D8(AdxsjdObj *sjd) {
    return fn_803BAA98(sjd->adxb);
}

s32 fn_803B66FC(AdxsjdObj *sjd) {
    return fn_803BAAA0(sjd->adxb);
}

void fn_803B6720(AdxsjdObj *sjd, s32 v) {
    sjd->f44 = v;
}

void fn_803B6728(AdxsjdObj *sjd, s32 v) {
    sjd->f40 = v;
}

void fn_803B6730(AdxsjdObj *sjd, s32 v) {
    sjd->f3c = v;
}

void fn_803B6738(AdxsjdObj *sjd, void (*a)(s32 obj), s32 b) {
    sjd->f48 = a;
    sjd->f4c = b;
}

void fn_803B6744(AdxsjdObj *sjd, s32 v) {
    sjd->f9c = v;
}

void fn_803B674C(AdxsjdObj *sjd, s32 v) {
    sjd->f34 = v;
}

s32 fn_803B6754(AdxsjdObj *sjd) {
    return sjd->f2c;
}

s32 fn_803B675C(AdxsjdObj *sjd) {
    return sjd->f30;
}

void fn_803B67C0(AdxsjdObj *sjd);

void fn_803B6764(void) {
    s32 i;

    for (i = 0; i < 16; i++) {
        if (lbl_805A64B8[i].used == 1) {
            fn_803B67C0(&lbl_805A64B8[i]);
        }
    }
}

/* Hands the decoded samples on: the consumed input back to lane 0, the samples to lane 1. */
static inline void adxsjd_decode_end(AdxsjdObj *sjd) {
    ADXB adxb = sjd->adxb;
    SJ sji = sjd->sji;
    SjChunk ck;
    SjChunk rest;
    s32 n;
    s32 nbyte;
    s32 nsmpl;
    s32 i;

    n = fn_803BA9F4(adxb);
    nbyte = fn_803BA7CC(adxb);
    nsmpl = fn_803BA7C4(adxb);
    n -= sjd->f34;
    if (nsmpl < n) {
        n = nsmpl;
    }
    fn_803CAEE4(&sjd->ck, nbyte, &ck, &rest);
    sji->vtbl->f20(sji, 0, &ck);
    sji->vtbl->f1c(sji, 1, &rest);
    for (i = 0; i < fn_803BAA70(sjd->adxb); i++) {
        fn_803CAEE4(&sjd->cko[i], n * 2, &ck, &rest);
        if (sjd->f50 != NULL) {
            sjd->f50(sjd->f54, i, ck.data, ck.len);
        }
        sjd->sjo[i]->vtbl->f20(sjd->sjo[i], 1, &ck);
        sjd->sjo[i]->vtbl->f1c(sjd->sjo[i], 0, &rest);
    }
    sjd->f2c += n;
    sjd->f30 += nbyte;
    sjd->f34 += n;
    sjd->f40 += n;
    sjd->f44 += nbyte;
    fn_803BA7D4(adxb);
}

/* Counts what a format without a decode step went through. */
static inline void adxsjd_count(AdxsjdObj *sjd) {
    ADXB adxb = sjd->adxb;
    s32 n;
    s32 nbyte;
    s32 nsmpl;

    n = fn_803BA9F4(adxb);
    nbyte = fn_803BA7CC(adxb);
    nsmpl = fn_803BA7C4(adxb);
    n -= sjd->f34;
    if (nsmpl < n) {
        n = nsmpl;
    }
    sjd->f2c += n;
    sjd->f30 += nbyte;
    sjd->f34 += n;
}

void fn_803B6C6C(AdxsjdObj *sjd);
void adxsjd_decode_prep(AdxsjdObj *sjd);

void fn_803B67C0(AdxsjdObj *sjd) {
    SjChunk ck;
    SjChunk ck2;
    ADXB adxb;
    s32 i;
    s32 n;
    s32 m;
    s32 len;

    /* Silence for the outputs: pad samples from lane 0 to lane 1 of each output joint. */
    if (sjd->fa0 > 0) {
        fn_803BC218();
        n = sjd->fa0 * 2;
        for (i = 0; i < sjd->nch; i++) {
            sjd->sjo[i]->vtbl->f18(sjd->sjo[i], 0, 0x7FFFFFFF, &ck);
            n = (n < ck.len) ? n : ck.len;
            sjd->sjo[i]->vtbl->f1c(sjd->sjo[i], 0, &ck);
        }
        m = n / 2;
        len = m * 2;
        if (len > 0) {
            for (i = 0; i < sjd->nch; i++) {
                sjd->sjo[i]->vtbl->f18(sjd->sjo[i], 0, len, &ck);
                memset(ck.data, 0, len);
                sjd->sjo[i]->vtbl->f20(sjd->sjo[i], 1, &ck);
            }
            sjd->fa0 -= m;
        }
        fn_803BC1F8();
    }
    if (sjd->stat == 2) {
        adxb = sjd->adxb;
        if (fn_803BA8FC(adxb) == 0) {
            fn_803B6C6C(sjd);
        }
        fn_803BA1EC(adxb);
        if (fn_803BA8FC(adxb) == 3) {
            adxsjd_decode_end(sjd);
        }
        if (adxb->f98 == 10 || adxb->f98 == 20 || adxb->f98 == 11 || adxb->f98 == 12 || adxb->f98 == 15) {
            adxsjd_count(sjd);
        }
    } else if (sjd->stat == 1) {
        adxsjd_decode_prep(sjd);
    }
    /* Samples taken back out of the outputs: lane 1 to lane 0. */
    if (sjd->fa4 > 0) {
        fn_803BC218();
        n = sjd->fa4 * 2;
        for (i = 0; i < sjd->nch; i++) {
            sjd->sjo[i]->vtbl->f18(sjd->sjo[i], 1, 0x7FFFFFFF, &ck2);
            n = (n < ck2.len) ? n : ck2.len;
            sjd->sjo[i]->vtbl->f1c(sjd->sjo[i], 1, &ck2);
        }
        m = n / 2;
        len = m * 2;
        if (len > 0) {
            for (i = 0; i < sjd->nch; i++) {
                sjd->sjo[i]->vtbl->f18(sjd->sjo[i], 1, len, &ck2);
                sjd->sjo[i]->vtbl->f20(sjd->sjo[i], 0, &ck2);
            }
            sjd->fa4 -= m;
        }
        fn_803BC1F8();
    }
}

void fn_803B6C6C(AdxsjdObj *sjd) {
    ADXB adxb = sjd->adxb;
    SJ sji = sjd->sji;
    SjChunk rest;
    s16 hdrlen;
    s32 n;
    s32 len;
    s32 k;

    if (sjd->f3c >= 0 && sjd->f40 >= sjd->f3c && sjd->f48 != NULL) {
        sjd->f48(sjd->f4c);
    }
    if (sjd->f03 == 1 && sji->vtbl->f24(sji, 1) == 0) {
        sjd->stat = 3;
        return;
    }
    sji->vtbl->f18(sji, 1, 0x7FFFFFFF, &sjd->ck);
    if (fn_803BAAA0(adxb) == 0 && sjd->ck.len >= 4 && (u16)*(s16 *)sjd->ck.data == 0x8001) {
        sjd->stat = 3;
        if (fn_803BC334(sjd->ck.data, sjd->ck.len, &hdrlen) == 0) {
            if (hdrlen > sjd->ck.len) {
                sji->vtbl->f1c(sji, 1, &sjd->ck);
                return;
            }
            fn_803CAEE4(&sjd->ck, hdrlen, &sjd->ck, &rest);
            sji->vtbl->f20(sji, 0, &sjd->ck);
            sji->vtbl->f1c(sji, 1, &rest);
        }
        if (sjd->f9c != 0) {
            do {
                sji->vtbl->f18(sji, 1, 0x7FFFFFFF, &sjd->ck);
                len = sjd->ck.len;
                if (len == 0) {
                    return;
                }
                for (k = 0; k < len; k++) {
                    if ((s8)sjd->ck.data[k] != 0) {
                        break;
                    }
                }
                fn_803CAEE4(&sjd->ck, k, &sjd->ck, &rest);
                sji->vtbl->f20(sji, 0, &sjd->ck);
                sji->vtbl->f1c(sji, 1, &rest);
            } while (k >= len);
        }
        return;
    }
    if (sjd->f34 >= fn_803B6648(sjd)) {
        sjd->stat = 3;
        sji->vtbl->f1c(sji, 1, &sjd->ck);
        return;
    }
    n = fn_803B666C(sjd);
    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {
        sji->vtbl->f1c(sji, 1, &sjd->ck);
        return;
    }
    if (fn_803BAAA0(adxb) == 10) {
        sji->vtbl->f1c(sji, 1, &sjd->ck);
    }
    fn_803BA888(adxb, sjd->ck.data, sjd->ck.len);
    fn_803BA870(adxb);
}

s32 fn_803B6F84(void *obj, s32 *nsmpl, s32 *nfree, s32 *ntrap) {
    AdxsjdObj *sjd = (AdxsjdObj *)obj;
    SJ sj = sjd->sjo[0];
    s32 i;
    s32 n;

    for (i = 0; i < fn_803BAA70(sjd->adxb); i++) {
        sjd->sjo[i]->vtbl->f18(sjd->sjo[i], 0, 0x4000, &sjd->cko[i]);
    }
    *nsmpl = (sjd->cko[0].data - (u8 *)fn_803C9CA8(sj)) / 2;
    n = sjd->cko[0].len / 2;
    *nfree = (n < sjd->f38) ? n : sjd->f38;
    if (sjd->f3c >= 0) {
        *ntrap = sjd->f3c - sjd->f40;
    } else {
        *ntrap = 0x1FFFFFFF;
    }
    return fn_803BAAA8(sjd->adxb);
}

void adxsjd_decode_prep(AdxsjdObj *sjd) {
    ADXB adxb = sjd->adxb;
    SJ sji = sjd->sji;
    SjChunk ck;
    SjChunk rest;
    s32 k;
    s32 hdrlen;
    s32 type;

    sji->vtbl->f18(sji, 1, 0xC800, &ck);
    for (k = 0; k < ck.len; k++) {
        if ((s8)ck.data[k] != 0) {
            break;
        }
    }
    if (k % 2 == 1) {
        sji->vtbl->f1c(sji, 1, &ck);
        if (fn_803BBAB4() == 0) {
            fn_803BD01C("E04102501 adxsjd_decode_prep: ", "The data alignment is illegal.");
        }
        sjd->stat = 4;
        return;
    }
    fn_803CAEE4(&ck, k, &rest, &ck);
    sji->vtbl->f20(sji, 0, &rest);
    if (ck.len < 0x10) {
        sji->vtbl->f1c(sji, 1, &ck);
        return;
    }
    hdrlen = fn_803BAABC(adxb, ck.data, ck.len);
    if (hdrlen == 0 || hdrlen > ck.len) {
        sji->vtbl->f1c(sji, 1, &ck);
        return;
    }
    if (hdrlen < 0) {
        if (adxb->f9a != 0) {
            fn_803BABD8(adxb);
            hdrlen = 0;
        } else {
            sji->vtbl->f1c(sji, 1, &ck);
            if (fn_803BBAB4() == 0) {
                fn_803BD01C("E03010901 ADXB_DecodeHeader: ", "Can not decode this file format.");
            }
            sjd->stat = 4;
            return;
        }
    }
    sjd->f98 = hdrlen;
    if (fn_803BAAA0(adxb) == 4) {
        sjd->f03 = 1;
    }
    if (fn_803BAAA0(adxb) == 2) {
        memcpy(sjd->f58, ck.data, (ck.len < 0x40) ? ck.len : 0x40);
    }
    type = fn_803BAAA0(adxb);
    if (type == 10 || type == 11 || type == 12 || type == 20 || type == 15) {
        sji->vtbl->f1c(sji, 1, &ck);
    } else {
        fn_803CAEE4(&ck, hdrlen, &ck, &rest);
        sji->vtbl->f20(sji, 0, &ck);
        sji->vtbl->f1c(sji, 1, &rest);
    }
    if (adxb->fdc != NULL && lbl_805A64B4 != NULL) {
        lbl_805A64B4(adxb, adxb->f14);
    }
    sjd->stat = 2;
}

void fn_803B736C(AdxsjdObj *sjd) {
    fn_803BA81C(sjd->adxb);
    sjd->stat = 0;
}

void fn_803B73A4(AdxsjdObj *sjd) {
    sjd->f98 = 0;
    sjd->f2c = 0;
    sjd->f30 = 0;
    sjd->f34 = 0;
    sjd->f38 = 0x7FFFFFFF;
    sjd->f3c = -1;
    sjd->f40 = 0;
    sjd->f44 = 0;
    sjd->f03 = 0;
    sjd->fa0 = 0;
    sjd->fa4 = 0;
    sjd->stat = 1;
}

void fn_803B73EC(AdxsjdObj *sjd) {
    fn_803B8690(sjd->adxb);
}

void fn_803B7410(AdxsjdObj *sjd, s32 n) {
    sjd->f38 = n;
    fn_803B86F4(sjd->adxb, n);
}

void fn_803B7438(AdxsjdObj *sjd, s32 n) {
    sjd->sji = (SJ)n;
    fn_803B8764(sjd->adxb, n);
}

s32 fn_803B7460(AdxsjdObj *sjd) {
    return sjd->stat;
}

void fn_803B746C(AdxsjdObj *sjd) {
    if (sjd != NULL) {
        if (sjd->adxb != NULL) {
            ADXB adxb = sjd->adxb;
            sjd->adxb = NULL;
            fn_803BB7F8(adxb);
        }
        fn_803BC218();
        memset(sjd, 0, sizeof(AdxsjdObj));
        fn_803BC1F8();
    }
}

AdxsjdObj *fn_803B74C8(SJ sji, s32 nch, SJ *sjo) {
    void *buf;
    SJ sj = sjo[0];
    AdxsjdObj *sjd;
    s32 i;
    s32 a;
    s32 b;

    for (i = 0; i < 16; i++) {
        if (lbl_805A64B8[i].used == 0) {
            break;
        }
    }
    if (i == 16) {
        return NULL;
    }
    sjd = &lbl_805A64B8[i];
    buf = fn_803C9CA8(sj);
    a = fn_803C9BFC(sj) / 2;
    b = fn_803C9B50(sj) / 2;
    sjd->adxb = fn_803BB84C(nch, buf, a, a + b);
    if (sjd->adxb == NULL) {
        return NULL;
    }
    fn_803BAAB0(sjd->adxb, fn_803B6F84, sjd);
    sjd->sji = sji;
    sjd->nch = nch;
    for (i = 0; i < nch; i++) {
        sjd->sjo[i] = sjo[i];
    }
    sjd->stat = 0;
    sjd->f98 = 0;
    sjd->f2c = 0;
    sjd->f30 = 0;
    sjd->f34 = 0;
    sjd->f38 = 0x7FFFFFFF;
    sjd->f3c = -1;
    sjd->f40 = 0;
    sjd->f44 = 0;
    sjd->f03 = 0;
    sjd->fa0 = 0;
    sjd->fa4 = 0;
    sjd->f48 = NULL;
    sjd->f4c = 0;
    sjd->f50 = NULL;
    sjd->f54 = 0;
    sjd->used = 1;
    return sjd;
}

void fn_803B7760(void) {
    lbl_805A64B0--;
    if (lbl_805A64B0 == 0) {
        memset(lbl_805A64B8, 0, sizeof(lbl_805A64B8));
    }
}

void fn_803B77B0(void) {
    if (lbl_805A64B0 == 0) {
        fn_803BBA60();
        memset(lbl_805A64B8, 0, sizeof(lbl_805A64B8));
    }
    lbl_805A64B0++;
}
