/* CRI ADX: ADXB, the ADX/WAV/AIFF/AU/SPSD block decoder, 0x803BA1EC-0x803BBAC4 (rodata
 * 0x805146A8-0x80514F30, bss 0x805A6F48-0x805A7EF0). The file also carries the key generator whose
 * banner opens its rodata ("SKG/GC Ver.0.64 Build:Feb 28 2005 15:48:53", then a table of primes
 * used to derive the ADX decryption key from a key string); it is expanded twice in the ADX header
 * decoder ADXB_DecodeHeaderAdx. Sixteen decoder handles of 0xF8 bytes; the decode dispatch; the ADX block
 * decoder; the accessors ADXSJD uses; ADXB_DecodeHeader (fn_803BAABC, which reports its own
 * failures through ADXSJD's message "E03010901 ADXB_DecodeHeader: Can not decode this file
 * format."); create, destroy and init. Functions keep their fn_ symbols.
 * NonMatching (34/37): fn_803BA2C8 (the ADX block decoder, ~59 rows: the frame-wrap copies and
 * the block counts take other saved registers) and fn_803BA638 (the decode start, ~63 rows:
 * GC/2.7 reassociates (f70 + (blk - 1)) and (total - pos - 1 + blk) where retail keeps the inner
 * sums) are near misses; ADXB_DecodeHeaderAdx (0x803BAC88, named by its own message, with the key
 * generator expanded twice) is not written yet. */
#include "CRI/c1.h"

extern void *memset(void *dst, int val, u32 n);
extern void fn_803B86C8(ADXB adxb);
extern void fn_803BBAF8(ADXB adxb);
extern void fn_803B879C(ADXB adxb);
extern void fn_803B9314(ADXB adxb);
extern void fn_803B7808(ADXB adxb);
extern void fn_803C3D54(void *adxpd);
extern void fn_803C3D6C(void *adxpd);
extern void fn_803C3EEC(void *adxpd, s32 *a, s32 *b);
extern void fn_803C3EB8(void *adxpd, s32 a, s32 b, s32 c);
extern void fn_803C3EC8(void *adxpd, s32 *a, s32 *b);
extern void fn_803C3E9C(void *adxpd, s16 *a, s16 *b, s16 *c);
extern void fn_803C3E64(void *adxpd);
extern void *fn_803C3F40(void);
extern void fn_803C4098(void);
extern s32 fn_803C3E5C(void *adxpd);
extern void fn_803C3C54(void *adxpd);
extern s32 fn_803C3D4C(void *adxpd);
extern void fn_803C3DA0(void *adxpd);
extern s32 fn_803C3DC0(void *adxpd, s16 *src, s32 n, s16 *dst, s16 *dst2);
extern s32 fn_803C3DF4(void *adxpd, s16 *src, s32 n, s16 *dst, s16 *dst2);
extern s32 fn_803C3E28(void *adxpd, s16 *src, s32 n, s16 *dst, s16 *dst2);
extern void fn_803BC218(void);
extern void fn_803BC1F8(void);
extern s32 fn_803BBAC4(u8 *hdr);
extern s32 fn_803BBDD0(ADXB adxb, u8 *hdr, s32 len);
extern s32 fn_803B7854(u8 *hdr);
extern s32 fn_803B833C(ADXB adxb, u8 *hdr, s32 len);
extern s32 fn_803B903C(u8 *hdr);
extern s32 fn_803B8EB8(ADXB adxb, u8 *hdr, s32 len);
extern s32 fn_803B9F7C(u8 *hdr);
extern s32 fn_803B9E04(ADXB adxb, u8 *hdr, s32 len);

/* The fields of an ADX decoder handle (adx_dhn.c) read here. */
typedef struct AdxbDecHn {
    u8 pad00[0x10];
    s32 result;     /* 0x10: decoded blocks */
    u8 pad14[0x20 - 0x14];
    s16 *p20;       /* 0x20 */
    s16 *p24;       /* 0x24 */
} AdxbDecHn;

volatile s32 lbl_805A6F48;
s32 lbl_805A6F4C[3];
void (*lbl_805A6F58)(ADXB adxb, s32 v, s16 *l, s16 *r);
void (*lbl_805A6F5C)(ADXB adxb);
s32 lbl_805A6F60[2];
volatile s32 lbl_805A6F68;
AdxbObj lbl_805A6F6C[16];

/* Never called, so the linker drops it. With small data off GC/2.7 lays out uninitialised globals
 * in the order the code first uses them; this gives retail's order. */
