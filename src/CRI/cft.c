/* CRI CFT ("CRI CFT/GC Ver.1.72 Build:Feb 28 2005 19:35:58", "Append: MW2407 GC20Apr2004Patch2"),
 * 0x80409E1C..0x8040ABC8 (8 functions): the colour-format transform's table setup and the
 * converters MWSFD's SFX layer calls for the luminance-key modes, and its Finish/Init pair
 * (fn_8040AB94, fn_8040AB98 with the banner).
 *
 * File boundaries: .rodata 0x8051A240..0x8051A2B0 (its float constants and the banner), .data
 * 0x80569E38..0x80569E60 (coefficients), .bss 0x805E03C0..0x805E0720. Wave 47 split the first
 * half of the old range (0x80408680..0x80409E1C, .rodata from 0x8051A1F0, .bss from 0x805DEFA0)
 * off into CRI/cftcnv.c: that half reaches its constants from one pooled base the functions here
 * never use, and this half repeats two of its constants (255.0 and the 2^52 conversion double),
 * which one unit would have merged. The file ends with the share at 0x8040ABC8, where the game's
 * Sonicteam heap code starts.
 *
 * Written from the retail code; no string names these functions, so they keep their fn_ names.
 * C, built with cflags_cri_sf.
 *
 * NonMatching. Written: fn_80409E1C (table setup), fn_8040A044 (10 rows: retail keeps one more
 * value live and spills a0 to r31), fn_8040A4A8 (a plain compiled 3x3 inverse: its psq_st saves
 * are GC/2.7's ordinary Gekko prologue, not paired-single code), fn_8040AB94, fn_8040AB98.
 * Not written yet: fn_8040A0E0, fn_8040A30C (the two key converters) and fn_8040A630 (the byte
 * ramps). */
#include "CRI/c8.h"

/* The converters' argument blocks (see CRI/cftcnv.c's fn_80409C84). */
typedef struct CftFrm {
    void *f00;
    void *f04;              /* 0x04 */
    void *f08;
    void *f0C;
    void *f10;              /* 0x10 */
    void *f14;              /* 0x14 */
    void *f18;
    void *f1C;
    void *f20;              /* 0x20 */
    void *f24;              /* 0x24 */
    void *f28;
    void *f2C;
    void *f30;              /* 0x30 */
} CftFrm;

typedef struct CftSrc {
    void *f00;
    void *f04;              /* 0x04 */
    void *f08;              /* 0x08 */
    void *f0C;              /* 0x0C */
    void *f10;              /* 0x10 */
} CftSrc;

typedef struct CftDst {
    void *f00;
    void *f04;
    void *f08;
    void *f0C;
    void *f10;
    void *f14;
    void *f18[5];
} CftDst;

typedef struct CftArg {
    void *f00;
    void *f04;
    void *f08;
    void *f0C;
    void *f10[2];
} CftArg;

void fn_80409D20(void);                     /* cftcnv.c: builds the coefficient tables */
void fn_8040A0E0(CftDst *dst, CftArg *arg);
void fn_8040A30C(CftDst *dst, CftArg *arg);

/* The luminance-key table state (0x805E03C0). */
typedef struct CftKey {
    char pad00[0x24];
    Float32 inv[9];         /* 0x24: the inverse of the coefficient matrix */
    Float32 (*tbl2)[4];     /* 0x48 */
    Float32 (*tbl1)[4];     /* 0x4C */
    Float32 (*tbl0)[4];     /* 0x50 */
    Uint8 ramp2[256];       /* 0x54 */
    Uint8 ramp1[256];       /* 0x154 */
    Uint8 ramp0[256];       /* 0x254 */
} CftKey;

void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2);
void fn_8040A4A8(Float32 *m, Float32 *o);

/* RGB to YCbCr, row by row (the tenth word is zero). */
static Float32 cft_mtx[10] = {
    0.30078125f, 0.5859375f, 0.11328125f, -0.171875f, -0.33984375f, 0.51171875f, 0.51171875f, -0.4296875f,
    -0.08203125f, 0.0f,
};
static CftKey cft_key;

static const char cft_build[] =
    "\nCRI CFT/GC Ver.1.72 Build:Feb 28 2005 19:35:58\n\0Append: MW2407 GC20Apr2004Patch2\n";
static const char *cft_build_ptr;

