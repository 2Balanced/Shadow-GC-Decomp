/* CRI CFT's YCbCr-to-RGB converters and their tables, 0x80408680..0x80409E1C (8 functions), .rodata
 * 0x8051A1F0..0x8051A240 (the float constants), .bss 0x805DEFA0..0x805E03C0 (the conversion
 * tables and the saved quantisation register).
 *
 * File boundaries (wave 47): what was cut as one file CRI/cft.c 0x80408680..0x8040ABC8 is two
 * translation units. The functions here reach every constant from one pooled base at 0x8051A1F0;
 * from 0x80409E1C on (CRI/cft.c) none of them is used again, and that file has its own 255.0 and
 * its own 2^52 conversion double (0x8051A240, 0x8051A248), which one unit would have merged
 * with the copies at 0x8051A20C and 0x8051A228.
 *
 * fn_80408680 hands the frame to MWSFD's SFX glue (mwsfsfx.c) with this file's converters as SFX
 * callbacks; fn_80408740 and fn_80408BB8 build the alpha lookup tables of the two luminance-key
 * modes (a 16-byte {alpha, r, g, b} float entry per byte value), fn_80409D20 the YCbCr
 * coefficient tables that CRI/cft.c's init sets up.
 *
 * Written from the retail code; no string names these functions, so they keep their fn_ names.
 * C, built with cflags_cri_sf.
 *
 * NonMatching. Not written yet: fn_80408F2C, and the two paired-single converters fn_804091B4
 * and fn_8040977C. Those two are compiled C with asm statements, not hand-written routines:
 * besides the ps_/psq_ body they hold the compiler's own code (signed /4 as srawi+addze, loop
 * counters and products kept in stack slots, as GC/2.7 does for non-register locals of a function
 * with asm statements), and fn_8040977C loads 255.0f from this file's literal pool (0x8051A20C,
 * shared with fn_80408740's clamp), which only compiled code can name. GC/2.7 has no paired-single
 * intrinsics (__psq_l compiles as a call; __dcbz exists), so the ps work must be asm statements
 * on register variables. (An asm function with fralloc gives the same stfd/psq_st + stmw frame, so
 * the prologue alone does not decide it.) fn_80409C84 is 10 rows off: retail keeps one more value
 * live during the copy and spills the first plane pointer to r31. */
#include "CRI/c8.h"

/* The YCbCr coefficient tables (fn_80409D20) and the GQR4 value the converters save. */
typedef struct CftCoef {
    Uint32 gqr;             /* 0x0000 */
    Float32 cr_r[256];      /* 0x0004: 1.596 (Cr - 128) */
    Float32 cr_g[256];      /* 0x0404: -0.813 (Cr - 128) */
    Float32 cb_b[256];      /* 0x0804: 2.017 (Cb - 128) */
    Float32 cb_g[256];      /* 0x0C04: -0.392 (Cb - 128) */
    Uint32 save[7];         /* 0x1004 */
    Float32 y[256];         /* 0x1020: 1.164 (Y - 16) */
} CftCoef;

/* An entry of the alpha tables: {alpha, r, g, b}. */
typedef Float32 CftEnt[4];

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

/* The converters' argument blocks. */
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

void fn_803CFCB0(void *sfx, Sint32 bpp);                     /* sfxcnv.c */
void fn_803D1014(void *sfx, void *func);                     /* sfx.c: alpha converter */
void fn_803D1008(void *sfx, void *func);                     /* sfx.c: alpha terminator */
void fn_803D0FFC(void *sfx, void *func);                     /* sfx.c: alpha table 0 */
void fn_803D0FF0(void *sfx, void *func);                     /* sfx.c: alpha table 1 */
void fn_803D0FE8(void *sfx, void *func);                     /* sfx.c: table builder */
void fn_804035A8(MwPly *ply, void *frm, Sint32 a, void *func); /* mwsfsfx.c */

void fn_8040A044(CftFrm *frm, CftSrc *src, Uint32 *mode);   /* cft.c */
void fn_80409E1C(CftEnt *tbl);                               /* cft.c */
void fn_80408F2C(void);
void fn_80408740(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2);
void fn_80408BB8(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2);
void fn_80409C84(CftFrm *frm, CftSrc *src, Uint32 *mode);
void fn_804091B4(CftDst *dst, CftArg *arg);
void fn_8040977C(CftDst *dst, CftArg *arg);

static CftCoef cft_coef;

/* Converts the current frame through SFX with this file's callbacks. */
void fn_80408680(MwPly *ply, void *frm, Sint32 a) {
    void *sfx = ply->sfx;
    fn_803CFCB0(sfx, 4);
    fn_803D1014(sfx, fn_8040A044);
    fn_803D1008(sfx, fn_80408F2C);
    fn_803D0FFC(sfx, fn_80408740);
    fn_803D0FF0(sfx, fn_80408BB8);
    fn_803D0FE8(sfx, fn_80409E1C);
    fn_804035A8(ply, frm, a, fn_80409C84);
}

