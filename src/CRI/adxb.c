/* CRI ADX: ADXB, the ADX/WAV/AIFF/AU/SPSD block decoder, 0x803BA1EC-0x803BBAC4 (rodata
 * 0x805146A8-0x80514F30, bss 0x805A6F48-0x805A7EF0). The file also carries the key generator whose
 * banner opens its rodata ("SKG/GC Ver.0.64 Build:Feb 28 2005 15:48:53", then a table of primes
 * used to derive the ADX decryption key from a key string); it is expanded twice in the ADX header
 * decoder fn_803BAC88. Sixteen decoder handles of 0xF8 bytes; the decode dispatch; the ADX block
 * decoder; the accessors ADXSJD uses; ADXB_DecodeHeader (fn_803BAABC, which reports its own
 * failures through ADXSJD's message "E03010901 ADXB_DecodeHeader: Can not decode this file
 * format."); create, destroy and init. Functions keep their fn_ symbols.
 * NonMatching: fn_803BA2C8, fn_803BA638, fn_803BAABC, fn_803BABD8 and fn_803BAC88 (the decoders
 * and the header path with the key generator) are not written yet. */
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

volatile s32 lbl_805A6F48;
s32 lbl_805A6F4C[3];
void (*lbl_805A6F58)(ADXB adxb);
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