/* SFX's table builder for the luminance-key modes: byte ramps through the inverse coefficient
 * matrix into the three {alpha, r, g, b} tables. */
void fn_80409E1C(Float32 (*tbl)[4]) {
    Sint32 i;
    cft_key.tbl0 = tbl;
    cft_key.tbl1 = tbl + 0x100;
    cft_key.tbl2 = tbl + 0x200;
    fn_8040A630(cft_key.ramp0, cft_key.ramp1, cft_key.ramp2);
    fn_8040A4A8(cft_mtx, cft_key.inv);
    for (i = 0; i < 256; i++) {
        cft_key.tbl0[i][1] = cft_key.inv[0] * (Float32)cft_key.ramp0[i];
        cft_key.tbl0[i][2] = cft_key.inv[3] * (Float32)cft_key.ramp0[i];
        cft_key.tbl0[i][3] = cft_key.inv[6] * (Float32)cft_key.ramp0[i];
        cft_key.tbl0[i][0] = 255.0f;
        cft_key.tbl1[i][1] = cft_key.inv[1] * ((Float32)cft_key.ramp1[i] - 128.0f);
        cft_key.tbl1[i][2] = cft_key.inv[4] * ((Float32)cft_key.ramp1[i] - 128.0f);
        cft_key.tbl1[i][3] = cft_key.inv[7] * ((Float32)cft_key.ramp1[i] - 128.0f);
        cft_key.tbl2[i][1] = cft_key.inv[2] * ((Float32)cft_key.ramp2[i] - 128.0f);
        cft_key.tbl2[i][2] = cft_key.inv[5] * ((Float32)cft_key.ramp2[i] - 128.0f);
        cft_key.tbl2[i][3] = cft_key.inv[8] * ((Float32)cft_key.ramp2[i] - 128.0f);
    }
}

/* SFX's alpha conversion callback: picks the converter for the frame's mode. */
void fn_8040A044(CftFrm *frm, CftSrc *src, Uint32 *mode) {
    CftArg arg;
    CftDst dst;
    Uint32 m;
    void *b3, *b2, *b1, *b0, *a5, *a4, *a3, *a2, *a1, *a0;
    m = *mode;
    a0 = frm->f04;
    a1 = frm->f14;
    a2 = frm->f24;
    a3 = frm->f10;
    a4 = frm->f20;
    a5 = frm->f30;
    b0 = src->f04;
    b1 = src->f08;
    b2 = src->f0C;
    b3 = src->f10;
    dst.f00 = a0;
    dst.f04 = a1;
    dst.f08 = a2;
    dst.f0C = a3;
    dst.f10 = a4;
    dst.f14 = a5;
    arg.f00 = b0;
    arg.f04 = b1;
    arg.f08 = b2;
    arg.f0C = b3;
    if (m == 0) {
        fn_8040A30C(&dst, &arg);
    } else {
        fn_8040A0E0(&dst, &arg);
    }
}

/* Inverts the 3x3 matrix m into o. */
void fn_8040A4A8(Float32 *m, Float32 *o) {
    Float32 a = m[0], b = m[1], c = m[2];
    Float32 d = m[3], e = m[4], f = m[5];
    Float32 g = m[6], h = m[7], i = m[8];
    Float32 det;
    Float32 s = 1.0f;
    Float32 r0, r1, r2, r3, r4, r5, r6, r7, r8;
    det = a * e * i + b * f * g + c * d * h - (a * f * h + b * d * i + c * e * g);
    r0 = (e * i - f * h) / det;
    r1 = (c * h - b * i) / det;
    r2 = (b * f - c * e) / det;
    r3 = (f * g - d * i) / det;
    r4 = (a * i - c * g) / det;
    r5 = -(a * f - c * d) / det;
    r6 = (d * h - e * g) / det;
    r7 = (b * g - a * h) / det;
    r8 = (a * e - b * d) / det;
    o[0] = s * r0;
    o[1] = s * r1;
    o[2] = s * r2;
    o[3] = s * r3;
    o[4] = s * r4;
    o[5] = s * r5;
    o[6] = s * r6;
    o[7] = s * r7;
    o[8] = s * r8;
}

/* Finish. */
void fn_8040AB94(void) {
}

/* Init: publishes the banner and builds the coefficient tables. */
void fn_8040AB98(void) {
    cft_build_ptr = cft_build;
    fn_80409D20();
}
