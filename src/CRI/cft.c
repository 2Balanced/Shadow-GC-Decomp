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
 * NonMatching (5 of 8 functions match). Wave 53 (C6) matched three:
 * - fn_8040A044: CftDst is 40 bytes (f18[4]); with 44 GC/2.7 rounds the locals to 8 before the
 *   saved r31 and the frame grew to 0x60. The parameters are const (`const CftFrm *, const CftSrc *,
 *   Uint8 *const *`): loads through const pointers are issued before the prologue's register saves,
 *   as retail has them; opt_propagation off keeps a0 a local (else its load sinks below the others).
 * - fn_8040A30C: const parameters (the entry block's f04 load ahead of stwu).
 * - fn_8040A4A8: det declared first (colsim: numbered above a..i) and the three cofactors retail
 *   computes with fnmsubs written negated, -(b * i - c * h).
 * The table state is separate statics (retail walks ramp0..2 with their own pointers and reloads
 *   tbl0..2 from memory), put in retail's .bss order by an uncalled stand-in; another stand-in
 *   places the 0.0f retail keeps after the inversion's 1.0f, and the banner is defined last so that
 *   it follows the constants.
 * Open:
 * - fn_80409E1C (8 rows): the three constant bases of the loop preheader take r11/r10/r9 in
 *   retail, r10/r9/r4 here (colsim: the 2^52 base's addi numbered after 128.0's fixes two of four);
 *   locals holding 255/128, loop forms and index types leave it. Wave 56 (C6), tools/schedtrace.py:
 *   in pass 0 the row offset's `li 0` (opcode class 4) loses to every equal addi and load, and the
 *   dead index init `i = 0` (deleted later) takes cycle 6's second slot, so the offset is defined
 *   after the 255.0 load and shares that base's register. Moving `i = 0` out of the preheader puts
 *   the offset after the 128.0 load only (12 rows). opt_propagation off round the function gives
 *   retail's r11/r10/r9 (11 rows): the offset then starts as `li r0,0; slwi r4,r0,4` from the
 *   index, which the li's successor pulls ahead of the loads; a byte offset of its own copied from
 *   the index renumbers the loop (34 rows) (probes/CRI_cft_W56c6b..c.py).
 * - fn_8040A0E0: rows are written out (a compiler-unrolled row loop never unrolls with the named
 *   temporaries; with ppc_unroll_instructions_limit 128 a k-loop unrolls but far from retail); the
 *   named a/b words give retail's mr copies, src += 4 then src += step (step = pitch - 4 at the top
 *   of the block) keeps the two adds apart. Retail still has step copied per row (mr r7,r31;
 *   mr r4,r31) and recomputed for the last row, and saves r25-r31.
 * - fn_8040A630: 4 rows: retail copies v from i (li r9,0x80; mr r10,r9) at each upper ramp. Tried:
 *   i = v = 0x80 both ways, v = i, comma for-init, while/do forms, every opt_ pragma.
 *   Wave 54 (C6): the mr is an inline's written by-value parameter. With the lower ramp as
 *   `static inline void cft_ramp_lo(Uint8 *r1, Uint8 *r2, Sint32 li)` (lv = li inside, called with
 *   0x80) retail's li/mr appear, but lv and the strength-reduced lv*j product swap r8/r10 (51 rows;
 *   colsim: the product numbered above lv and lv below the caller's locals); the inline's
 *   declaration order, dummy first uses, parameter order, an explicit product and both ramps in
 *   inlines (116 rows) do not move them; identity inlines round the constant do not keep the copy
 *   (probes/CRI_cft_W54c6a..h.py). Wave 56: opt_propagation off round the function leaves both
 *   copies folded (probes/CRI_cft_W56c6a.py).
 * .bss and .rodata end 4 and 5 bytes short of retail's 8-aligned split ends (padding). */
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
    void *f18[4];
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
void fn_8040A30C(const CftDst *dst, const CftArg *arg);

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
// lbl_80569E38: cft mtx
static Float32 lbl_80569E38[10] = {
    0.30078125f, 0.5859375f, 0.11328125f, -0.171875f, -0.33984375f, 0.51171875f, 0.51171875f, -0.4296875f,
    -0.08203125f, 0.0f,
};
// lbl_805E03C0: cft x
static Float32 lbl_805E03C0[9];  /* used by no linked function */
// lbl_805E03E4: cft inv
static Float32 lbl_805E03E4[9];
static Float32 (*lbl_805E0408)[4];
static Float32 (*lbl_805E040C)[4];
static Float32 (*lbl_805E0410)[4];
// lbl_805E0414: cft ramp 2
static Uint8 lbl_805E0414[256];
// lbl_805E0514: cft ramp 1
static Uint8 lbl_805E0514[256];
// lbl_805E0614: cft ramp 0
static Uint8 lbl_805E0614[256];
// lbl_805E0714: cft y
static Sint32 lbl_805E0714;      /* used by no linked function */

