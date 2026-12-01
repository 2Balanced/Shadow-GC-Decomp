/* CRI ADX: ADX header decoding, 0x803BC298-0x803BCB40 (rodata 0x80514F38-0x80514F80: the "(c)CRI"
 * copyright string and the float constants of the coefficient calculation). The header length for a
 * given copyright and alignment, the AHX/ADX magic checks, the version, loop, AINF and the
 * per-channel volume/pan fields, the sample-block decode used by ADXB, the search for the next
 * header, and the ADPCM prediction coefficients for a cutoff frequency (with the C library's inline
 * single-precision square root). The header check at the top is expanded in its callers.
 * Functions keep their fn_ symbols.
 * Matching. The pointer sums are written as integer additions, (u8 *)(ofs + (s32)hdr), which is
 * what gives retail's operand order. fn_803BC374 reads the AINF magic's four bytes into locals
 * under opt_propagation off: kept as locals they rank below the chunk pointer's temporary, so the
 * pointer is coloured first and takes r4 as in retail (traced with tools/alloctrace.py). */
#include "CRI/c1.h"

extern u32 strlen(const char *s);
extern void *memcpy(void *dst, const void *src, u32 n);
extern double cos(double x);
extern float lbl_805EDCC8[]; /* NaN (MSL's __float_nan) */

/* Retail addresses this file's constants one by one: GC/2.7 gives a section no pooled base when
 * the first object it emits there is weak (docs/research-notes.md, the CSD pooling blocker). An
 * unreferenced weak constant, which the linker drops, stands for whatever the original's headers
 * put first. */
__declspec(weak) extern const s32 adx_dcd_rodata_head = 0;

static inline s32 adx_ChkHdr(u8 *hdr, s32 len, u8 *ver) {
    if (len < 0x14) {
        return -1;
    }
    if (*(u16 *)hdr != 0x8000) {
        return -2;
    }
    if (*(s16 *)(hdr + 2) < 0x10) {
        return -1;
    }
    *ver = hdr[0x12];
    return 0;
}

/* C99 classification of a float (FP_NAN 1, FP_INFINITE 2, FP_ZERO 3, FP_NORMAL 4, FP_SUBNORMAL 5). */
static inline int adx_fpclassifyf(float x) {
    unsigned long bits = *(unsigned long *)&x;
    switch (bits & 0x7F800000) {
    case 0x7F800000:
        if (bits & 0x007FFFFF) {
            return 1;
        }
        return 2;
    case 0:
        if (bits & 0x007FFFFF) {
            return 5;
        }
        return 3;
    }
    return 4;
}

/* The C library's sqrtf: three Newton-Raphson steps, NaN below zero. */
static inline float adx_sqrtf(float x) {
    static const double _half = 0.5;
    static const double _three = 3.0;
    if (x > 0.0f) {
        double guess = __frsqrte((double)x);
        guess = _half * guess * (_three - guess * guess * x);
        guess = _half * guess * (_three - guess * guess * x);
        guess = _half * guess * (_three - guess * guess * x);
        return (float)(x * guess);
    }
    if (x < 0.0) {
        return lbl_805EDCC8[0];
    }
    if (adx_fpclassifyf(x) == 1) {
        return lbl_805EDCC8[0];
    }
    return x;
}

s32 fn_803BC298(s32 type, u32 len, u32 ofs, u32 align) {
    if (type == 0) {
        return (0x1B + len + strlen("(c)CRI") + ofs + align) / align * align - ofs;
    }
    return (0x33 + len + strlen("(c)CRI") + ofs + align) / align * align - ofs;
}

s32 fn_803BC334(u8 *hdr, s32 len, s16 *hdrlen) {
    if (len < 0x10) {
        return -1;
    }
    if (*(u16 *)hdr != 0x8001) {
        return -2;
    }
    *hdrlen = *(s16 *)(hdr + 2);
    *hdrlen += 4;
    return 0;
}

#pragma opt_propagation off
s32 fn_803BC374(u8 *hdr, s32 len, s32 *ainflen, u8 *dataid, s16 *defvol, s16 *defpan) {
    s32 ret;
    s32 need;
    s32 ofs;
    u8 *p;
    u8 ver;

    *ainflen = 0;
    ret = adx_ChkHdr(hdr, len, &ver);
    if (ret != 0) {
        return ret;
    }
    need = 0x3C;
    if (ver == 4) {
        need = 0x48;
    }
    if (len < need) {
        return -1;
    }
    if (*(u16 *)hdr != 0x8000) {
        return -2;
    }
    if (*(s16 *)(hdr + 2) < need - 4) {
        return -1;
    }
    ofs = 0x14;
    if (ver == 4) {
        ofs = 0x20;
    }
    p = (u8 *)(ofs + (s32)hdr);
    ofs += 4;
    if (*(s16 *)(p + 2) != 0) {
        ofs += 0x14;
    }
    p = (u8 *)((s32)hdr + ofs);
    {
        u32 b0 = p[0], b1 = p[1], b2 = p[2], b3 = p[3];
        if (((b0 << 24) | (b1 << 16) | (b2 << 8) | b3) != 0x41494E46) {
            return -2;
        }
    }
    *ainflen = *(s32 *)(p + 4);
    memcpy(dataid, p + 8, 0x10);
    p = (u8 *)(ofs + (s32)hdr);
    *defvol = *(s16 *)(p + 0x18);
    defpan[0] = *(s16 *)(p + 0x1C);
    defpan[1] = *(s16 *)(p + 0x1E);
    return 0;
}

