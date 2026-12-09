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
 * NonMatching (7 of 8 functions match). Wave 53 (C6) matched three:
 * - fn_8040A044: CftDst is 40 bytes (f18[4]); with 44 GC/2.7 rounds the locals to 8 before the
 *   saved r31 and the frame grew to 0x60. The parameters are const (`const CftFrm *, const CftSrc *,
 *   Uint8 *const *`): loads through const pointers are issued before the prologue's register saves,
 *   as retail has them; opt_propagation off keeps a0 a local (else its load sinks below the others).
 * - fn_8040A30C: const parameters (the entry block's f04 load ahead of stwu).
 * - fn_8040A4A8: det declared first (colsim: numbered above a..i) and the three cofactors retail
 *   computes with fnmsubs written negated, -(b * i - c * h).
 * The table state is separate statics (retail walks ramp0..2 with their own pointers and reloads
 *   tbl0..2 from memory), put in retail's .bss order by an uncalled stand-in; fn_8040AB94 makes
 *   the 0.0f retail keeps after the inversion's 1.0f (wave 59, see there), and the banner is
 *   defined last so that it follows the constants.
 * Wave 57 (C6): the @N numbers. Retail's constants are @26 @27 @29 (fn_80409E1C), @108 (the 1.0f
 *   of fn_8040A4A8) and @171 (the 0.0f); the wave 56 source gave @113 and @176. Measured (probes/
 *   CRI_cft_W57c6l..s.py, build/t/atn*.py): a `for` loop costs one number more than the same loop
 *   as `while` with identical code; an if/else statement one more than an if with an early return;
 *   a variable used again after its first lifetime one per reused variable (opt_lifetimes names
 *   the new lifetime; none with opt_lifetimes off); an expanded inline its definition and each
 *   expansion; a function 4 before its first constant. fn_8040A0E0's and fn_8040A30C's four loops
 *   as while loops and fn_8040A044's early return give retail's @108/@171 exactly, with the same
 *   code. fn_80409E1C's loop stayed a `for` then (as `while` its constants became @25..@28; the
 *   wave 58 form below is a while at @26).
 * - fn_8040A630 (matched, wave 57): retail's copies (li r9,0x80; mr r10,r9 and li r10,0x80;
 *   mr r11,r10) come from reused variables, the wave 56 lever "reusing an already-used variable
 *   brings back copied zeros": the lower ramp on the r0 ramp's i/v keeps `v = i` (only with both
 *   reused: one alone is constant-folded) and matches; the upper ramp needs index, value and
 *   result all on dead variables (j, t, v): with only index and value reused their new lifetimes
 *   are numbered above the result's own variable and take r9/r10 before it (colsim: hv/ht swap).
 *   The five reuses cost five numbers: the 0.0f stand-in (the constant of a function the game
 *   does not link, so its place is free) sat before fn_8040AB94, which gave four back (wave 59:
 *   fn_8040AB94 makes the constant itself, same numbers), and
 *   the r0 ramp's second loop is a while loop (W57c6n..p; the inline forms of waves 54-57 match
 *   too but cost 24 numbers).
 * - fn_80409E1C (matched, wave 58): the three tables are Float32 * (not rows of four) and indexed
 *   [(i << 2) + k], with the loop as a while: the row offset is then derived from the index in the
 *   loop and the preheader's constant bases take retail's r11/r10/r9; the numbers stay @26 @27
 *   @29 (probes/CRI_cft_W58c6c..d.py; reused indexes, inner-block and register indexes and a
 *   dead first web, W58c6a..b, do not). Until wave 57 the preheader took r10/r9/r4 (8 rows):
 *   in scheduler pass 0 the offset's `li 0` (opcode class 4) lost to every equal addi and load
 *   (tools/schedtrace.py), and the loop as an expanded inline numbered the constants 6 too high.
 * Open:
 * - fn_8040A0E0: rows are written out (a compiler-unrolled row loop never unrolls with the named
 *   temporaries; with ppc_unroll_instructions_limit 128 a k-loop unrolls but far from retail); the
 *   named a/b words give retail's mr copies, src += 4 then src += step (step = pitch - 4 at the top
 *   of the block) keeps the two adds apart. Retail still has step copied per row (mr r7,r31;
 *   mr r4,r31) and recomputed for the last row, and saves r25-r31. Wave 57 (probes/
 *   CRI_cft_W57c6t.py): retail's rows are separate webs, each row's address in the register of a
 *   copy of pitch - 4. Sint32 row addresses s1..s3 set to pitch - 4 and advanced with
 *   `s2 += s1` (F2: compound, so the init is not forward-substituted) reproduce the step's three
 *   copies inside the loop and the fourth recomputed, but `s += src` reassociates src's +4 into
 *   the next row's displacements (retail keeps addi 4; add); `s1 = src + s1` keeps the order but
 *   forward-substitutes the init (the step is hoisted, the copies go: F3, H, +4 numbers); pointer
 *   rows fold (p + 4) + (pitch - 4) into p + pitch (F1); every opt_ pragma on F2 is worse. Any
 *   form must keep the file's numbers (F2 does).
 *   Wave 58 (C6), 187 -> 112 rows, numbers unchanged: the source is F2 with row 1 read through
 *   *src++ (its four post-increments keep retail's addi 4 before the add, where `src += 4` folded
 *   into row 2's displacements) and s1..s4 declared first (as last, or after src, 142-175 rows).
 *   The frame (48, stmw r25), the three step copies and the recomputed fourth step now match.
 *   Left: retail copies row 1's a as well as b (mr r25,r28: one instruction short here), pitch
 *   is r11 and the row-end term pitch * 3 + (pitch - width) r30 in retail (here r30 and r3),
 *   src and s1 swap registers (r6/r31) and the rows' temporaries are numbered differently.
 *   Measured (probes/CRI_cft_W58c6e..j.py, written against the wave 57 body): per-row and k-loop
 *   forms come no closer (W58c6e..f); opt_propagation off round F2 keeps the chain literal but
 *   swaps the add's operands (retail: previous row first) and costs 2 numbers (128 rows best,
 *   W58c6h); `s = prev + s` forward-substitutes the init even with propagation off; in this
 *   body the declaration order changes only registers (W58c6j).
 *   Wave 59 (C6), 112 -> 87 rows, numbers unchanged: the row-end term pitch * 3 + (pitch - width)
 *   as the named local `next`, and the locals declared s3 src s2 y bw bh pitch out s1 next s4
 *   (probes/CRI_cft_W59c6b..c.py: the loop's band of declared locals is coloured in descending
 *   index in one push pass, which asks for this order), give retail's preamble and loop registers
 *   (pitch r11, next r30, src r6, s1 r31, s2 r7, s3 r4, y r8, bw r9, bh r10, out r12). The named
 *   term takes one number fewer (@107/@170); the outer loop as a `for` (same code) gives it back.
 *   Left: s1's step is add-propagated (its +4 folded into the next row's displacements and
 *   `add s2,s1,s2` moved ahead of the row; retail keeps addi 4; add), s1 += src comes out
 *   `add s1,s1,src` (retail: src first), row 1 lacks a's copy (mr r25,r28) and the row
 *   temporaries' registers differ (autowant/colsim: 22 of 74 nodes wrong, greedy stalls at 10).
 *   Measured (W59c6d..e): post-increment rows keep every step but emit every add self-first; any
 *   `s = prev + s` splits the web under opt_lifetimes and drops the step copies (164 rows or
 *   more, under every pragma and pair); with opt_lifetimes off (one web per variable) the
 *   steps, copies and add order are retail's exactly, but each named row word then keeps an mr
 *   copy (123-146 rows)
 *   and rows written into the stores cannot load the next word ahead of the store (112 rows, 5
 *   numbers fewer); a dead `d = s & 1` after the step does not stop the propagation here (106);
 *   numbering the OR before the out[] load (`(a | 0xFF00FF) & out[k]`, or a named c) gives
 *   retail's row-1 copy and first registers but swaps the AND's operands (135 rows) or colours c
 *   with a (125); `&=`, `*out++ &=` and constant spellings change nothing (87-96).
 *   Wave 60 (C6), 87 -> 77 rows, numbers unchanged (probes/CRI_cft_W60c6a.py, 80 shapes): with
 *   opt_lifetimes off and rows 2-4's words out of named variables (an inline's result or locals)
 *   only row 1's words keep mr copies, and row 3's add written before its stores gives retail's
 *   block split (the front end starts a block before a statement once the block passes ~100
 *   instructions). Counted first: lifetimes off loses the 4 numbers the reused variables'
 *   lifetimes cost, an inline numbers its definition and every expansion (+5 to +23), a macro
 *   nothing, and a local int array one per element (split into scalars), so the words in a
 *   four-element array give retail's @108/@171 exactly (77 rows; NOT APPLIED: a contrived form that
 *   does not reach a match and drops a second instruction; kept in the probe table as a lead).
 *   Left in that form: rows 2-4 fold s1's and s2's steps into displacements (retail's
 *   addi 4; add come back with post-increment rows, 101 rows at retail's count, rows 2-3 sharing
 *   a pair and row 4 its own as retail's r26/r26/r27), row 1's two mr copies (here its words take
 *   the copied registers) and the pass-0 schedule: row 1 loads byte 3 after the ORIS (retail
 *   between the RLWIMI and the ORIS: interference 76/81), rows 2-3 the same, and the colouring
 *   (colsim stalls at 9 wrong). Opt_propagation off with displacement rows keeps s1's addi 4; add
 *   literally (130 rows, +5 numbers, the preamble reordered).
 *   Wave 61 (C6, probes/CRI_cft_W61c6a.py; source unchanged): the table is const in retail's
 *   schedule. build/t's replay of both scheduler passes (tools/schedsim.py's model, retail's
 *   registers) gives retail's block of rows 1-3 exactly only when the table loads (lbzx) do not
 *   alias the out[] stores while the source bytes (lbz) still do; `const Uint8 *tbl` does that
 *   (wave 60's a4pi_b3 form: 103 -> 19 rows), and const CftDst * / const CftArg * as well (the
 *   signature fn_8040A30C already has) lets the entry loads pass the stmw: 11 rows. Every const
 *   parameter costs one number; with the outer loop as a while (one fewer) and rows 2-4's words in
 *   two array elements (w[2]) the count is retail's @108/@171 with 139 instructions as retail
 *   (c3_w2_wh, NOT APPLIED: the lifetimes pragma and the array are contrived and it does not
 *   match). Left there: (1) row 4's words take r26 and s4's pitch - 4 r27 (retail r27 / r26): row 4
 *   needs elements of its own and s4 numbered above them (autowant/colsim: s4 between the row-4
 *   elements and row 1's temporaries), i.e. s4 itself an array element; at retail's count there is
 *   no room for those elements; (2) the entry block's add r30 (next) before slwi r0 (pitch * 4):
 *   pass 0 must see next's add after the hoisted pitch * 4, which `next` assigned in the outer
 *   loop gives, but then the sum is a hoisted temporary and every local moves (185 rows).
 * .bss and .rodata end 4 and 5 bytes short of retail's 8-aligned split ends: padding (wave 59,
 *   flipped in the worktree: the linked .rodata and .data equal retail's word for word and the
 *   next unit's .bss starts at 0x805E0720). .text is the .bss-order stand-in's 52 bytes over
 *   (dropped by the link), less fn_8040A0E0's missing instruction. */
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
    Float32 *tbl2;          /* 0x48 */
    Float32 *tbl1;          /* 0x4C */
    Float32 *tbl0;          /* 0x50 */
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
/* The three {alpha, r, g, b} tables (four floats per entry, indexed (i << 2) + k). */
static Float32 *lbl_805E0408;
static Float32 *lbl_805E040C;
static Float32 *lbl_805E0410;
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
void fn_80409E1C(Float32 *tbl) {
    Sint32 i;
    lbl_805E0410 = tbl;
    lbl_805E040C = tbl + 0x400;
    lbl_805E0408 = tbl + 0x800;
    fn_8040A630(lbl_805E0614, lbl_805E0514, lbl_805E0414);
    fn_8040A4A8(lbl_80569E38, lbl_805E03E4);
    i = 0;
    while (i < 256) {
        lbl_805E0410[(i << 2) + 1] = lbl_805E03E4[0] * (Float32)lbl_805E0614[i];
        lbl_805E0410[(i << 2) + 2] = lbl_805E03E4[3] * (Float32)lbl_805E0614[i];
        lbl_805E0410[(i << 2) + 3] = lbl_805E03E4[6] * (Float32)lbl_805E0614[i];
        lbl_805E0410[i << 2] = 255.0f;
        lbl_805E040C[(i << 2) + 1] = lbl_805E03E4[1] * ((Float32)lbl_805E0514[i] - 128.0f);
        lbl_805E040C[(i << 2) + 2] = lbl_805E03E4[4] * ((Float32)lbl_805E0514[i] - 128.0f);
        lbl_805E040C[(i << 2) + 3] = lbl_805E03E4[7] * ((Float32)lbl_805E0514[i] - 128.0f);
        lbl_805E0408[(i << 2) + 1] = lbl_805E03E4[2] * ((Float32)lbl_805E0414[i] - 128.0f);
        lbl_805E0408[(i << 2) + 2] = lbl_805E03E4[5] * ((Float32)lbl_805E0414[i] - 128.0f);
        lbl_805E0408[(i << 2) + 3] = lbl_805E03E4[8] * ((Float32)lbl_805E0414[i] - 128.0f);
        i++;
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
        return;
    }
    fn_8040A0E0(&dst, &arg, m);
}
#pragma opt_propagation reset


/* Keys alpha from a luminance plane through the byte table: each 4x4 block of the RGBA8 texture's
 * AR half gets tbl[Y] as alpha. */
void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {
    Sint32 s3;
    Uint8 *src;
    Sint32 s2;
    Sint32 y;
    Sint32 bw;
    Sint32 bh;
    Sint32 pitch;
    Uint32 *out;
    Sint32 s1;
    Sint32 next;
    Sint32 s4;
    Sint32 width;
    Sint32 x, skip;
    Uint32 a, b;
    width = (Sint32)arg->f04;
    bw = width / 4;
    bh = (Sint32)arg->f08 / 4;
    pitch = (Sint32)dst->f0C;
    skip = ((Sint32)arg->f0C - width) / 4;
    next = pitch * 3 + (pitch - width);
    out = arg->f00;
    src = dst->f00;
    for (y = 0; y < bh; y++) {
        x = 0;
        while (x < bw) {
            s1 = pitch - 4;
            s2 = pitch - 4;
            s3 = pitch - 4;
            a = tbl[*src++] << 24;
            a |= tbl[*src++] << 8;
            b = tbl[*src++] << 24;
            b |= tbl[*src++] << 8;
            out[0] = out[0] & (a | 0xFF00FF);
            out[1] = out[1] & (b | 0xFF00FF);
            s1 += (Sint32)src;
            a = (tbl[((Uint8 *)s1)[0]] << 24) | (tbl[((Uint8 *)s1)[1]] << 8);
            b = (tbl[((Uint8 *)s1)[2]] << 24) | (tbl[((Uint8 *)s1)[3]] << 8);
            out[2] = out[2] & (a | 0xFF00FF);
            out[3] = out[3] & (b | 0xFF00FF);
            s1 += 4;
            s2 += s1;
            a = (tbl[((Uint8 *)s2)[0]] << 24) | (tbl[((Uint8 *)s2)[1]] << 8);
            b = (tbl[((Uint8 *)s2)[2]] << 24) | (tbl[((Uint8 *)s2)[3]] << 8);
            out[4] = out[4] & (a | 0xFF00FF);
            out[5] = out[5] & (b | 0xFF00FF);
            s2 += 4;
            s3 += s2;
            a = (tbl[((Uint8 *)s3)[0]] << 24) | (tbl[((Uint8 *)s3)[1]] << 8);
            b = (tbl[((Uint8 *)s3)[2]] << 24) | (tbl[((Uint8 *)s3)[3]] << 8);
            out[6] = out[6] & (a | 0xFF00FF);
            out[7] = out[7] & (b | 0xFF00FF);
            s3 += 4;
            s4 = pitch - 4;
            s4 += s3;
            src = (Uint8 *)(s4 - pitch * 4 + 4);
            out += 16;
            x++;
        }
        src += next;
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
    y = 0;
    while (y < bh) {
        x = 0;
        while (x < bw) {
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
            x++;
        }
        src += pw * 3;
        out += skip * 16;
        y++;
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
    Sint32 i, v, j, t, j0;     /* the ramps reuse i/v and j/t (retail's copies v = i, t = j) */
    i = 0;
    v = 0;
    while (i < 16) {
        r0[i++] = v++;
        r0[i++] = v;
        v += 2;
    }
    while (i < 0xB0) {
        r0[i] = v;
        r0[i + 1] = v;
        v++;
        i += 2;
    }
    for (; i < 0xC0; i++) {
        r0[i] = v;
        v++;
    }
    for (; i < 0x100; i++) {
        r0[i] = v < 0xFF ? v : 0xFF;
        v += 2;
    }
    i = 0x80;
    v = i;
    for (; i > 0x68; i -= 3) {
        r1[i] = v;
        r2[i] = v;
        r1[i - 1] = v;
        r2[i - 1] = v;
        r1[i - 2] = v;
        r2[i - 2] = v;
        v--;
    }
    for (j = i; j >= 0; j--) {
        t = v * j / i;
        r1[j] = t;
        r2[j] = t;
    }
    j = 0x80;
    t = j;
    for (; j < 0x98; j += 3) {
        r1[j] = t;
        r2[j] = t;
        r1[j + 1] = t;
        r2[j + 1] = t;
        r1[j + 2] = t;
        r2[j + 2] = t;
        t++;
    }
    j0 = j;
    for (; j <= 0xFF; j++) {
        v = t + (0xFF - t) * (j - j0) / (0xFF - j0);
        r1[j] = v;
        r2[j] = v;
    }
}

/* Finish. Retail's body is a bare blr, and its .rodata keeps an unreferenced 0.0f (@171) after the
 * matrix inversion's 1.0f. Not the original's code: the dead `z = 0.0f` reaches the register
 * allocator under opt_dead_assignments off, which deletes it (the code stays blr, so the program
 * is the same), but the constant is emitted for it, numbered @171 as in retail, and force_active
 * marks the constant so that the link keeps it although nothing reads it. It steers .rodata only:
 * the wave 57-58 stand-in that stored the constant to lbl_805E03C0 was dropped by the link with
 * its constant, which left the linked .rodata 4 bytes short (wave 59, C6). */
#pragma opt_dead_assignments off
#pragma force_active on
void fn_8040AB94(void) {
    Float32 z;
    z = 0.0f;
}
#pragma force_active reset
#pragma opt_dead_assignments reset

// lbl_8051A258: cft build
static const char lbl_8051A258[] =
    "\nCRI CFT/GC Ver.1.72 Build:Feb 28 2005 19:35:58\n\0Append: MW2407 GC20Apr2004Patch2\n";
/* Init: publishes the banner and builds the coefficient tables. */
void fn_8040AB98(void) {
    lbl_805E0718 = lbl_8051A258;
    fn_80409D20();
}
