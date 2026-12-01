/* CRI ADX: the ADXB decoder's Sun/NeXT AU (".snd") support, 0x803B9314-0x803BA1EC (rodata
 * 0x80514698-0x805146A8: ".snd", ".sd"; data 0x80568A40-0x80568C40: the 256-entry mu-law table).
 * The decode dispatch, three block decoders (mu-law, 8-bit, byte-swapping 16-bit), the header
 * decoder, the check and its parser.
 * Matching. fn_803B9A54's stereo loop reads each sample into one u16 variable that both swaps
 * share: GC/2.7 then shifts the last of the eight unrolled copies with rlwinm where the other
 * copies have srawi, as retail does (adxb_aiff.c's fn_803B8B08 is the same loop). */
#include "CRI/c1.h"

extern s32 fn_803A8DA8(const void *a, const void *b, u32 n); /* memcmp */
extern s32 fn_803C3E5C(void *adxpd);

#define AU_RD32(p) ((p)[0] | ((p)[1] << 8) | ((p)[2] << 16) | ((p)[3] << 24))
#define AU_SWAP32(x) ((((x) >> 24) & 0xFF) | (((x) >> 8) & 0xFF00) | (((x) << 8) & 0xFF0000) | ((x) << 24))

/* mu-law to 16-bit linear. */
s16 lbl_80568A40[256] = {
    -32124, -31100, -30076, -29052, -28028, -27004, -25980, -24956,
    -23932, -22908, -21884, -20860, -19836, -18812, -17788, -16764,
    -15996, -15484, -14972, -14460, -13948, -13436, -12924, -12412,
    -11900, -11388, -10876, -10364, -9852, -9340, -8828, -8316,
    -7932, -7676, -7420, -7164, -6908, -6652, -6396, -6140,
    -5884, -5628, -5372, -5116, -4860, -4604, -4348, -4092,
    -3900, -3772, -3644, -3516, -3388, -3260, -3132, -3004,
    -2876, -2748, -2620, -2492, -2364, -2236, -2108, -1980,
    -1884, -1820, -1756, -1692, -1628, -1564, -1500, -1436,
    -1372, -1308, -1244, -1180, -1116, -1052, -988, -924,
    -876, -844, -812, -780, -748, -716, -684, -652,
    -620, -588, -556, -524, -492, -460, -428, -396,
    -372, -356, -340, -324, -308, -292, -276, -260,
    -244, -228, -212, -196, -180, -164, -148, -132,
    -120, -112, -104, -96, -88, -80, -72, -64,
    -56, -48, -40, -32, -24, -16, -8, 0,
    32124, 31100, 30076, 29052, 28028, 27004, 25980, 24956,
    23932, 22908, 21884, 20860, 19836, 18812, 17788, 16764,
    15996, 15484, 14972, 14460, 13948, 13436, 12924, 12412,
    11900, 11388, 10876, 10364, 9852, 9340, 8828, 8316,
    7932, 7676, 7420, 7164, 6908, 6652, 6396, 6140,
    5884, 5628, 5372, 5116, 4860, 4604, 4348, 4092,
    3900, 3772, 3644, 3516, 3388, 3260, 3132, 3004,
    2876, 2748, 2620, 2492, 2364, 2236, 2108, 1980,
    1884, 1820, 1756, 1692, 1628, 1564, 1500, 1436,
    1372, 1308, 1244, 1180, 1116, 1052, 988, 924,
    876, 844, 812, 780, 748, 716, 684, 652,
    620, 588, 556, 524, 492, 460, 428, 396,
    372, 356, 340, 324, 308, 292, 276, 260,
    244, 228, 212, 196, 180, 164, 148, 132,
    120, 112, 104, 96, 88, 80, 72, 64,
    56, 48, 40, 32, 24, 16, 8, 0,
};

void fn_803B9358(ADXB adxb);
void fn_803B971C(ADXB adxb);
void fn_803B9A54(ADXB adxb);
u8 *fn_803B9FE4(u8 *hdr, s32 len, s32 *sfreq, s32 *nch, s32 *nbits, s32 *nsmpl, s32 *type);

