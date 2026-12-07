/* Sofdec SFX Z (depth) handles and the Z conversions (sfxcnv_CnvZbitToCft, sfxcnv_CnvFrmZcmn,
 * SFX_CnvFrmZcmn, SFXZ_SetZclip in its messages, and the ZMFSIZE/ZMFDATA/ZMHDR/ZMVFRM tags),
 * 0x803D163C..0x803D27DC (9 functions), .rodata 0x80518058..0x80518198, .bss
 * 0x805C4410..0x805C4680. 0x803D2710 creates a SfxZHn; the file ends with its finish (0x803D2790)
 * and init (0x803D2794).
 *
 * Written from the retail code; the messages name functions that are expanded into others, so
 * the functions keep their fn_ names. C, built with cflags_cri_adx (functions in definition order).
 *
 * Matching (wave 52). The pool's order: uncalled stand-ins first (the messages of
 * sfxcnv_CnvZbitToCft, SFX_CnvFrmZcmn and SFXZ_SetZclip with the 0.0f and -14.0f they pool), then
 * the 32-bit and 16-bit depth conversions as separate uncalled functions: GC/2.7 pools a function's
 * literals when it parses it and the unsigned-to-double constant when it generates its code, so
 * retail's 1.0, 16777215.0, 2147483647.0, 0x4330 constant, 65535.0 is the order of two functions
 * compiled one after the other. fn_803D163C does the same work with its own locals (the 16-bit and
 * 32-bit blocks have separate variables; one set shared between them colours the 32-bit block's
 * floats differently). The ramp's step `(hi - lo) / 207` is written inside the loop (hoisted behind
 * the loop's entry test, as retail has it) and the lo stretch 9..16 uses an int counter (no entry
 * test).
 *
 * Wave 52: the Z table is written out in fn_803D1C04 and fn_803D22F4 with each function's own
 * counters, not expanded from an inline. Retail loads the zero of the first fill loop again after
 * the entry test (`li r0,0` twice): GC/2.7's pcode CSE (0x509260..0x509300 in mwcceppc) replaces a
 * hoisted `li` by a copy of an equal earlier `li` only when that one defines a compiler temporary
 * (0x509B00 checks the register number against the temporaries' range), and an expanded inline's
 * locals are numbered as temporaries while a function's own locals are not. In fn_803D1C04 the
 * luminance loops and the final lookup use a counter of their own (k): the unrolled luminance loop
 * is then not rescheduled after allocation. The loop-latch pass (0x502500 in mwcceppc) sinks a
 * loop's increment to the bdnz, which marks the block for the second scheduling pass, but stops at
 * the first store whose first operand has the increment's register NUMBER (it compares the number
 * and not the class, so an unrelated float value can block it); with one shared counter the numbers
 * did not meet, the increment was sunk and the block rescheduled (75 rows).
 */
#include "CRI/c3.h"

/* A user conversion of the Z table (set through the handle). */
typedef void (*SfxZCnvFunc)(unsigned long *ztbl, void *dst, float zmin, float zmax);

/* A chunk of the stream's additional information (an address and a size). */
typedef struct SfxZRange {
    char *data;
    int len;
} SfxZRange;

typedef struct SfxZHn {
    int used;               /* 0x00 */
    int field_04;           /* 0x04 */
    int hdr_set;            /* 0x08 */
    char *hdr;              /* 0x0C */
    int hdr_len;            /* 0x10 */
    char pad_14[4];         /* 0x14 */
    int zhdr_set;           /* 0x18 */
    char *zhdr;             /* 0x1C */
    int zhdr_len;           /* 0x20 */
    char pad_24[4];         /* 0x24 */
    int zfrm_set;           /* 0x28 */
    char *zfrm;             /* 0x2C */
    int zfrm_len;           /* 0x30 */
    char pad_34[8];         /* 0x34 */
    float zmin;             /* 0x3C */
    float zmax;             /* 0x40 */
    SfxZCnvFunc func;       /* 0x44 */
    int field_48;           /* 0x48 */
} SfxZHn;