static void adxb_order(void) {
    lbl_805A6F48 = 0;
    lbl_805A6F4C[0] = 0;
    lbl_805A6F58 = NULL;
    lbl_805A6F5C = NULL;
    lbl_805A6F60[0] = 0;
    lbl_805A6F68 = 0;
    lbl_805A6F6C[0].used = 0;
}

void fn_803BA2C8(ADXB adxb);
void fn_803BA638(ADXB adxb);

static void adxb_cpy(s16 *dst, s16 *src, s32 n) {
    while (n-- > 0) {
        *dst++ = *src++;
    }
}

void fn_803BA1EC(ADXB adxb) {
    s32 n;

    if (adxb->f98 == 0) {
        fn_803BA2C8(adxb);
    } else if (adxb->f98 == 10) {
        fn_803B86C8(adxb);
    } else if (adxb->f98 == 2) {
        fn_803BBAF8(adxb);
    } else if (adxb->f98 == 3) {
        fn_803B879C(adxb);
    } else if (adxb->f98 == 4) {
        fn_803B9314(adxb);
    } else if (adxb->f98 == 1) {
        fn_803B7808(adxb);
    }
    if (adxb->ff0 != NULL) {
        s32 nsmpl;
        s32 cur;
        s32 prev;
        prev = adxb->fe8;
        cur = adxb->f94;
        nsmpl = adxb->f90;
        n = cur - prev;
        if (n < 0) {
            n = (0x7FFFFFFF - prev) + cur;
        }
        adxb->ff0(adxb->ff4, n, adxb->nch * (nsmpl * 2));
        adxb->fe8 = adxb->f94;
    }
}

void fn_803BA2C8(ADXB adxb) {
    s32 t;
    s32 n;
    s32 ofs;
    s32 nch;
    s32 nblk;
    s16 *buf;
    AdxbDecHn *pd;
    s32 pos;
    s32 blk;
    s32 i;
    s32 pad;
    s32 len;

    if (adxb->stat == 1 && fn_803C3E5C(adxb->adxpd) == 0) {
        adxb->f78(adxb->f7c, &adxb->f68, &adxb->f6c, &adxb->f70);
        fn_803BA638(adxb);
        adxb->stat = 2;
    }
    if (adxb->stat == 2) {
        fn_803C3C54(adxb->adxpd);
        if (fn_803C3E5C(adxb->adxpd) == 3) {
            if (adxb->fdc != NULL) {
                pd = adxb->adxpd;
                fn_803BC218();
                for (i = 0; i < pd->result * 32; i++) {
                    lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);
                }
                fn_803BC1F8();
            }
            blk = adxb->f58;
            nch = adxb->f54;
            pos = adxb->f68;
            buf = adxb->f5c;
            len = adxb->f40;
            ofs = adxb->f44;
            t = blk - 1;
            t = adxb->f70 + t;
            pad = (blk - 1) - t % blk;
            nblk = fn_803C3D4C(adxb->adxpd);
            n = nblk * blk / adxb->f50;
            if (t / blk * adxb->f50 <= nblk) {
                n -= pad;
            }
            adxb->f90 = n;
            adxb->f94 = nblk * nch;
            pos += n;
            if (pos >= len) {
                pos -= len;
                if (adxb->f50 == 2 || adxb->fdc != NULL) {
                    adxb_cpy(buf, buf + len, pos);
                    adxb_cpy(buf + ofs, buf + (ofs + len), pos);
                } else {
                    adxb_cpy(buf, buf + len, pos);
                }
            }
            fn_803C3D54(adxb->adxpd);
            adxb->f80(adxb->f84, adxb->f94, adxb->f90);
            adxb->stat = 3;
        }
    }
}

void fn_803BA638(ADXB adxb) {
    s32 blk = adxb->f58;
    s32 pos = adxb->f68;
    s32 total = adxb->f60;
    s32 nfree = adxb->f6c;
    s32 t;
    s32 nfill;
    s32 nrest;
    s32 pad;
    s32 n;
    void *pd;

    t = adxb->f70 + (blk - 1);
    nfill = t / blk;
    pad = (blk - 1) - t % blk;
    nrest = (total - pos - 1 + blk) / blk;
    n = adxb->f4c / adxb->f50;
    if (nfill < nrest && pos + nrest * blk - pad < total) {
        nrest++;
    }
    if (adxb->f70 < nfree) {
        nfree += pad;
    }
    if (n > nfree / blk) {
        n = nfree / blk;
    }
    if (n > nfill) {
        n = nfill;
    }
    if (n > nrest) {
        n = nrest;
    }
    if (adxb->f50 == 2) {
        pd = adxb->adxpd;
        fn_803C3DF4(pd, adxb->f48, n * 2, adxb->f5c + adxb->f68, adxb->f5c + adxb->f68 + adxb->f64);
        fn_803C3DA0(pd);
    } else if (adxb->fdc != NULL) {
        pd = adxb->adxpd;
        fn_803C3DC0(pd, adxb->f48, n, adxb->f5c + adxb->f68, adxb->f5c + adxb->f68 + adxb->f64);
        fn_803C3DA0(pd);
    } else {
        pd = adxb->adxpd;
        fn_803C3E28(pd, adxb->f48, n, adxb->f5c + adxb->f68, NULL);
        fn_803C3DA0(pd);
    }
}