void fn_803B9314(ADXB adxb) {
    if (adxb->f9c == 2) {
        fn_803B9358(adxb);
    } else if (adxb->f9c == 1) {
        fn_803B971C(adxb);
    } else {
        fn_803B9A54(adxb);
    }
}

void fn_803B9358(ADXB adxb) {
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
                dst[i] = lbl_80568A40[src[i * 2]];
                dst2[i] = lbl_80568A40[src[i * 2 + 1]];
            }
        } else {
            for (i = 0; i < n; i++) {
                dst[i] = lbl_80568A40[src[i]];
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

void fn_803B971C(ADXB adxb) {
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
                dst[i] = src[i * 2] << 8;
                dst2[i] = src[i * 2 + 1] << 8;
            }
        } else {
            for (i = 0; i < n; i++) {
                dst[i] = src[i] << 8;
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

void fn_803B9A54(ADXB adxb) {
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
                u16 a;
                a = src[i * 2];
                dst[i] = (a << 8) | (a >> 8);
                a = src[i * 2 + 1];
                dst2[i] = (a << 8) | (a >> 8);
            }
        } else {
            for (i = 0; i < n; i++) {
                dst[i] = (src[i] >> 8) | (src[i] << 8);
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

s32 fn_803B9E04(ADXB adxb, u8 *hdr, s32 len) {
    s32 type;
    s32 nsmpl;
    s32 nbits;
    s32 nch;
    s32 sfreq;
    u8 *data;
    s16 hdrlen;
    s32 ret;

    adxb->f02 = 1;
    if (len < 8) {
        hdrlen = 0;
        ret = -1;
    } else {
        data = fn_803B9FE4(hdr, len, &sfreq, &nch, &nbits, &nsmpl, &type);
        if (data == NULL) {
            ret = -1;
        } else if ((hdrlen = data - hdr) <= 0) {
            ret = -1;
        } else {
            adxb->f14 = sfreq;
            adxb->nch = nch;
            adxb->nbits = nbits;
            adxb->f18 = nsmpl;
            adxb->hdrtype = -1;
            adxb->blklen = adxb->nch * adxb->nbits / 8;
            adxb->f10 = 1;
            ret = 0;
        }
    }
    if (ret < 0) {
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
    adxb->f98 = 4;
    adxb->f9c = type;
    return hdrlen;
}

s32 fn_803B9F7C(u8 *hdr) {
    if (fn_803A8DA8(hdr, ".snd", 4) == 0 || fn_803A8DA8(hdr, ".sd", 4) == 0) {
        return 1;
    }
    return 0;
}

u8 *fn_803B9FE4(u8 *hdr, s32 len, s32 *sfreq, s32 *nch, s32 *nbits, s32 *nsmpl, s32 *type) {
    s32 tag;
    s32 ofs;
    s32 size;
    s32 enc;

    tag = AU_RD32(hdr);
    if (tag != 0x0064732E && tag != 0x646E732E) {
        return NULL;
    }
    ofs = AU_RD32(hdr + 4);
    ofs = AU_SWAP32(ofs);
    if (ofs > len) {
        return NULL;
    }
    size = AU_RD32(hdr + 8);
    enc = AU_RD32(hdr + 0xC);
    enc = AU_SWAP32(enc);
    size = AU_SWAP32(size);
    switch (enc) {
    case 1:
        *type = 2;
        *nbits = 8;
        break;
    case 2:
        *type = 1;
        *nbits = 8;
        break;
    case 3:
        *type = 0;
        *nbits = 16;
        break;
    default:
        return NULL;
    }
    *sfreq = AU_RD32(hdr + 0x10);
    *sfreq = AU_SWAP32(*sfreq);
    *nch = AU_RD32(hdr + 0x14);
    *nch = AU_SWAP32(*nch);
    if (*type == 2) {
        *nsmpl = size / *nch;
    } else if (*type == 1) {
        *nsmpl = size / *nch;
    } else if (*type == 0) {
        *nsmpl = size / 2 / *nch;
    } else {
        *nsmpl = 0x7FFF0000;
    }
    return hdr + ofs;
}