/* The alpha table of the first luminance-key mode: Cb/Cr terms at +0x1000/+0x2000, then the
 * alpha ramp over Y (a0 below 48, a ramp from 68 up to 123, a ramp down from 247). */
void fn_80408740(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2) {
    Sint32 i;
    Float32 v;
    for (i = 0; i < 256; i++) {
        tbl[0x100 + i][3] = 2.017f * (Float32)(i - 128) + 0.5f;
        tbl[0x100 + i][2] = -0.392f * (Float32)(i - 128) + 0.5f;
        tbl[0x100 + i][1] = 0.0f;
        tbl[0x100 + i][0] = 0.0f;
        tbl[0x200 + i][3] = 0.0f;
        tbl[0x200 + i][2] = -0.813f * (Float32)(i - 128) + 0.5f;
        tbl[0x200 + i][1] = 1.596f * (Float32)(i - 128) + 0.5f;
        tbl[0x200 + i][0] = 0.0f;
    }
    for (i = 0; i < 48; i++) {
        tbl[i][3] = -18.130136f;
        tbl[i][2] = -18.130136f;
        tbl[i][1] = -18.130136f;
        tbl[i][0] = a0;
    }
    for (i = 48; i < 130; i++) {
        v = (Float32)i - 68.0f;
        if (v < 0.0f) {
            v = 0.0f;
        } else if (v > 255.0f) {
            v = 255.0f;
        }
        v = 4.6363635f * v + 0.5f;
        tbl[i][3] = v;
        tbl[i][2] = v;
        tbl[i][1] = v;
        tbl[i][0] = a1;
    }
    for (i = 130; i < 256; i++) {
        v = 247.0f - (Float32)i;
        if (v < 0.0f) {
            v = 0.0f;
        } else if (v > 255.0f) {
            v = 255.0f;
        }
        v = 2.2972972f * v + 0.5f;
        tbl[i][3] = v;
        tbl[i][2] = v;
        tbl[i][1] = v;
        tbl[i][0] = a2;
    }
}

/* The alpha table of the second luminance-key mode (a0 below 9, a ramp from 16 up to 126, a ramp
 * down from 251). */
void fn_80408BB8(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2) {
    Sint32 i;
    Float32 v;
    for (i = 0; i < 256; i++) {
        tbl[0x100 + i][3] = 2.017f * (Float32)(i - 128) + 0.5f;
        tbl[0x100 + i][2] = -0.392f * (Float32)(i - 128) + 0.5f;
        tbl[0x100 + i][1] = 0.0f;
        tbl[0x100 + i][0] = 0.0f;
        tbl[0x200 + i][3] = 0.0f;
        tbl[0x200 + i][2] = -0.813f * (Float32)(i - 128) + 0.5f;
        tbl[0x200 + i][1] = 1.596f * (Float32)(i - 128) + 0.5f;
        tbl[0x200 + i][0] = 0.0f;
    }
    for (i = 0; i < 9; i++) {
        tbl[i][3] = -18.130136f;
        tbl[i][2] = -18.130136f;
        tbl[i][1] = -18.130136f;
        tbl[i][0] = a0;
    }
    for (i = 9; i < 134; i++) {
        v = (Float32)i - 16.0f;
        if (v < 0.0f) {
            v = 0.0f;
        } else if (v > 255.0f) {
            v = 255.0f;
        }
        v = 2.3181818f * v + 0.5f;
        tbl[i][3] = v;
        tbl[i][2] = v;
        tbl[i][1] = v;
        tbl[i][0] = a1;
    }
    for (i = 134; i < 256; i++) {
        v = 251.0f - (Float32)i;
        if (v < 0.0f) {
            v = 0.0f;
        } else if (v > 255.0f) {
            v = 255.0f;
        }
        v = 2.3181818f * v + 0.5f;
        tbl[i][3] = v;
        tbl[i][2] = v;
        tbl[i][1] = v;
        tbl[i][0] = a2;
    }
}

/* SFX's conversion callback: picks the converter for the frame's mode. */
void fn_80409C84(CftFrm *frm, CftSrc *src, Uint32 *mode) {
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
        fn_8040977C(&dst, &arg);
    } else {
        fn_804091B4(&dst, &arg);
    }
}

/* Builds the YCbCr coefficient tables (not unrolled in retail). */
#pragma opt_unroll_loops off
void fn_80409D20(void) {
    Sint32 i;
    Float32 *y = cft_coef.y;
    Float32 *cbg = cft_coef.cb_g;
    Float32 *cbb = cft_coef.cb_b;
    Float32 *crr = cft_coef.cr_r;
    Float32 *crg = cft_coef.cr_g;
    for (i = 0; i < 256; i++) {
        *y++ = 1.164f * (Float32)(i - 16);
        *cbg++ = -0.392f * (Float32)(i - 128);
        *cbb++ = 2.017f * (Float32)(i - 128);
        *crr++ = 1.596f * (Float32)(i - 128);
        *crg++ = -0.813f * (Float32)(i - 128);
    }
}
#pragma opt_unroll_loops reset
