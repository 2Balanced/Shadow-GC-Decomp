/* CRI DCT/GC Ver.1.951: the Sofdec inverse DCT, 0x803D281C..0x803D35D4 (13 functions), .rodata
 * 0x80518198..0x80518270 (the banner at 0x805181C0 with its "Append: MW2407 GC20Apr2004Patch2"
 * line, and the cosine tables), .data 0x80568FF8..0x80569028, .bss 0x805C4680..0x805C8C98.
 * A reference DCT in doubles (fn_803D281C: the 8x8 matrix products; fn_803D2AF8: the cosine
 * matrix and its transpose), from which fn_803D30DC builds a 64 x 64 table of basis blocks, and
 * the scale table of the paired-single IDCT (fn_803D3458, fn_803D3354).  The paired-single IDCT
 * itself (fn_803D2C0C, called through fn_803D3084 and fn_803D30A8) runs on the constants in
 * .data with GQR7 (fn_803D30CC) storing s16.
 * Built with cflags_cri_sf (wave 47): retail calls fn_803D2BF8 out of line from fn_803D3458, so
 * the file was built without automatic inlining (DctIndex, which retail expands three times, is
 * an explicit inline).  Retail addresses every constant and table by its own symbol, hence
 * '#pragma pool_data off', and the tables are defined at the end of the file (GC/2.7 lays such
 * definitions out last first).  fn_803D2C0C is an asm function: hand-written paired-single code
 * (f1-f6 live across the whole routine beside f0 and f7 in its scalar DC path, which a compiled
 * function around asm statements would not use; it saves its own f31 and r31).
 * Status: Matching (wave 49).  fn_803D2AF8's 'addi r28,r31,0' is a pooled base plus the offset
 * of the first object in the pool, which a struct field at offset 0 never gives (the struct
 * spellings of waves 47 and 48 all came out as 'mr'): the matrix, its transpose and the version
 * pointer are three objects, defined ahead of fn_803D2AF8 and reached under '#pragma pool_data
 * on'.  A pool is laid out in the order pooled code first reaches its objects, so an uncalled
 * stand-in (fn_803D2AF8_pool_order, dropped by the linker) reaches them in retail's order, and
 * also reaches the unused word at 0x805C4A84 that puts lbl_805C4A88 at retail's offset.
 * fn_803D2F94 comes after the asm function, as in retail. */
#include <dolphin/types.h>
#include "CRI/c3.h"

extern double cos(double x);

/* Constants that retail keeps as objects of their own, each addressed by its symbol and laid out
 * behind the code that first uses them: C(0) and pi / 8 behind fn_803D2AF8's own constants (0.5
 * and the int-to-double constant), and the constants of fn_803D2C0C's DC path (shared by
 * fn_803D30DC) at the end.  Declared ahead of their users, so placed in .rodata explicitly. */
__declspec(section ".rodata") extern const double lbl_805181B0;
__declspec(section ".rodata") extern const double lbl_805181B8;
__declspec(section ".rodata") extern const float lbl_80518258;
__declspec(section ".rodata") extern const double lbl_80518260;
__declspec(section ".rodata") extern const double lbl_80518268;

#pragma pool_data off

/* The cosine matrix c[u][x] = C(u) cos((2x + 1) u pi / 16), its transpose, and the version string
 * fn_803D2AF8 records.  Three objects, not one struct: fn_803D2AF8 reaches them through one pooled
 * base (addi r28,r31,0 for the first, which a struct field at offset 0 never gives). */
double lbl_805C4680[8][8];
double lbl_805C4880[8][8];
const char *lbl_805C4A80;
s32 lbl_805C4A84;             /* never read by retail: the word ahead of lbl_805C4A88 */

extern const char *lbl_805C4A88;
extern float lbl_805C4A90[64][64];
extern double lbl_805C8A90[64];
extern const char *lbl_805C8C90;

/* The paired-single IDCT's constants: sqrt 2, its rotations and +-0.5 for the rounding. */
float lbl_80568FF8[12] = {
    1.4142135f, 1.4142135f, 2.6131260f, 2.6131260f, 1.0823922f, 1.0823922f,
    0.76536685f, 0.76536685f, 0.5f, 0.5f, -0.5f, -0.5f,
};