s32 fn_803BA7C4(ADXB adxb) {
    return adxb->f90;
}

s32 fn_803BA7CC(ADXB adxb) {
    return adxb->f94;
}

void fn_803BA7D4(ADXB adxb) {
    if (adxb->stat == 3) {
        fn_803C3D54(adxb->adxpd);
        adxb->f8c = 0;
        adxb->stat = 0;
    }
}

void fn_803BA81C(ADXB adxb) {
    if (adxb->fdc != NULL) {
        lbl_805A6F5C(adxb);
    }
    fn_803C3D6C(adxb->adxpd);
    adxb->stat = 0;
}

void fn_803BA870(ADXB adxb) {
    if (adxb->stat == 0) {
        adxb->stat = 1;
    }
}

void fn_803BA888(ADXB adxb, s16 *buf, s32 len) {
    if (adxb->f98 == 0) {
        adxb->f48 = buf;
        adxb->f4c = len / adxb->blklen;
        adxb->f74 = 0;
    } else {
        adxb->f48 = buf;
        adxb->f4c = len / (adxb->nbits / 8 * adxb->nch);
        adxb->f74 = 0;
    }
    adxb->f90 = 0;
    adxb->f94 = 0;
    adxb->fec = 0;
    adxb->fe8 = 0;
}

s32 fn_803BA8FC(ADXB adxb) {
    return adxb->stat;
}

void fn_803BA904(ADXB adxb) {
    fn_803C3EEC(adxb->adxpd, &adxb->fac, &adxb->fb0);
    fn_803C3EB8(adxb->adxpd, adxb->fa6, adxb->fa8, adxb->faa);
}

void fn_803BA950(ADXB adxb) {
    fn_803C3EC8(adxb->adxpd, &adxb->fac, &adxb->fb0);
    fn_803C3E9C(adxb->adxpd, &adxb->fa6, &adxb->fa8, &adxb->faa);
}

s32 fn_803BA99C(ADXB adxb, s32 ch) {
    return adxb->fd6[ch];
}

s32 fn_803BA9AC(ADXB adxb) {
    return adxb->fd4;
}

s32 fn_803BA9B4(ADXB adxb) {
    return adxb->fc0;
}

s32 fn_803BA9BC(ADXB adxb) {
    return adxb->f34;
}

s32 fn_803BA9C4(ADXB adxb) {
    return adxb->f30;
}

s32 fn_803BA9CC(ADXB adxb) {
    if (adxb == NULL) {
        return 0;
    }
    return adxb->f2c;
}

s32 fn_803BA9E4(ADXB adxb) {
    return adxb->f28;
}

s32 fn_803BA9EC(ADXB adxb) {
    return adxb->f24;
}

s32 fn_803BA9F4(ADXB adxb) {
    return adxb->f18;
}

s32 fn_803BA9FC(ADXB adxb) {
    return adxb->f10;
}

s32 fn_803BAA04(ADXB adxb) {
    if (adxb->f98 == 0) {
        return 16;
    }
    if (adxb->f98 == 2) {
        if (adxb->f9c == 2) {
            return 4;
        }
        if (adxb->f9c == 1) {
            return 8;
        }
        return 16;
    }
    if (adxb->f98 == 1) {
        if (adxb->f9c == 2) {
            return 4;
        }
        return 16;
    }
    return 16;
}

s32 fn_803BAA70(ADXB adxb) {
    if (adxb->nch == 1 && adxb->fdc != NULL) {
        return 2;
    }
    return adxb->nch;
}

s32 fn_803BAA98(ADXB adxb) {
    return adxb->f14;
}

s32 fn_803BAAA0(ADXB adxb) {
    return adxb->f98;
}

s32 fn_803BAAA8(ADXB adxb) {
    return adxb->f3c;
}

void fn_803BAAB0(ADXB adxb, s32 (*func)(void *obj, s32 *a, s32 *b, s32 *c), void *obj) {
    adxb->f78 = func;
    adxb->f7c = obj;
}