typedef struct SfxZPool {
    int count;              /* 0x00 */
    int field_04;           /* 0x04 */
    int max;                /* 0x08 */
    SfxZHn hn[8];           /* 0x0C */
} SfxZPool;

// lbl_805C4410: sfxz pool
static SfxZPool lbl_805C4410;

char *fn_803CACD0(SfxZRange *mem, const char *tag, const char *stop, SfxZRange *found);
int fn_803AB5B8(const char *s, const char *format, ...); /* sscanf */
void fn_803D1C04(SfxZHn *hn, unsigned long lo, unsigned long hi, unsigned long *out);
void fn_803D22F4(SfxZHn *hn, unsigned long lo, unsigned long hi, unsigned long *tbl);

/* Uncalled stand-in: retail does not link the functions these messages and constants belong to
 * (sfxcnv_CnvZbitToCft, SFX_CnvFrmZcmn, SFXZ_SetZclip); they lead the pool in this order. */
static void sfxz_Msgs(SfxHn *hn, float *f) {
    fn_803D104C(hn, 0, "E201313: sfxcnv_CnvZbitToCft : zbit is invalid.");
    fn_803D104C(hn, 0, "COMPO");
    f[0] = 0.0f;
    fn_803D104C(hn, 0, "E201315: sfxcnv_CnvFrmZcmn : zclip is not set.");
    fn_803D104C(hn, 0, "E201191: SFX_CnvFrmZcmn : frmfmt is not support.");
    f[1] = -14.0f;
    fn_803D104C(hn, 0, "E201314: SFXZ_SetZclip : zclip is invalid.");
}

/* Uncalled stand-ins (retail does not link them): the 32-bit and 16-bit depth conversions as
 * separate functions, which put the conversion's constants in the pool in retail's order (the
 * literals of the first, then the unsigned-to-double constant its code needs, then the second's).
 * fn_803D163C does the same work itself. */
static void sfxz_CnvZ32(SfxZHn *hn, unsigned long *ztbl, void *dst) {
        double zmin = hn->zmin;
        double zmax = hn->zmax;
        unsigned long *out = dst;
        if (lbl_805C4410.field_04 == 1) {
            long i;
            for (i = 0; i < 0x100; i++) {
                out[i] = ztbl[i] & 0x7FFFFF80;
                out[i] <<= 1;
            }
        } else {
            double k = 1.0 / (zmax - zmin);
            double a = 16777215.0 * zmax * k;
            double b = zmax * (16777215.0 * k * zmin);
            int i;
            for (i = 0; i < 0x100; i++) {
                if (ztbl[i] == 0) {
                    ztbl[i] = 1;
                }
                out[i] = a - b / (zmax * ztbl[i] / 2147483647.0);
            }
        }
}

static void sfxz_CnvZ16(SfxZHn *hn, unsigned long *ztbl, void *dst) {
    double zmin = hn->zmin;
    double zmax = hn->zmax;
    unsigned short *out = dst;
    if (lbl_805C4410.field_04 == 1) {
        long i;
        for (i = 0; i < 0x100; i++) {
            out[i] = (ztbl[i] >> 15) & 0xFFFF;
        }
    } else {
        double k = 1.0 / (zmax - zmin);
        double a = 65535.0 * zmax * k;
        double b = zmax * (65535.0 * k * zmin);
        int i;
        for (i = 0; i < 0x100; i++) {
            if (ztbl[i] == 0) {
                ztbl[i] = 1;
            }
            out[i] = a - b / (zmax * ztbl[i] / 2147483647.0);
        }
    }
}

/* Converts the Z table (built from the Z range lo..hi) into the output depth buffer `dst`
 * (0x400 bytes; the table is built behind it). */
