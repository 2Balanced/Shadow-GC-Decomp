/* CRI ADX: the ADXB decoder's AIFF support, 0x803B879C-0x803B9314 (rodata 0x80514688-0x80514698:
 * "FORM", "AIFF"). The decode dispatch, the 8-bit and the byte-swapping 16-bit block decoders,
 * the header decoder, the FORM/AIFF check and the chunk parser (COMM/SSND, the 80-bit sample rate).
 * The chunk fields are read as little-endian words and swapped (macros below).
 * Matching (6/6, linked since wave 56). fn_803B8B08 matches with each stereo sample read into
 * one u16 variable that both swaps share ((s << 8) | (s >> 8)): GC/2.7 then shifts the last of
 * the eight unrolled copies with rlwinm, as retail does (adxb_au.c's fn_803B9A54 is the same loop).
 * fn_803B90A4, the chunk parser: wave 53 took it from 91 to 23 rows with
 * '#pragma opt_propagation off' (the tag's gather then stays where it is assigned, ahead of the
 * size, instead of being sunk into its compare, in the header and in the loop) and the end
 * written p + size - 4. Wave 54 (23 -> 17 rows): the 16-bit channel and bit counts are read with
 * the high byte in a kept s32 local `hi` (only opt_propagation off keeps it) and the low byte
 * masked, ((u16)hi << 8) | (p[0] & 0xFF) in the other order: GC/2.7 then masks the shifted value
 * (rlwinm 8,8,23) and inserts the low byte (rlwimi 0,24,31) as retail does; with p[1] read in
 * place it inserts the high byte into the low one in every spelling. Wave 56 (17 -> 0 rows): the
 * SSND chunk's offset is gathered into a variable of its own (`ofs`) and swapped in place. In
 * `size`, a later web of a variable used throughout, the copy from the back end's gather was
 * coalesced and the gather took the web's early index; as the first web of `ofs` the copy is not
 * coalesced, the gather keeps its back-end index and is coloured before the p[2]/p[3] loads
 * (r12, then r31/r30 for the loads, which also hands the COMM sample rate's gather and swap
 * retail's r30/r31), and `ofs` then takes the same r12, so the copy disappears.
 * probes/CRI_adxb_aiff_w53C3.py, probes/CRI_adxb_aiff_w54C3*.py, probes/CRI_adxb_aiff_w56C3.py. */
#include "CRI/c1.h"

extern s32 fn_803A8DA8(const void *a, const void *b, u32 n); /* memcmp */
extern s32 fn_803C3E5C(void *adxpd);

/* The chunk fields are read as little-endian words and swapped, as on the library's other hosts. */
#define AIFF_RD16(p) ((p)[0] | ((p)[1] << 8))
#define AIFF_RD32(p) ((p)[0] | ((p)[1] << 8) | ((p)[2] << 16) | ((p)[3] << 24))
#define AIFF_SWAP16(x) ((((x) >> 8) & 0xFF) | (((x) & 0xFF) << 8))
#define AIFF_SWAP32(x) ((((x) >> 24) & 0xFF) | (((x) >> 8) & 0xFF00) | (((x) << 8) & 0xFF0000) | ((x) << 24))

void fn_803B87D0(ADXB adxb);
void fn_803B8B08(ADXB adxb);
u8 *fn_803B90A4(u8 *hdr, s32 *sfreq, s32 *nch, s32 *nbits, s32 *nsmpl);

void fn_803B879C(ADXB adxb) {
    if (adxb->f9c == 1) {
        fn_803B87D0(adxb);
    } else {
        fn_803B8B08(adxb);
    }
}

void fn_803B87D0(ADXB adxb) {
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

void fn_803B8B08(ADXB adxb) {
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

s32 fn_803B8EB8(ADXB adxb, u8 *hdr, s32 len) {
    s32 nsmpl;
    s32 nbits;
    s32 nch;
    s32 sfreq;
    u8 *data;
    s16 hdrlen;
    s32 ret;

    adxb->f02 = 1;
    if (len < 0x1000) {
        hdrlen = 0;
        ret = -1;
    } else {
        data = fn_803B90A4(hdr, &sfreq, &nch, &nbits, &nsmpl);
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
    adxb->f98 = 3;
    if (adxb->nbits == 8) {
        adxb->f9c = 1;
    } else {
        adxb->f9c = 0;
    }
    return hdrlen;
}

s32 fn_803B903C(u8 *hdr) {
    if (fn_803A8DA8(hdr, "FORM", 4) == 0 && fn_803A8DA8(hdr + 8, "AIFF", 4) == 0) {
        return 1;
    }
    return 0;
}

#pragma opt_propagation off
u8 *fn_803B90A4(u8 *hdr, s32 *sfreq, s32 *nch, s32 *nbits, s32 *nsmpl) {
    u8 *p;
    u8 *end;
    u8 *data;
    s32 comm;
    s32 ssnd;
    u32 tag;
    u32 type;
    s32 size;
    u32 ofs; /* the SSND chunk's offset field */
    u16 expo;
    u16 mant;
    s32 hi; /* the high byte of a 16-bit field */

    p = hdr + 12;
    comm = 0;
    ssnd = 0;
    tag = AIFF_RD32(hdr);
    size = AIFF_RD32(hdr + 4);
    size = AIFF_SWAP32(size);
    type = AIFF_RD32(hdr + 8);
    data = NULL;
    if (tag != 0x4D524F46) {
        return NULL;
    }
    if (type != 0x46464941) {
        return NULL;
    }
    end = p + size - 4;
    while (p < end) {
        tag = AIFF_RD32(p);
        size = AIFF_RD32(p + 4);
        size = AIFF_SWAP32(size);
        p += 8;
        switch (tag) {
        case 0x4D4D4F43:
            if (comm == 0) {
                if (size < 0x12) {
                    return NULL;
                }
                comm = 1;
                hi = p[1];
                *nch = (p[0] & 0xFF) | ((u16)hi << 8);
                *nch = AIFF_SWAP16(*nch);
                *nsmpl = AIFF_RD32(p + 2);
                *nsmpl = AIFF_SWAP32(*nsmpl);
                hi = p[7];
                *nbits = (p[6] & 0xFF) | ((u16)hi << 8);
                *nbits = AIFF_SWAP16(*nbits);
                expo = AIFF_RD16(p + 8);
                expo = AIFF_SWAP16(expo);
                mant = AIFF_RD16(p + 10);
                mant = AIFF_SWAP16(mant);
                p += 18;
                *sfreq = mant >> (0x400E - expo);
                if (ssnd != 0) {
                    return data;
                }
            }
            break;
        case 0x444E5353:
            if (ssnd == 0) {
                ssnd = 1;
                ofs = AIFF_RD32(p);
                ofs = AIFF_SWAP32(ofs);
                p += 4;
                data = p + ofs;
                if (comm != 0) {
                    return data;
                }
            }
            break;
        default:
            p += (size + 1) & ~1;
            break;
        }
    }
    return data;
}
#pragma opt_propagation reset