/* The position of coefficient i of a block in the paired-single IDCT's order: the even rows
 * first, each row's pairs interleaved. */
static inline s32 DctIndex(s32 i) {
    s32 y = i / 8;
    s32 x = i % 8;
    s32 n;

    if (y % 2 == 0) {
        x = x * 2;
    } else {
        x = x * 2 + 1;
        y--;
    }
    n = x + y * 8;
    if (n < 0 || n >= 256) {
        for (;;) {
        }
    }
    return n;
}

/* out = c' * in * c for 8x8 blocks (in is transformed by rows, then by columns). */
void fn_803D281C(double *in, double *out, double (*c)[8]) {
    double tmp[64];
    s32 i;
    s32 j;
    s32 k;
    double s;

    for (i = 0; i < 8; i++) {
        for (j = 0; j < 8; j++) {
            s = 0.0;
            for (k = 0; k < 8; k++) {
                s += c[k][j] * in[i * 8 + k];
            }
            tmp[i * 8 + j] = s;
        }
    }
    for (j = 0; j < 8; j++) {
        for (i = 0; i < 8; i++) {
            s = 0.0;
            for (k = 0; k < 8; k++) {
                s += c[k][i] * tmp[k * 8 + j];
            }
            out[i * 8 + j] = s;
        }
    }
}

void fn_803D2AD0(double *in, double *out) {
    fn_803D281C(in, out, lbl_805C4680);
}

const char *fn_803D2BF8(void);

/* Never called; the linker drops it.  The objects of a pool are laid out in the order the pooled
 * code first reaches them, and retail has the matrix, its transpose, then the version. */
#pragma pool_data on
void fn_803D2AF8_pool_order(double *c, double *ct, const char *version) {
    lbl_805C4680[0][0] = *c;
    lbl_805C4880[0][0] = *ct;
    lbl_805C4A80 = version;
    lbl_805C4A84 = 0;
}

/* Fills the cosine matrix and its transpose. */
void fn_803D2AF8(void) {
    double *p;
    double *q;
    double *pc;
    double *pt;
    s32 u;
    s32 x;
    double cu;
    double a;
    double v;

    lbl_805C4A80 = fn_803D2BF8();
    pc = lbl_805C4680[0];
    pt = lbl_805C4880[0];
    for (u = 0; u < 8; u++) {
        cu = (u == 0) ? lbl_805181B0 : 0.5;
        a = lbl_805181B8 * u;
        p = pc;
        q = pt;
        for (x = 0; x < 8; x++) {
            v = cu * cos(a * (0.5 + x));
            *p = v;
            p++;
            *q = v;
            q += 8;
        }
        pc += 8;
        pt++;
    }
}
#pragma pool_data reset

const double lbl_805181B0 = 0.3535533905932738;
const double lbl_805181B8 = 0.39269908169872414;

const char lbl_805181C0[] = "\nCRI DCT/GC Ver.1.951 Build:Feb 28 2005 19:36:07\n\0Append: MW2407 GC20Apr2004Patch2\n";

const char *fn_803D2BF8(void) {
    return lbl_805C4A88 = lbl_805181C0;
}

/* C(u) cos(u pi / 16) / 2 for u = 0..7, the IDCT's scale factors. */
const double lbl_80518218[8] = {
    0.3535533905932738, 0.4903926402016152, 0.46193976625564337, 0.4157348061512726,
    0.3535533905932738, 0.2777851165098011, 0.1913417161825449, 0.09754516100806414,
};

/* The paired-single IDCT of a macroblock's six blocks (cbp from its top bit; a block with only its
 * DC coefficient is filled with the rounded value, any other is transformed by rows into the
 * work area and by columns into the block as s16 through GQR7).  Hand-written assembly: paired-
 * single code throughout, f1-f6 kept live across the whole routine and used beside f0 and f7 in
 * the DC path, the column pass leaving its loop by a branch into the block loop; it saves its own
 * f31 and r31. */