s32 ADXB_DecodeHeaderAdx(ADXB adxb, u8 *hdr, s32 len);

s32 fn_803BAABC(ADXB adxb, u8 *hdr, s32 len) {
    adxb->fc0 = 0;
    adxb->fd4 = 0;
    adxb->fd6[0] = -0x80;
    adxb->fd6[1] = -0x80;
    memset(adxb->fc4, 0, sizeof(adxb->fc4));
    if (*(u16 *)hdr == 0x8000) {
        return ADXB_DecodeHeaderAdx(adxb, hdr, len);
    }
    if (fn_803BBAC4(hdr) != 0) {
        return fn_803BBDD0(adxb, hdr, len);
    }
    if (fn_803B7854(hdr) != 0) {
        return fn_803B833C(adxb, hdr, len);
    }
    if (fn_803B903C(hdr) != 0) {
        return fn_803B8EB8(adxb, hdr, len);
    }
    if (fn_803B9F7C(hdr) != 0) {
        return fn_803B9E04(adxb, hdr, len);
    }
    return -1;
}

void fn_803BABD8(ADXB adxb) {
    adxb->f02 = 1;
    adxb->f14 = 48000;
    adxb->nch = 2;
    adxb->nbits = 16;
    adxb->f18 = 0x7FFFFFFF;
    adxb->blklen = 0x7F;
    adxb->f10 = 0x400;
    adxb->f98 = adxb->f9a;
    adxb->f50 = adxb->nch;
    adxb->f54 = adxb->blklen;
    adxb->f58 = adxb->f10;
    adxb->f5c = (s16 *)adxb->f3c;
    adxb->f60 = adxb->f40;
    adxb->f64 = adxb->f44;
    adxb->f8c = 0;
    adxb->f1c = 0;
    adxb->f24 = 0;
    adxb->f26 = 0;
    adxb->f20 = 0;
    adxb->f28 = 0;
    adxb->f2c = 0;
    adxb->f30 = 0;
    adxb->f34 = 0;
    adxb->f88 = 0;
}

void fn_803BB7F8(ADXB adxb) {
    void *adxpd;

    if (adxb != NULL) {
        adxpd = adxb->adxpd;
        adxb->adxpd = NULL;
        fn_803C3E64(adxpd);
        memset(adxb, 0, sizeof(AdxbObj));
        adxb->used = 0;
    }
}

static void fn_803BBA14(ADXB adxb, s32 id, s32 n);
static s32 fn_803BBA30(ADXB adxb, s32 *a, s32 *b, s32 *c);

ADXB fn_803BB84C(s32 a, s32 b, s32 c, s32 d) {
    ADXB adxb;
    s32 i;

    for (i = 0; i < 16; i++) {
        if (lbl_805A6F6C[i].used == 0) {
            break;
        }
    }
    if (i == 16) {
        return NULL;
    }
    adxb = &lbl_805A6F6C[i];
    memset(adxb, 0, sizeof(AdxbObj));
    adxb->used = 1;
    adxb->adxpd = fn_803C3F40();
    if (adxb->adxpd == NULL) {
        fn_803BB7F8(adxb);
        return NULL;
    }
    adxb->f38 = a;
    adxb->f3c = b;
    adxb->f40 = c;
    adxb->f44 = d;
    adxb->f78 = (s32 (*)(void *, s32 *, s32 *, s32 *))fn_803BBA30;
    adxb->f7c = adxb;
    adxb->f80 = (void (*)(void *, s32, s32))fn_803BBA14;
    adxb->f84 = adxb;
    adxb->fc0 = 0;
    adxb->fd4 = 0;
    adxb->fd6[0] = -0x80;
    adxb->fd6[1] = -0x80;
    memset(adxb->fc4, 0, sizeof(adxb->fc4));
    return adxb;
}

static void fn_803BBA14(ADXB adxb, s32 id, s32 n) {
    adxb->f8c += n;
    adxb->f88 += n;
}

static s32 fn_803BBA30(ADXB adxb, s32 *a, s32 *b, s32 *c) {
    *a = adxb->f8c;
    *b = adxb->f40 - adxb->f8c;
    *c = adxb->f18 - adxb->f88;
    return adxb->f3c;
}

void fn_803BBA60(void) {
    fn_803C4098();
    lbl_805A6F48++;
    memset(lbl_805A6F6C, 0, sizeof(lbl_805A6F6C));
    lbl_805A6F68 = 0;
}

s32 fn_803BBAB4(void) {
    return lbl_805A6F68;
}
