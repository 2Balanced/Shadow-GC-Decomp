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
 * NonMatching (wave 49: every function written). Open:
 * - fn_8040A044: the mode word is the key's byte table and is passed on to fn_8040A0E0 in r5
 *   (fn_8040A0E0 reads r5 without loading it); passing it keeps it live in r5 across the copy, which
 *   is what spills a0 to r31 in retail, but GC/2.7 then also grows the frame from 0x50 to 0x60 (a
 *   4-byte slot above dst). Not passing it gives the right frame and the wrong registers. Tried
 *   (wave 49): m register/first/last, struct order, passing to one or both calls, *mode reloaded.
 * - fn_8040A0E0: rows are written out (a compiler-unrolled row loop never unrolls with the named
 *   temporaries); the named a/b words give retail's mr copies, src += 4 then src += step (step =
 *   pitch - 4 at the top of the block) keeps the two adds apart. Retail still has step copied per
 *   row (mr r7,r31; mr r4,r31) and recomputed for the last row, and saves r25-r31.
 * - fn_8040A30C: rows written out with b, the word-1 half, as a named variable (colsim: it must be
 *   numbered before the out[] load) and opt_dead_assignments off (else b's copy survives only in the
 *   first two rows). Left: the entry block's schedule (retail issues the f04 load before stwu).
 * - fn_8040A630: 6 rows: retail copies v from i (li r9,0x80; mr r10,r9) at each upper ramp. Tried:
 *   i = v = 0x80 both ways, v = i, comma for-init, while/do forms, every opt_ pragma.
 * - fn_80409E1C, fn_8040A4A8 (written before wave 49) and the data symbols' names. */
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
void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl);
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
void fn_8040A044(CftFrm *frm, CftSrc *src, Uint8 **mode) {
    CftArg arg;
    CftDst dst;
    Uint8 *m;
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
    if (m == NULL) {
        fn_8040A30C(&dst, &arg);
    } else {
        fn_8040A0E0(&dst, &arg, m);
    }
}


/* Keys alpha from a luminance plane through the byte table: each 4x4 block of the RGBA8 texture's
 * AR half gets tbl[Y] as alpha. */
void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {
    Sint32 y;
    Sint32 bw;
    Sint32 bh;
    Uint32 *out;
    Uint8 *src;
    Sint32 pitch;
    Sint32 width;
    Sint32 x, skip, step;
    Uint32 a, b;
    width = (Sint32)arg->f04;
    bw = width / 4;
    bh = (Sint32)arg->f08 / 4;
    pitch = (Sint32)dst->f0C;
    skip = ((Sint32)arg->f0C - width) / 4;
    out = arg->f00;
    src = dst->f00;
    for (y = 0; y < bh; y++) {
        for (x = 0; x < bw; x++) {
            step = pitch - 4;
            a = (tbl[src[0]] << 24) | (tbl[src[1]] << 8);
            b = (tbl[src[2]] << 24) | (tbl[src[3]] << 8);
            out[0] = out[0] & (a | 0xFF00FF);
            out[1] = out[1] & (b | 0xFF00FF);
            src += 4;
            src += step;
            a = (tbl[src[0]] << 24) | (tbl[src[1]] << 8);
            b = (tbl[src[2]] << 24) | (tbl[src[3]] << 8);
            out[2] = out[2] & (a | 0xFF00FF);
            out[3] = out[3] & (b | 0xFF00FF);
            src += 4;
            src += step;
            a = (tbl[src[0]] << 24) | (tbl[src[1]] << 8);
            b = (tbl[src[2]] << 24) | (tbl[src[3]] << 8);
            out[4] = out[4] & (a | 0xFF00FF);
            out[5] = out[5] & (b | 0xFF00FF);
            src += 4;
            src += step;
            a = (tbl[src[0]] << 24) | (tbl[src[1]] << 8);
            b = (tbl[src[2]] << 24) | (tbl[src[3]] << 8);
            out[6] = out[6] & (a | 0xFF00FF);
            out[7] = out[7] & (b | 0xFF00FF);
            src += 4;
            src += step;
            src = src - pitch * 4 + 4;
            out += 16;
        }
        src += pitch * 3 + (pitch - width);
        out += skip * 16;
    }
}