void fn_803D163C(SfxZHn *hn, unsigned long lo, unsigned long hi, void *dst) {
    double b32;
    double a32;
    double k32;
    double zmax32;
    double zmin32;
    double b;
    double a;
    double k;
    long j;
    int i;
    double zmax;
    double zmin;
    unsigned short *out16;
    unsigned long *ztbl;
    unsigned long *out32;
    ztbl = (unsigned long *)((char *)dst + 0x400);
    memset(dst, 0, 0x400);
    if (fn_803D103C() == 1) {
        fn_803D1C04(hn, lo, hi, ztbl);
    } else {
        fn_803D22F4(hn, lo, hi, ztbl);
    }
    if (hn->func == 0) {
        if (hn->field_04 == 0x10) {
            zmin = hn->zmin;
            zmax = hn->zmax;
            out16 = dst;
            if (lbl_805C4410.field_04 == 1) {
                for (j = 0; j < 0x100; j++) {
                    out16[j] = (ztbl[j] >> 15) & 0xFFFF;
                }
            } else {
                k = 1.0 / (zmax - zmin);
                a = 65535.0 * zmax * k;
                b = zmax * (65535.0 * k * zmin);
                for (i = 0; i < 0x100; i++) {
                    if (ztbl[i] == 0) {
                        ztbl[i] = 1;
                    }
                    out16[i] = a - b / (zmax * ztbl[i] / 2147483647.0);
                }
            }
        } else {
            zmin32 = hn->zmin;
            zmax32 = hn->zmax;
            out32 = dst;
            if (lbl_805C4410.field_04 == 1) {
                for (j = 0; j < 0x100; j++) {
                    out32[j] = ztbl[j] & 0x7FFFFF80;
                    out32[j] <<= 1;
                }
            } else {
                k32 = 1.0 / (zmax32 - zmin32);
                a32 = 16777215.0 * zmax32 * k32;
                b32 = zmax32 * (16777215.0 * k32 * zmin32);
                for (i = 0; i < 0x100; i++) {
                    if (ztbl[i] == 0) {
                        ztbl[i] = 1;
                    }
                    out32[i] = a32 - b32 / (zmax32 * ztbl[i] / 2147483647.0);
                }
            }
        }
    } else {
        hn->func(ztbl, dst, hn->zmin, hn->zmax);
    }
}

/* The frame's Z range from the additional information. */
static inline char *sfxz_FindZfrm(SfxZHn *hn, const char *tag) {
    SfxZRange mem;
    SfxZRange found;
    if (hn->zfrm_set != 1 || hn->zfrm == 0) {
        return 0;
    }
    mem.data = hn->zfrm;
    mem.len = hn->zfrm_len;
    fn_803CACD0(&mem, tag, "SFXINFE", &found);
    return found.data;
}

void fn_803D1ACC(SfxZHn *hn, int no, void *tbl) {
    unsigned long d2;
    unsigned long d1;
    unsigned long d0;
    long size;
    unsigned long lo;
    unsigned long hi;
    char *p = sfxz_FindZfrm(hn, "ZMFSIZE");
    if (p == 0) {
        lo = 0;
        hi = 0x7FFFFFFF;
    } else {
        fn_803AB5B8(p, "%lx", &size);
        p = sfxz_FindZfrm(hn, "ZMFDATA");
        if (p == 0) {
            lo = 0x7FFFFFFF;
        } else {
            fn_803AB5B8(p + size * no, "%lx %lx %lx", &d0, &d1, &d2);
            lo = d1;
            hi = d2;
        }
    }
    fn_803D163C(hn, lo, hi, tbl);
}

/* The Z table through the luminance table (behind the Z table): out[k] = ztbl[ytbl[k]]. The Z
 * table is built as in fn_803D22F4, written out with this function's own counters (see the
 * header comment). */
void fn_803D1C04(SfxZHn *hn, unsigned long lo, unsigned long hi, unsigned long *out) {
    unsigned char *ytbl;
    unsigned long *ztbl;
    long i;
    int j;
    long k;
    ztbl = out + 0x100;
    ytbl = (unsigned char *)(ztbl + 0x100);
    for (k = 0; k <= 15; k++) {
        ytbl[k] = 0;
    }
    for (k = 16; k <= 235; k++) {
        ytbl[k] = (k - 16) * 1.164f;
    }
    for (k = 236; k <= 255; k++) {
        ytbl[k] = 0xFF;
    }
    if (hi == 0x80000000) {
        hi = 0x7FFFFFFF;
    }
    if (lo == 0x80000000) {
        lo = 0x7FFFFFFF;
    }
    for (i = 0; i < 9; i++) {
        ztbl[i] = 0;
    }
    for (j = 9; j < 17; j++) {
        ztbl[j] = lo;
    }
    if (lo == hi) {
        for (i = 17; i < 224; i++) {
            ztbl[i] = lo;
        }
    } else {
        for (i = 17; i < 224; i++) {
            ztbl[i] = lo + (i - 17) * ((hi - lo) / 207);
        }
    }
    for (i = 224; i < 240; i++) {
        ztbl[i] = hi;
    }
    for (i = 240; i < 256; i++) {
        ztbl[i] = 0x7FFFFFFF;
    }
    for (k = 0; k <= 255; k++) {
        out[k] = ztbl[ytbl[k]];
    }
}