#pragma opt_propagation reset
s32 fn_803BC4F4(u8 *hdr, s32 len, s32 *f0, s16 *f2, s16 *f6, s32 *f8, s32 *fc, s32 *f10, s32 *f14) {
    s32 ret;
    s32 need;
    s32 ofs;
    u8 ver;

    *f2 = 0;
    ret = adx_ChkHdr(hdr, len, &ver);
    if (ret != 0) {
        return ret;
    }
    need = 0x30;
    if (ver == 4) {
        need = 0x3C;
    }
    if (len < need) {
        return -1;
    }
    if (*(u16 *)hdr != 0x8000) {
        return -2;
    }
    if (*(s16 *)(hdr + 2) < need - 4) {
        return -1;
    }
    ofs = 0x14;
    if (ver == 4) {
        ofs = 0x20;
    }
    *f0 = *(s16 *)(hdr + ofs);
    hdr = (u8 *)(ofs + (s32)hdr);
    *f2 = *(s16 *)(hdr + 2);
    if (*f2 != 1) {
        return -2;
    }
    *f6 = *(s16 *)(hdr + 6);
    *f8 = *(s32 *)(hdr + 8);
    *fc = *(s32 *)(hdr + 0xC);
    *f10 = *(s32 *)(hdr + 0x10);
    *f14 = *(s32 *)(hdr + 0x14);
    return 0;
}

s32 fn_803BC610(u8 *hdr, s32 len, s16 *vol, s16 *pan) {
    u8 ver;

    if (adx_ChkHdr(hdr, len, &ver) != 0) {
        return -1;
    }
    if (ver >= 4) {
        if (len < 0x20) {
            return -1;
        }
        if (*(u16 *)hdr != 0x8000) {
            return -2;
        }
        if (*(s16 *)(hdr + 2) < 0x1C) {
            return -1;
        }
        vol[0] = *(u16 *)(hdr + 0x18);
        pan[0] = *(u16 *)(hdr + 0x1A);
        vol[1] = *(u16 *)(hdr + 0x1C);
        pan[1] = *(u16 *)(hdr + 0x1E);
    } else {
        pan[1] = 0;
        vol[1] = 0;
        pan[0] = 0;
        vol[0] = 0;
    }
    return 0;
}

s32 fn_803BC6E0(u8 *hdr, s32 len, u8 *ver, u8 *flag) {
    if (len < 0x14) {
        return -1;
    }
    if (*(u16 *)hdr != 0x8000) {
        return -2;
    }
    if (*(s16 *)(hdr + 2) < 0x10) {
        return -1;
    }
    *ver = hdr[0x12];
    *flag = hdr[0x13];
    return 0;
}

s32 fn_803BC730(u8 *hdr, s32 len, s16 *v) {
    if (len < 0x12) {
        return -1;
    }
    if (*(u16 *)hdr != 0x8000) {
        return -2;
    }
    if (*(s16 *)(hdr + 2) < 0xE) {
        return -1;
    }
    *v = *(u16 *)(hdr + 0x10);
    return 0;
}

s32 fn_803BC778(u8 *hdr, s32 len, s16 *hdrlen, s8 *type, s8 *nbits, s8 *blklen, s8 *nch, s32 *sfreq,
                s32 *nsmpl, s32 *blksmpl) {
    if (len < 0x10) {
        return -1;
    }
    if ((u16)((hdr[0] << 8) | hdr[1]) != 0x8000) {
        return -2;
    }
    *hdrlen = ((hdr[2] << 8) | hdr[3]) + 4;
    *type = hdr[4];
    *blklen = hdr[5];
    *nbits = hdr[6];
    *nch = hdr[7];
    *sfreq = (hdr[8] << 24) | (hdr[9] << 16) | (hdr[10] << 8) | hdr[11];
    *nsmpl = (hdr[12] << 24) | (hdr[13] << 16) | (hdr[14] << 8) | hdr[15];
    if (*nbits == 0) {
        *blksmpl = 0;
    } else {
        *blksmpl = (*blklen - 2) * 8 / *nbits;
    }
    return 0;
}

s32 fn_803BC868(u8 *buf, s32 len, s16 *ofs) {
    s32 i;
    s32 pos = 0x7FFFFFFF;

    for (i = 0; i < len - 1; i += 2, buf += 2) {
        if (*(u16 *)buf == 0x8000) {
            pos = (i < 0x7FFFFFFF) ? i : 0x7FFFFFFF;
            break;
        }
    }
    if (pos != 0x7FFFFFFF) {
        *ofs = pos;
        return 0;
    }
    *ofs = 0;
    return -1;
}

void fn_803BC8E4(s32 cutoff, s32 sfreq, s16 *k1, s16 *k2) {
    float x;
    float a;
    float b;
    float c;

    x = cos(6.2831855f * (float)cutoff / (float)sfreq);
    a = adx_sqrtf(2.0f) - x;
    b = adx_sqrtf(2.0f) - 1.0f;
    c = (a - adx_sqrtf((a + b) * (a - b))) / b;
    *k1 = (s16)(4096.0f * (2.0f * c));
    *k2 = (s16)(4096.0f * (-c * c));
}