// lbl_805E0718: cft build ptr
static const char *lbl_805E0718;

/* Stand-in (dropped by the link): puts the table state in retail's .bss order (GC/2.7 lays it out
 * in the order of first use). */
void cft_bss_order(void) {
    lbl_805E03C0[0] = lbl_805E03E4[0];
    lbl_805E0408 = 0;
    lbl_805E040C = 0;
    lbl_805E0410 = 0;
    lbl_805E0414[0] = 0;
    lbl_805E0514[0] = 0;
    lbl_805E0614[0] = 0;
    lbl_805E0714 = 0;
}

/* SFX's table builder for the luminance-key modes: byte ramps through the inverse coefficient
 * matrix into the three {alpha, r, g, b} tables. */
void fn_80409E1C(Float32 (*tbl)[4]) {
    Sint32 i;
    lbl_805E0410 = tbl;
    lbl_805E040C = tbl + 0x100;
    lbl_805E0408 = tbl + 0x200;
    fn_8040A630(lbl_805E0614, lbl_805E0514, lbl_805E0414);
    fn_8040A4A8(lbl_80569E38, lbl_805E03E4);
    for (i = 0; i < 256; i++) {
        lbl_805E0410[i][1] = lbl_805E03E4[0] * (Float32)lbl_805E0614[i];
        lbl_805E0410[i][2] = lbl_805E03E4[3] * (Float32)lbl_805E0614[i];
        lbl_805E0410[i][3] = lbl_805E03E4[6] * (Float32)lbl_805E0614[i];
        lbl_805E0410[i][0] = 255.0f;
        lbl_805E040C[i][1] = lbl_805E03E4[1] * ((Float32)lbl_805E0514[i] - 128.0f);
        lbl_805E040C[i][2] = lbl_805E03E4[4] * ((Float32)lbl_805E0514[i] - 128.0f);
        lbl_805E040C[i][3] = lbl_805E03E4[7] * ((Float32)lbl_805E0514[i] - 128.0f);
        lbl_805E0408[i][1] = lbl_805E03E4[2] * ((Float32)lbl_805E0414[i] - 128.0f);
        lbl_805E0408[i][2] = lbl_805E03E4[5] * ((Float32)lbl_805E0414[i] - 128.0f);
        lbl_805E0408[i][3] = lbl_805E03E4[8] * ((Float32)lbl_805E0414[i] - 128.0f);
    }
}

/* SFX's alpha conversion callback: picks the converter for the frame's mode. */
#pragma opt_propagation off
void fn_8040A044(const CftFrm *frm, const CftSrc *src, Uint8 *const *mode) {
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
#pragma opt_propagation reset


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
void fn_8040A30C(const CftDst *dst, const CftArg *arg) {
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
    Float32 det;
    Float32 s = 1.0f;
    Float32 a = m[0], b = m[1], c = m[2];
    Float32 d = m[3], e = m[4], f = m[5];
    Float32 g = m[6], h = m[7], i = m[8];
    Float32 r0, r1, r2, r3, r4, r5, r6, r7, r8;
    det = a * e * i + b * f * g + c * d * h - (a * f * h + b * d * i + c * e * g);
    r0 = (e * i - f * h) / det;
    r1 = -(b * i - c * h) / det;
    r2 = (b * f - c * e) / det;
    r3 = -(d * i - f * g) / det;
    r4 = (a * i - c * g) / det;
    r5 = -(a * f - c * d) / det;
    r6 = (d * h - e * g) / det;
    r7 = -(a * h - b * g) / det;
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

/* Stand-in (dropped by the link): retail's .rodata has a 0.0f after the matrix inversion's 1.0f,
 * the constant of a function the game does not link. */
void cft_ClearInv(void) {
    lbl_805E03C0[0] = 0.0f;
}

// lbl_8051A258: cft build
static const char lbl_8051A258[] =
    "\nCRI CFT/GC Ver.1.72 Build:Feb 28 2005 19:35:58\n\0Append: MW2407 GC20Apr2004Patch2\n";
/* Init: publishes the banner and builds the coefficient tables. */
void fn_8040AB98(void) {
    lbl_805E0718 = lbl_8051A258;
    fn_80409D20();
}
