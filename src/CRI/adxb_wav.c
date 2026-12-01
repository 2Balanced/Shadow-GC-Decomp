/* CRI ADX: the ADXB decoder's RIFF/WAVE support, 0x803B7808-0x803B8690 (rodata 0x80514668-0x80514688:
 * "fmt ", "data", "RIFF", "WAVE"; data 0x80568A38-0x80568A40: the two chunk-tag pointers). The
 * decode dispatch on the sample format, three PCM block decoders (16-bit through sthbrx, 8-bit,
 * 4-bit), the header check and the header decoder with its chunk walker (stmw r18).
 * Matching. fn_803B8428, the chunk walker, keeps the data chunk's address in a local under
 * '#pragma opt_propagation off' (with propagation GC/2.7 reassociates it to (hdr + 4) + i) and
 * reads the size before it stores the header length; the swaps are a macro whose 16-bit form
 * takes the high byte first. */
#include "CRI/c1.h"

extern s32 fn_803A8DA8(const void *a, const void *b, u32 n); /* memcmp */
extern s32 fn_803C3E5C(void *adxpd);

#define ADXB_SWAP16(x) ((((x) & 0xFF) << 8) | (((x) >> 8) & 0xFF))
#define ADXB_SWAP16R(x) ((((x) >> 8) & 0xFF) | (((x) & 0xFF) << 8))
#define ADXB_SWAP32(x) ((((x) >> 24) & 0xFF) | (((x) >> 8) & 0xFF00) | (((x) << 8) & 0xFF0000) | ((x) << 24))

/* A RIFF chunk header. */
typedef struct AdxbWavChunk {
    char tag[4];
    u32 size;
} AdxbWavChunk;

char *lbl_80568A38 = "fmt ";
char *lbl_80568A3C = "data";

void fn_803B78BC(ADXB adxb);
void fn_803B7C6C(ADXB adxb);
void fn_803B8010(ADXB adxb);
s32 fn_803B8428(u8 *hdr, s32 len, s16 *hdrlen, s8 *hdrtype, s8 *nbits, s8 *blklen, s8 *nch,
                s32 *sfreq, s32 *nsmpl, s32 *f10, s16 *f9c);

void fn_803B7808(ADXB adxb) {
    if (adxb->f9c == 2) {
        fn_803B78BC(adxb);
    } else if (adxb->f9c == 1) {
        fn_803B7C6C(adxb);
    } else if (adxb->f9c == 0) {
        fn_803B8010(adxb);
    }
}

s32 fn_803B7854(u8 *hdr) {
    if (fn_803A8DA8(hdr, "RIFF", 4) == 0 && fn_803A8DA8(hdr + 8, "WAVE", 4) == 0) {
        return 1;
    }
    return 0;
}

void fn_803B78BC(ADXB adxb) {
    u8 *src = (u8 *)adxb->f48;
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
                dst[i] = src[i * 4] | (src[i * 4 + 2] << 8);
                dst2[i] = src[i * 4 + 1] | (src[i * 4 + 3] << 8);
            }
        } else {
            for (i = 0; i < n; i++) {
                dst[i] = src[i * 2] | (src[i * 2 + 1] << 8);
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

void fn_803B7C6C(ADXB adxb) {
    u8 *src = (u8 *)adxb->f48;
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
                dst[i] = (u8)(src[i * 2] - 0x80) << 8;
                dst2[i] = (u8)(src[i * 2 + 1] - 0x80) << 8;
            }
        } else {
            for (i = 0; i < n; i++) {
                dst[i] = (u8)(src[i] - 0x80) << 8;
            }
        }
        adxb->f90 = n;
        adxb->f94 = n * adxb->nch;
        adxb->stat = 2;
    }
    if (adxb->stat == 2) {
        adxb->f80(adxb->f84, adxb->f94, adxb->f90);
        adxb->stat = 3;
    }
}

void fn_803B8010(ADXB adxb) {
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
                dst[i] = ADXB_SWAP16(src[i * 2]);
                dst2[i] = ADXB_SWAP16(src[i * 2 + 1]);
            }
        } else {
            for (i = 0; i < n; i++) {
                dst[i] = ADXB_SWAP16(src[i]);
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

s32 fn_803B833C(ADXB adxb, u8 *hdr, s32 len) {
    s16 hdrlen;

    adxb->f02 = 1;
    if (fn_803B8428(hdr, len, &hdrlen, &adxb->hdrtype, &adxb->nbits, &adxb->blklen, &adxb->nch,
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
    adxb->f98 = 1;
    return hdrlen;
}

#pragma opt_propagation off
s32 fn_803B8428(u8 *hdr, s32 len, s16 *hdrlen, s8 *hdrtype, s8 *nbits, s8 *blklen, s8 *nch,
                s32 *sfreq, s32 *nsmpl, s32 *f10, s16 *f9c) {
    s32 i;
    u8 *fmt;
    u8 *data;
    u32 size;

    for (i = 0; i < len; i++) {
        if (fn_803A8DA8(hdr + i, lbl_80568A38, 4) == 0) {
            break;
        }
    }
    if (i == len) {
        return -1;
    }
    if (i % 4 != 0) {
        return -1;
    }
    fmt = (u8 *)(i + (s32)hdr);
    if ((s16)ADXB_SWAP16R(*(u16 *)(fmt + 8)) > 1) {
        return -1;
    }
    for (i = 0; i < len; i++) {
        if (fn_803A8DA8(hdr + i, lbl_80568A3C, 4) == 0) {
            break;
        }
    }
    if (i == len) {
        return -1;
    }
    data = (u8 *)(i + (s32)hdr);
    size = ADXB_SWAP32(*(u32 *)(data + 4));
    *hdrlen = i + 8;
    *hdrtype = -1;
    *sfreq = ADXB_SWAP32(*(u32 *)(fmt + 0xC));
    *nch = ADXB_SWAP16R(*(u16 *)(fmt + 0xA));
    *nbits = ADXB_SWAP16R(*(u16 *)(fmt + 0x16));
    *blklen = ADXB_SWAP16R(*(u16 *)(fmt + 0x14));
    *nsmpl = (s32)size / *blklen;
    *f10 = 1;
    if (*nbits == 16) {
        *f9c = 0;
    } else if (*nbits == 8) {
        *f9c = 1;
    } else if (*nbits == 4) {
        *blklen = *nch * 2;
        *f10 = 4;
        *nsmpl = (s32)size / 2 / *nch;
        *nbits = 16;
        *f9c = 2;
    }
    if (*nbits == 0) {
        return -1;
    }
    if (*blklen == 0) {
        return -1;
    }
    if (*nch <= 0 || *nch > 2) {
        return -1;
    }
    if (*sfreq == 0) {
        return -1;
    }
    return 0;
}