/* The Z table: 0 below index 9, lo up to 16, a ramp from lo to hi over 17..223, hi to 239 and
 * the far plane from 240. */
void fn_803D22F4(SfxZHn *hn, unsigned long lo, unsigned long hi, unsigned long *tbl) {
    long i;
    int j;
    if (hi == 0x80000000) {
        hi = 0x7FFFFFFF;
    }
    if (lo == 0x80000000) {
        lo = 0x7FFFFFFF;
    }
    for (i = 0; i < 9; i++) {
        tbl[i] = 0;
    }
    for (j = 9; j < 17; j++) {
        tbl[j] = lo;
    }
    if (lo == hi) {
        for (i = 17; i < 224; i++) {
            tbl[i] = lo;
        }
    } else {
        for (i = 17; i < 224; i++) {
            tbl[i] = lo + (i - 17) * ((hi - lo) / 207);
        }
    }
    for (i = 224; i < 240; i++) {
        tbl[i] = hi;
    }
    for (i = 240; i < 256; i++) {
        tbl[i] = 0x7FFFFFFF;
    }
}

/* Sets the Z header of the stream (ZMHDR, ZMVFRM in the additional information). */
void fn_803D2614(SfxZHn *hn, char *hdr, int len) {
    SfxZRange found;
    SfxZRange mem;
    hn->hdr_set = 1;
    hn->hdr = hdr;
    hn->hdr_len = len;
    if (hn->hdr == 0) {
        hn->zhdr_set = 1;
        hn->zhdr = 0;
        hn->zhdr_len = 0;
        hn->zfrm_set = 1;
        hn->zfrm = 0;
        hn->zfrm_len = 0;
        return;
    }
    mem.data = hn->hdr;
    mem.len = hn->hdr_len;
    fn_803CACD0(&mem, "ZMHDR", "SFXINFE", &found);
    hn->zhdr_set = 1;
    hn->zhdr = found.data;
    hn->zhdr_len = found.len;
    fn_803CACD0(&mem, "ZMVFRM", "SFXINFE", &found);
    hn->zfrm_set = 1;
    hn->zfrm = found.data;
    hn->zfrm_len = found.len;
}

/* Destroy. */
void fn_803D26EC(SfxZHn *hn) {
    if (hn == 0) {
        return;
    }
    hn->used = 0;
    lbl_805C4410.count--;
}

static inline SfxZHn *sfxz_search_free(void) {
    SfxZHn *hn = lbl_805C4410.hn;
    int i;
    for (i = 0; i < lbl_805C4410.max; i++, hn++) {
        if (hn->used == 0) {
            return hn;
        }
    }
    return 0;
}

/* Create. */
SfxZHn *fn_803D2710(void) {
    SfxZHn *hn = sfxz_search_free();
    if (hn == 0) {
        return hn;
    }
    hn->zmin = 0.0f;
    hn->zmax = 0.0f;
    hn->func = 0;
    hn->field_48 = 0;
    hn->field_04 = 0;
    lbl_805C4410.count++;
    hn->used = 1;
    return hn;
}

/* Finish. */
void fn_803D2790(void) {
}

/* Init. */
void fn_803D2794(void) {
    memset(&lbl_805C4410, 0, sizeof(lbl_805C4410));
    lbl_805C4410.max = 8;
    lbl_805C4410.field_04 = 0;
}