asm void fn_803D2C0C(u8 *blk, s32 cbp) {
    nofralloc
    stwu     r1, -0x30(r1)
    stfd     f31, 0x20(r1)
    psq_st   f31, 0x28(r1), 0, 0
    stw      r31, 0x1c(r1)
    lis      r5, lbl_80568FF8@ha
    li       r0, 0x6
    addi     r5, r5, lbl_80568FF8@l
    lwz      r8, 0x48(r3)
    mr       r7, r5
    psq_lu   f1, 0x0(r7), 0, 0
    psq_lu   f2, 0x8(r7), 0, 0
    psq_lu   f3, 0x8(r7), 0, 0
    psq_lu   f4, 0x8(r7), 0, 0
    psq_lu   f5, 0x8(r7), 0, 0
    psq_lu   f6, 0x8(r7), 0, 0
    lwz      r6, 0x2c(r3)
    lwz      r7, 0x30(r3)
    mtctr    r0
L_803D2C54:
    cmpwi    r4, 0x0
    bge      L_803D2F6C
    lbz      r0, 0x0(r3)
    extsb.   r0, r0
    bne      L_803D2D44
    lis      r5, lbl_80518260@ha
    lfs      f7, 0x0(r6)
    lfd      f0, lbl_80518260@l(r5)
    lwz      r9, 0x0(r7)
    fcmpo    cr0, f7, f0
    bge      L_803D2CA0
    lis      r5, lbl_80518258@ha
    lfs      f0, lbl_80518258@l(r5)
    fsubs    f0, f7, f0
    fctiwz   f0, f0
    stfd     f0, 0x8(r1)
    lwz      r0, 0xc(r1)
    extsh    r0, r0
    b        L_803D2CBC
L_803D2CA0:
    lis      r5, lbl_80518258@ha
    lfs      f0, lbl_80518258@l(r5)
    fadds    f0, f0, f7
    fctiwz   f0, f0
    stfd     f0, 0x10(r1)
    lwz      r0, 0x14(r1)
    extsh    r0, r0
L_803D2CBC:
    rlwimi   r0, r0, 16, 0, 15
    stw      r0, 0x7c(r9)
    stw      r0, 0x78(r9)
    stw      r0, 0x74(r9)
    stw      r0, 0x70(r9)
    stw      r0, 0x6c(r9)
    stw      r0, 0x68(r9)
    stw      r0, 0x64(r9)
    stw      r0, 0x60(r9)
    stw      r0, 0x5c(r9)
    stw      r0, 0x58(r9)
    stw      r0, 0x54(r9)
    stw      r0, 0x50(r9)
    stw      r0, 0x4c(r9)
    stw      r0, 0x48(r9)
    stw      r0, 0x44(r9)
    stw      r0, 0x40(r9)
    stw      r0, 0x3c(r9)
    stw      r0, 0x38(r9)
    stw      r0, 0x34(r9)
    stw      r0, 0x30(r9)
    stw      r0, 0x2c(r9)
    stw      r0, 0x28(r9)
    stw      r0, 0x24(r9)
    stw      r0, 0x20(r9)
    stw      r0, 0x1c(r9)
    stw      r0, 0x18(r9)
    stw      r0, 0x14(r9)
    stw      r0, 0x10(r9)
    stw      r0, 0xc(r9)
    stw      r0, 0x8(r9)
    stw      r0, 0x4(r9)
    stw      r0, 0x0(r9)
    b        L_803D2F6C
L_803D2D44:
    lwz      r9, 0x0(r7)
    subi     r5, r6, 0x8
    subi     r31, r8, 0x8
    li       r0, 0x4
L_803D2D54:
    psq_lu   f0, 0x8(r5), 0, 0
    psq_lu   f7, 0x8(r5), 0, 0
    psq_lu   f8, 0x8(r5), 0, 0
    psq_lu   f9, 0x8(r5), 0, 0
    psq_lu   f10, 0x8(r5), 0, 0
    psq_lu   f11, 0x8(r5), 0, 0
    psq_lu   f12, 0x8(r5), 0, 0
    psq_lu   f13, 0x8(r5), 0, 0
    ps_sub   f31, f8, f12
    ps_add   f12, f8, f12
    ps_sub   f8, f0, f10
    ps_mul   f31, f31, f1
    ps_add   f10, f0, f10
    ps_sub   f31, f31, f12
    ps_sub   f0, f10, f12
    ps_add   f12, f10, f12
    ps_sub   f10, f8, f31
    ps_add   f31, f8, f31
    ps_sub   f8, f11, f9
    ps_add   f9, f11, f9
    ps_sub   f11, f7, f13
    ps_add   f13, f7, f13
    ps_sub   f7, f13, f9
    ps_add   f9, f13, f9
    ps_sub   f13, f8, f11
    ps_mul   f11, f11, f3
    ps_mul   f8, f8, f2
    ps_mul   f13, f13, f4
    ps_mul   f7, f7, f1
    ps_sub   f11, f11, f13
    ps_sub   f8, f8, f13
    ps_sub   f13, f12, f9
    ps_sub   f11, f11, f9
    ps_add   f9, f12, f9
    ps_sub   f7, f7, f11
    ps_sub   f12, f31, f11
    ps_add   f11, f31, f11
    ps_sub   f8, f8, f7
    ps_sub   f31, f0, f8
    ps_add   f8, f0, f8
    ps_sub   f0, f10, f7
    ps_add   f7, f10, f7
    ps_merge00 f10, f9, f11
    psq_stu  f10, 0x8(r31), 0, 0
    ps_merge00 f10, f7, f8
    psq_stu  f10, 0x8(r31), 0, 0
    ps_merge00 f10, f31, f0
    psq_stu  f10, 0x8(r31), 0, 0
    ps_merge00 f10, f12, f13
    psq_stu  f10, 0x8(r31), 0, 0
    ps_merge11 f10, f9, f11
    psq_stu  f10, 0x8(r31), 0, 0
    ps_merge11 f10, f7, f8
    psq_stu  f10, 0x8(r31), 0, 0
    ps_merge11 f10, f31, f0
    psq_stu  f10, 0x8(r31), 0, 0
    ps_merge11 f10, f12, f13
    subic.   r0, r0, 0x1
    psq_stu  f10, 0x8(r31), 0, 0
    bgt      L_803D2D54
    mr       r31, r9
    mr       r5, r8
    li       r0, 0x4
L_803D2E50:
    psq_lu   f0, 0x0(r5), 0, 0
    psq_lu   f11, 0x20(r5), 0, 0
    psq_lu   f12, 0x20(r5), 0, 0
    psq_lu   f9, 0x20(r5), 0, 0
    psq_lu   f31, 0x20(r5), 0, 0
    psq_lu   f8, 0x20(r5), 0, 0
    psq_lu   f13, 0x20(r5), 0, 0
    psq_lu   f7, 0x20(r5), 0, 0
    ps_sub   f10, f12, f13
    ps_add   f13, f12, f13
    ps_sub   f12, f0, f31
    ps_mul   f10, f10, f1
    ps_add   f31, f0, f31
    ps_sub   f10, f10, f13
    ps_sub   f0, f31, f13
    ps_add   f13, f31, f13
    ps_sub   f31, f12, f10
    ps_add   f10, f12, f10
    ps_sub   f12, f8, f9
    ps_add   f9, f8, f9
    ps_sub   f8, f11, f7
    ps_add   f7, f11, f7
    ps_sub   f11, f7, f9
    ps_add   f9, f7, f9
    ps_sub   f7, f12, f8
    ps_mul   f8, f8, f3
    ps_mul   f12, f12, f2
    ps_mul   f7, f7, f4
    ps_mul   f11, f11, f1
    ps_sub   f8, f8, f7
    ps_sub   f12, f12, f7
    ps_sub   f7, f13, f9
    ps_sub   f8, f8, f9
    ps_add   f9, f13, f9
    ps_sub   f11, f11, f8
    ps_sub   f13, f10, f8
    ps_add   f8, f10, f8
    ps_sub   f12, f12, f11
    ps_sub   f10, f0, f12
    ps_add   f12, f0, f12
    ps_sub   f0, f31, f11
    ps_add   f11, f31, f11
    ps_sel   f31, f9, f5, f6
    ps_add   f9, f9, f31
    ps_sel   f31, f8, f5, f6
    ps_add   f8, f8, f31
    ps_sel   f31, f11, f5, f6
    ps_add   f11, f11, f31
    psq_stu  f9, 0x0(r31), 0, 7
    ps_sel   f31, f12, f5, f6
    ps_add   f12, f12, f31
    psq_stu  f8, 0x10(r31), 0, 7
    ps_sel   f31, f10, f5, f6
    psq_stu  f11, 0x10(r31), 0, 7
    ps_add   f10, f10, f31
    psq_stu  f12, 0x10(r31), 0, 7
    ps_sel   f31, f0, f5, f6
    ps_add   f0, f0, f31
    ps_sel   f31, f13, f5, f6
    psq_stu  f10, 0x10(r31), 0, 7
    ps_add   f13, f13, f31
    psq_stu  f0, 0x10(r31), 0, 7
    ps_sel   f31, f7, f5, f6
    psq_stu  f13, 0x10(r31), 0, 7
    ps_add   f7, f7, f31
    subic.   r0, r0, 0x1
    psq_stu  f7, 0x10(r31), 0, 7
    ble      L_803D2F6C
    subi     r5, r5, 0xd8
    subi     r31, r31, 0x6c
    b        L_803D2E50
L_803D2F6C:
    slwi     r4, r4, 1
    addi     r6, r6, 0x100
    addi     r7, r7, 0x4
    addi     r3, r3, 0x1
    bdnz     L_803D2C54
    psq_l    f31, 0x28(r1), 0, 0
    lfd      f31, 0x20(r1)
    lwz      r31, 0x1c(r1)
    addi     r1, r1, 0x30
    blr      
}