#pragma opt_dead_assignments off
/* Keys alpha from the Y bytes of a packed YCbCr frame (the even bytes of each word). */
void fn_8040A30C(CftDst *dst, CftArg *arg) {
    Sint32 y;
    Sint32 bw;
    Sint32 bh;
    Uint32 *out;
    Uint32 *src;
    Uint32 pitch;
    Uint32 pw;
    Sint32 x, r, skip;
    Uint32 w, b;
    bw = (Sint32)arg->f04 / 4;
    bh = (Sint32)arg->f08 / 4;
    pitch = (Uint32)dst->f0C;
    pw = pitch / 4;
    skip = ((Sint32)arg->f0C - (Sint32)arg->f04) / 4;
    out = arg->f00;
    src = dst->f00;
    for (y = 0; y < bh; y++) {
        for (x = 0; x < bw; x++) {
            w = *src;
            src += pw;
            b = ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8);
            out[0] = out[0] & ((w & 0xFF000000) | ((w >> 8) & 0xFF00) | 0xFF00FF);
            out[1] = out[1] & (b | 0xFF00FF);
            w = *src;
            src += pw;
            b = ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8);
            out[2] = out[2] & ((w & 0xFF000000) | ((w >> 8) & 0xFF00) | 0xFF00FF);
            out[3] = out[3] & (b | 0xFF00FF);
            w = *src;
            src += pw;
            b = ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8);
            out[4] = out[4] & ((w & 0xFF000000) | ((w >> 8) & 0xFF00) | 0xFF00FF);
            out[5] = out[5] & (b | 0xFF00FF);
            w = *src;
            src += pw;
            b = ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8);
            out[6] = out[6] & ((w & 0xFF000000) | ((w >> 8) & 0xFF00) | 0xFF00FF);
            out[7] = out[7] & (b | 0xFF00FF);
            src = src - pw * 4 + 1;
            out += 16;
        }
        src += pw * 3;
        out += skip * 16;
    }
}



#pragma opt_dead_assignments reset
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

/* The three byte ramps behind the key tables: r0 climbs in steps of 1.5, then 0.5, then 1, then
 * 2 up to the 255 ceiling; r1 and r2 run linearly from 0 up to a short plateau around 128 and
 * from there linearly up to 255. */
void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {
    Sint32 i, v, li, lv, j, t;
    Sint32 ht, hi, hv, h0;     /* the upper ramp has its own variables: retail colours them apart */
    i = 0;
    v = 0;
    while (i < 16) {
        r0[i++] = v++;
        r0[i++] = v;
        v += 2;
    }
    for (; i < 0xB0; i += 2) {
        r0[i] = v;
        r0[i + 1] = v;
        v++;
    }
    for (; i < 0xC0; i++) {
        r0[i] = v;
        v++;
    }
    for (; i < 0x100; i++) {
        r0[i] = v < 0xFF ? v : 0xFF;
        v += 2;
    }
    li = 0x80;
    lv = li;
    for (; li > 0x68; li -= 3) {
        r1[li] = lv;
        r2[li] = lv;
        r1[li - 1] = lv;
        r2[li - 1] = lv;
        r1[li - 2] = lv;
        r2[li - 2] = lv;
        lv--;
    }
    for (j = li; j >= 0; j--) {
        t = lv * j / li;
        r1[j] = t;
        r2[j] = t;
    }
    hi = 0x80;
    hv = hi;
    for (; hi < 0x98; hi += 3) {
        r1[hi] = hv;
        r2[hi] = hv;
        r1[hi + 1] = hv;
        r2[hi + 1] = hv;
        r1[hi + 2] = hv;
        r2[hi + 2] = hv;
        hv++;
    }
    h0 = hi;
    for (; hi <= 0xFF; hi++) {
        ht = hv + (0xFF - hv) * (hi - h0) / (0xFF - h0);
        r1[hi] = ht;
        r2[hi] = ht;
    }
}




/* Finish. */
void fn_8040AB94(void) {
}

/* Init: publishes the banner and builds the coefficient tables. */
void fn_8040AB98(void) {
    cft_build_ptr = cft_build;
    fn_80409D20();
}
