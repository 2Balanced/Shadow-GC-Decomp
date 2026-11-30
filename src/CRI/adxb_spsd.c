/* CRI ADX: the ADXB decoder's SPSD (headered 16-bit PCM) support, 0x803BBAC4-0x803BBFE0 (rodata
 * 0x80514F30-0x80514F38: the "SPSD" tag). The header check and the header decoder are called by
 * ADXB_DecodeHeader, the block decoder by the ADXB decode dispatch (adxb.c). Functions keep their
 * fn_ symbols. */
#include "CRI/c1.h"

extern s32 fn_803A8DA8(const void *a, const void *b, u32 n); /* memcmp */
extern s32 fn_803C3E5C(void *adxpd);

static s32 fn_803BBEBC(u8 *hdr, s32 len, s16 *hdrlen, s8 *hdrtype, s8 *nbits, s8 *blklen, s8 *nch,
                       s32 *f14, s32 *f18, s32 *f10, s16 *f9c);

s32 fn_803BBAC4(u8 *hdr) {
    return fn_803A8DA8(hdr, "SPSD", 4) == 0;
}

void fn_803BBAF8(ADXB adxb) {
    u16 *src = (u16 *)adxb->f48;
    u16 *dst;
    u16 *dst2;
    s32 i;
    s32 n;

    if (adxb->stat == 1 && fn_803C3E5C(adxb->adxpd) == 0) {
        adxb->f78(adxb->f7c, &adxb->f68, &adxb->f6c, &adxb->f70);
        n = adxb->f60 - adxb->f68;
        if (n > adxb->f6c) {
            n = adxb->f6c;
        }
        if (n > adxb->f4c) {
            n = adxb->f4c;
        }
        dst = (u16 *)adxb->f5c + adxb->f68;
        if (adxb->nch == 2) {
            dst2 = (u16 *)adxb->f5c + (adxb->f64 + adxb->f68);
            for (i = 0; i < n; i++) {
                dst[i] = src[i * 2];
                dst2[i] = src[i * 2 + 1];
            }
        } else {
            for (i = 0; i < n; i++) {
                dst[i] = src[i];
            }
        }
        adxb->f90 = n;
        adxb->f94 = adxb->nch * (n * 2);
        adxb->stat = 2;
    }
    if (adxb->stat == 2) {
        adxb->f80(adxb->f84, adxb->f94, adxb->f90);
        adxb->stat = 3;
    }
}

s32 fn_803BBDD0(ADXB adxb, u8 *hdr, s32 len) {
    s16 hdrlen;

    adxb->f02 = 1;
    if (fn_803BBEBC(hdr, len, &hdrlen, &adxb->hdrtype, &adxb->nbits, &adxb->blklen, &adxb->nch,
                    &adxb->f14, &adxb->f18, &adxb->f10, &adxb->f9c) < 0) {
        return 0;
    }
    adxb->f1c = 0;
    adxb->f26 = 0;
    adxb->f24 = 0;
    adxb->f34 = 0;
    adxb->f30 = 0;
    adxb->f2c = 0;
    adxb->f28 = 0;
    adxb->f20 = 0;
    adxb->f50 = adxb->nch;
    adxb->f54 = adxb->blklen;
    adxb->f58 = adxb->f10;
    adxb->f5c = (s16 *)adxb->f3c;
    adxb->f60 = adxb->f40;
    adxb->f64 = adxb->f44;
    adxb->f8c = 0;
    adxb->f88 = 0;
    adxb->f98 = 2;
    return hdrlen;
}

static s32 fn_803BBEBC(u8 *hdr, s32 len, s16 *hdrlen, s8 *hdrtype, s8 *nbits, s8 *blklen, s8 *nch,
                       s32 *f14, s32 *f18, s32 *f10, s16 *f9c) {
    *hdrlen = hdr[7] << 4;
    *nch = (hdr[9] & 3) + 1;
    *f14 = *(u16 *)(hdr + 0x2A);
    switch (hdr[8]) {
    case 0:
        *nbits = 16;
        *blklen = *nch * 2;
        *f10 = 1;
        *f18 = *(s32 *)(hdr + 0xC) / 2;
        *f9c = 0;
        break;
    case 1:
        *nbits = 8;
        *blklen = *nch;
        *f10 = 1;
        *f18 = *(s32 *)(hdr + 0xC);
        *f9c = 1;
        break;
    case 2:
    case 3:
        *nbits = 4;
        *blklen = *nch;
        *f10 = 2;
        *f18 = *(s32 *)(hdr + 0xC) * 2;
        *f9c = 2;
        break;
    }
    *blklen = 2;
    *f10 = 1;
    *f18 = *(s32 *)(hdr + 0xC) / 2;
    *nbits = 16;
    *hdrtype = -1;
    return 0;
}