/* Puts each coefficient index of a scan table into the IDCT's order. */
void fn_803D2F94(const s8 *src, u8 *dst) {
    s32 i;

    for (i = 0; i < 64; i++) {
        dst[i] = DctIndex(src[i]);
    }
}

void fn_803D3084(u8 *blk) {
    fn_803D2C0C(blk, *(s32 *)(blk + 0x28));
}

void fn_803D30A8(void *blk) {
    fn_803D2C0C(blk, -1);
}

/* GQR7: s16 with scale 0 both ways, for the IDCT's stores.  The quantisation registers are
 * special registers C cannot reach, so it is an asm statement. */
void fn_803D30CC(void) {
    asm {
        li r0, 7
        oris r0, r0, 7
        mtspr GQR7, r0
    }
}

/* Builds the table of basis blocks: block k is the inverse transform of a unit coefficient k
 * divided by its scale factor. */
#pragma opt_loop_invariants off
void fn_803D30DC(void) {
    double in[64];
    double out[64];
    s32 k;
    s32 j;

    memset(lbl_805C4A90, 0, sizeof(lbl_805C4A90));
    fn_803D2AF8();
    for (k = 0; k < 64; k++) {
        for (j = 0; j < 64; j++) {
            if (j == k) {
                in[j] = lbl_80518268 / lbl_805C8A90[j];
            } else {
                in[j] = lbl_80518260;
            }
        }
        fn_803D2AD0(in, out);
        for (j = 0; j < 64; j++) {
            lbl_805C4A90[DctIndex(k)][j] = out[j];
        }
    }
}
#pragma opt_loop_invariants reset

void fn_803D332C(void *p) {
    memset(p, 0, 0x54);
}

/* The scale factors as floats, in the IDCT's order. */
void fn_803D3354(float *p) {
    s32 i;

    for (i = 0; i < 64; i++) {
        p[DctIndex(i)] = lbl_805C8A90[i];
    }
}

/* Initialises the DCT: the scale factors (the products of the row and column factors), then the
 * table of basis blocks. */
void fn_803D3458(void) {
    s32 i;
    s32 j;

    lbl_805C8C90 = fn_803D2BF8();
    for (i = 0; i < 8; i++) {
        for (j = 0; j < 8; j++) {
            lbl_805C8A90[i * 8 + j] = lbl_80518218[i] * lbl_80518218[j];
        }
    }
    fn_803D30DC();
}

/* The tables, defined behind their users (retail addresses each by its own symbol), last first:
 * GC/2.7 lays out the .bss of definitions at the end of a file in reverse order. */
const float lbl_80518258 = 0.5f;
const double lbl_80518260 = 0.0;
const double lbl_80518268 = 1.0;

const char *lbl_805C8C90;
double lbl_805C8A90[64];
float lbl_805C4A90[64][64] __attribute__((aligned(8)));
const char *lbl_805C4A88;
