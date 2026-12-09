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
 * Matching since wave 65 (8/8; every function written in wave 49). fn_804091B4 and fn_8040977C are compiled C with
 * asm statements, not hand-written routines: besides the ps_/psq_ body they hold the compiler's own
 * code (signed /4 as srawi+addze, loop counters and products kept in stack slots, as GC/2.7 does for
 * the non-register locals of a function with asm statements), and fn_8040977C loads 255.0f from this
 * file's literal pool (0x8051A20C, shared with fn_80408740's clamp), which only compiled code can
 * name. GC/2.7 has no paired-single intrinsics (__psq_l compiles as a call; __dcbz exists), so the
 * ps work is an asm statement on register variables. (An asm function with fralloc gives the same
 * stfd/psq_st + stmw frame, so the prologue alone does not decide it.)
 *
 * Wave 49: the clamp of the two key tables is an inline function, cft_clip(): its arguments are
 * evaluated right to left, which puts 255.0 ahead of 68.0 in the literal pool as retail has it (a
 * macro or an if/else does not), and gives retail's separate result register. With it and the Cb/Cr
 * tables addressed through their own pointers, fn_80408740, fn_80408BB8 and fn_80408F2C differ from
 * retail only in the entry block's schedule: retail issues the first lfs before the two addi that
 * set up the Cb/Cr pointers; ours puts the addi first. Tried: the pointers as statements, in the for
 * init, &tbl[0x100], (tbl + 0x100)[i], tbl[i + 0x100], a 2-D or struct view (those three collapse
 * into one pointer with displacements), declaration orders, each opt_ pragma.
 * Wave 50 (S1, tools/schedtrace.py, probes/CRI_cftcnv_W50s1.py): the block is the ENTRY block, so it
 * is scheduled once, after allocation, without the opcode-class rule; every candidate has height
 * 2 and frees nothing, so the input order decides, and the input has the two addi ahead of the
 * hoisted float loads (lis/addi of the pool and `li 128` first, then addi r10, addi r11, lfs f9,
 * li r12, lfd, lis 0x4330, the other lfs). Retail's schedule fits an input with the loads ahead
 * of the addi. The dead-instruction lever of CRI/mpv_coef does not apply (the block is already
 * scheduled after allocation only). Tried: i = 0 / v = 0 ahead of the pointers (6 rows, no
 * change), the pointers formed inside the loop (const, unsigned casts: folded into displacements,
 * 35 to 49), set on the first pass of the loop (125), a no-op mask on the index (52).
 * fn_804091B4/fn_8040977C (68%): the asm body is retail's, transcribed with the C register variables
 * by name; the C part's register assignment is still far off (GC/2.7 puts the register variables in
 * other registers, saves r14 and folds zero into the asm as li).
 * Wave 53 (C6): fn_80409C84 matches as CRI/cft.c's fn_8040A044 does: CftDst is 40 bytes (with 44
 * GC/2.7 rounds the locals to 8 below the saved r31: frame 0x60), the parameters are const (loads
 * issued ahead of the prologue's saves) and opt_propagation is off (a0 stays a local).
 * fn_80409D20 (18 rows): retail stores y third (after the two Cb tables) although it computes it
 * first; storing it there (also from a named value, all 120 pointer declaration orders) moves the
 * pointer registers and scores worse (probes/CRI_cftcnv_W53c6b.py).
 * Wave 57 (C6): retail numbers fn_80408740's first constant @55 (and its 255.0f @62); ours are @63
 * and @70, so 8 more temporaries come before it (the constants' order agrees). CRI/cft.c's header
 * lists what costs a number: here fn_80408740's four for loops as while loops give 4 back with
 * the same code (@59, probes/CRI_cftcnv_W57c6b.py); cft_clip costs 3 for its definition and 1-2
 * per expansion, but the clamp written out loses retail's constant order (39 rows). The Cb/Cr
 * loop as an expanded inline (W57c6a) does not fix the entry block. Not applied: the numbers
 * must come out at retail's before the source changes.
 * Wave 58 (C5): applied. The other 4 are reused variables: under opt_lifetimes each later loop's
 * reuse of i, and the second ramp's reuse of v, is a new lifetime that costs a number. With the
 * while loops, a counter per loop and a value per ramp, the pool is @55 and the 255.0f @62 as in
 * retail, and the whole unit's code is byte-identical to the for/i/v form (one value shared by
 * the ramps gives @56; the ramp value as a chained assignment gives @55 but other code)
 * (probes/CRI_cftcnv_W58C5e.py).
 * fn_80409D20, wave 58 (probes/CRI_cftcnv_W58C5.py): the y product as a declared local stored at
 * once, with opt_propagation off for the function, gives retail's float registers (11 rows).
 * Left: the GPR entry (retail colours the coefficient table's lis after the pool's lis and addi,
 * colsim: its node would have to be numbered among the declared locals; the pool's address is
 * numbered first in every form tried, the table as a local, as globals indexed in the loop, with
 * opt_pointer_analysis) and the y store's position (storing y third moves the y product off f8).
 * Wave 59 (C5): 6/8 match. fn_80408BB8's colour entries are 0.0f (a0 is only the alpha). The three
 * converters take the table as void * (SFX's callback type) and copy it into a typed local: that
 * copy is scheduled late in the pass before allocation, so the Cb/Cr addi become ready after the
 * hoisted lfs, as in retail. (The wave 50 note above is wrong: the first code block is scheduled
 * in pass 0, with the opcode-class rule, and merged into the entry block for pass 1.) fn_80409D20:
 * the GQR word and the five tables are separate statics; GC/2.7 pools them into one .bss block in
 * the order of first use, and its alias analysis lets the scheduler sink the y store behind the
 * Cb stores (with one struct they stay in source order, 11 rows; probes/CRI_cftcnv_W59C5k.py, r).
 * fn_804091B4/fn_8040977C: GC/2.7 takes every register an asm statement names out of the
 * allocator for the whole function (tools/alloctrace.py: K = 16 with the GQR blocks' r0, r3, r5
 * and r6 named, which put ystr and ystr2 in stack slots). The GQR save and restore as C around
 * mfspr/mtspr on register variables give retail's sequence (fn_8040977C's c spilled to 0x10 and
 * reloaded) and frame: 68 to 72% and 68 to 78% (W59C5q, z, aa). An asm statement's instructions
 * are IR, scheduled with the C code and coloured like it: an asm `li zero, 0` is rematerialised
 * as C's is, and an asm `lis` on a register variable is rematerialised and lost (invalid code).
 * With the inner asm's registers as variables too, retail's registers read as one colouring
 * (volatile r0, r3 and up, then r31 down, in declaration order), and one order of the 27
 * variables gives r15..r28 (W59C5s). Not applied, it scores lower: zero (one li, spill cost 15)
 * is spilled first where retail spills the cpw * 4 and skip * 64 steps, and retail takes the table
 * pointers from the reloaded c (one object), which fn_80409D20 rules out (W59C5t..ac). The opt_
 * pragmas change nothing in these two functions (W59C5n).
 * Wave 60 (C5): `#pragma optimizewithasm off` round both converters (211 to 132 rows and 212 to
 * 166; probes/CRI_cftcnv_W60C5a.py): their asm statements are then kept as written, neither
 * scheduled with the C code nor pruned, which is how a hand-scheduled block is compiled. ystr
 * and ystr2 are set at the top of the row loop: loop-invariant code motion puts them in the
 * loop's preheader, a block of its own when the peephole runs, and the peephole forwards an
 * srwi + slwi pair only inside one block, so both shifts stay as in retail (set before the loop
 * they become clrrwi and rlwinm). That lets the peephole stay on, which fn_8040977C needs for
 * its lis + lfs of 255.0f (peephole off gives lis, addi, lfs 0), so the unforwarded shifts are
 * no sign of hand-written code. Left in fn_8040977C's asm body: two pairs retail keeps (clrlwi
 * r16 + slwi r10, r16, 2; extrwi r10 + slwi r12, r10, 2), which every GC compiler from 1.3.2 to
 * 3.0a5.2 forwards inside an asm statement with the peephole on (a label or a second asm
 * statement between them does not stop it); opword for the two slwi gives 2 rows (W60C5h), not
 * applied. fn_804091B4 has such pairs too and fits the peephole off with its GQR save and
 * restore as asm statements. In it
 * retail uses r0 only for the GQR word, zero and the reload, so naming r0 in the asm statements
 * costs nothing: with the other block registers as variables (K = 28) and arg->f00 loaded into a
 * local that out0 and out1 are taken from (retail's mr r3, r17) the prologue is retail's but for
 * y, which retail keeps in a stack slot and GC/2.7 in a register (W60C5g r0p, 194 rows, not
 * applied; a volatile y gives retail's loads and stores of y, so y's spill is the step left).
 * Wave 61 (C5): applied, fn_8040977C 166 to 165 rows: arg->f00 through a local p that out0 and
 * out1 are taken from (retail's mr and addi from one register; probes/CRI_cftcnv_W61C5g.py n_c_p).
 * LEAD, not applied because it is contrived and does not match yet: a 48-row form, re-applicable
 * by name as probes/CRI_cftcnv_W61C5h.py loops48 (W61C5c, d). The two pairs left by wave 60 are
 * kept by a block boundary, not by the peephole: an empty constant loop
 * `for (k = 0; k < 1; k++) {}` between two asm statements (split after ps_merge11 f1, f0, f3)
 * compiles to no code but ends the pcode block, and the forward peephole merges only inside one
 * block (166 to 153; the loop's bound does not matter; a second asm statement alone does not end
 * the block). The GQR word goes through the static itself (no c): the tables then come from the
 * pool base that GC/2.7 keeps in a stack slot, as retail's do. Every GPR of the asm body as a
 * register variable (W59C5s's order; the scratch ones t8..t25 are placeholders named after
 * retail's registers) spilled zero first: spill cost is defs x weight + uses x 2 x weight (weight
 * 1 outside loops, 8 in a loop body), and a rematerialisable li costs uses minus defs, 15 for
 * zero. A second empty loop at the head of the inner body puts the dcbz uses in a block weighted
 * 512 (zero 1023), so zero stays in r29 and the spills are retail's but one (209 to 50). skip
 * holding the * 16 (retail's slwi r12, r0, 4 ahead of the loop; 47) and p (48, kept for retail's
 * data flow). Without the two loops these forms lose: 208 with the register variables, 193 named,
 * 193/194 with skip * 16 on wave 60's form (W61C5g). Left in the lead: retail also spills cpw * 4
 * (0x18; GC/2.7 colours it r14 and saves r14): round 0 needs one more unit of pressure, which no
 * source form tried gives (build/t simulations: a clone of a long-lived node would; a phantom,
 * single edges, one fewer callee-saved register or y and zero live from the entry do not); then
 * q in r6, the operand order of pv1/pu1's add (retail adds the cpw step first; v + cpw, cpw + v,
 * &v[cpw] and integer casts all compile alike) and the prologue's li r29/r22 placement. Worse:
 * optimizewithasm on (343), the GQR save through c with the C store between asm statements (53),
 * u and v as plain locals (191). fn_804091B4 stays at 133 (W61C5e, f): its peephole is off, so the
 * block boundaries change nothing there (137 to 139); the all-variable form (229 to 232) colours
 * y r14 in round 1 where retail spills it, also with a declaration order that a colouring
 * simulation with y spilled gives retail's registers for. In both functions retail spills exactly
 * one value more than GC/2.7 does here and saves from r15, not r14.
 * Wave 65 (C5): fn_8040977C matches (its comment): dst and arg as pointers to const (a load
 * through a pointer to const gets no alias edge from the GQR word's store), the tables named in
 * the asm's first-use order with an uncalled stand-in, cftcnv_order, holding the .bss pool's
 * order.
 * Wave 65 (C8): fn_804091B4 matches (its comment): dst and arg const as in fn_8040977C, dst->f0C in
 * a declared local, cpw and skip each scaled in two steps, plus the contrived forms its comment
 * lists (register-variable twins, the dead multiply chain, empty loops). 8/8: the unit links; its
 * .text is 52 bytes over retail's only by cftcnv_order, which the link drops. */
#include "CRI/c8.h"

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
    void *f18[4];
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

void fn_8040A044(const CftFrm *frm, const CftSrc *src, Uint8 *const *mode); /* cft.c */
void fn_80409E1C(CftEnt *tbl);                               /* cft.c */
void fn_80408F2C(Sint32 mode, Sint32 lo, Sint32 hi, void *p);
void fn_80408740(void *p, Uint8 a0, Uint8 a1, Uint8 a2);
void fn_80408BB8(void *p, Uint8 a0, Uint8 a1, Uint8 a2);
void fn_80409C84(const CftFrm *frm, const CftSrc *src, const Uint32 *mode);
void fn_804091B4(const CftDst *dst, const CftArg *arg, register CftEnt *tbl);
void fn_8040977C(const CftDst *dst, const CftArg *arg);

/* The GQR4 value the converters save, and the YCbCr coefficient tables (fn_80409D20, read by
 * fn_8040977C).  Separate statics, not one struct (wave 59): GC/2.7 pools them into one .bss
 * block in the order of their first use (fn_804091B4's GQR save, then fn_8040977C's table
 * pointers), and its alias analysis keeps stores to different statics apart, which lets
 * fn_80409D20's scheduler sink the y store behind the two Cb stores as retail does (with one
 * struct the five stores stay in source order).  The Y table is cache-line aligned: the 28 bytes
 * at 0x805DFFA4 are the pool's padding before it. */
static Uint32 lbl_805DEFA0;                                     /* GQR4 */
static Float32 lbl_805DEFA4[256];                               /* 1.596 (Cr - 128) */
static Float32 lbl_805DF3A4[256];                               /* -0.813 (Cr - 128) */
static Float32 lbl_805DF7A4[256];                               /* 2.017 (Cb - 128) */
static Float32 lbl_805DFBA4[256];                               /* -0.392 (Cb - 128) */
static Float32 lbl_805DFFC0[256] __attribute__((aligned(32)));  /* 1.164 (Y - 16) */

/* Clamps x into [lo, hi]. */
static inline Float32 cft_clip(Float32 x, Float32 lo, Float32 hi) {
    return x < lo ? lo : (x > hi ? hi : x);
}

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
 * alpha ramp over Y (a0 below 48, a ramp from 68 up to 123, a ramp down from 247).  SFX hands
 * the table over as an untyped pointer (fn_803D0FFC's callback); its typed copy tbl is what puts
 * the Cb/Cr pointers after the hoisted constants in the entry block (see the header, wave 59). */
void fn_80408740(void *p, Uint8 a0, Uint8 a1, Uint8 a2) {
    CftEnt *tbl = p;
    CftEnt *cb = tbl + 0x100;
    CftEnt *cr = tbl + 0x200;
    Sint32 i, j, k, m;
    Float32 v, w;
    i = 0;
    while (i < 256) {
        cb[i][3] = 2.017f * (Float32)(i - 128) + 0.5f;
        cb[i][2] = -0.392f * (Float32)(i - 128) + 0.5f;
        cb[i][1] = 0.0f;
        cb[i][0] = 0.0f;
        cr[i][3] = 0.0f;
        cr[i][2] = -0.813f * (Float32)(i - 128) + 0.5f;
        cr[i][1] = 1.596f * (Float32)(i - 128) + 0.5f;
        cr[i][0] = 0.0f;
        i++;
    }
    j = 0;
    while (j < 48) {
        tbl[j][3] = -18.130136f;
        tbl[j][2] = -18.130136f;
        tbl[j][1] = -18.130136f;
        tbl[j][0] = a0;
        j++;
    }
    k = 48;
    while (k < 130) {
        v = 4.6363635f * cft_clip((Float32)k - 68.0f, 0.0f, 255.0f) + 0.5f;
        tbl[k][3] = v;
        tbl[k][2] = v;
        tbl[k][1] = v;
        tbl[k][0] = a1;
        k++;
    }
    m = 130;
    while (m < 256) {
        w = 2.2972972f * cft_clip(247.0f - (Float32)m, 0.0f, 255.0f) + 0.5f;
        tbl[m][3] = w;
        tbl[m][2] = w;
        tbl[m][1] = w;
        tbl[m][0] = a2;
        m++;
    }
}

/* The alpha table of the second luminance-key mode (a0 and zero colour below 9, a ramp from 16 up
 * to 126, a ramp down from 251); the table comes in untyped as for fn_80408740. */
void fn_80408BB8(void *p, Uint8 a0, Uint8 a1, Uint8 a2) {
    CftEnt *tbl = p;
    CftEnt *cb = tbl + 0x100;
    CftEnt *cr = tbl + 0x200;
    Sint32 i;
    Float32 v;
    for (i = 0; i < 256; i++) {
        cb[i][3] = 2.017f * (Float32)(i - 128) + 0.5f;
        cb[i][2] = -0.392f * (Float32)(i - 128) + 0.5f;
        cb[i][1] = 0.0f;
        cb[i][0] = 0.0f;
        cr[i][3] = 0.0f;
        cr[i][2] = -0.813f * (Float32)(i - 128) + 0.5f;
        cr[i][1] = 1.596f * (Float32)(i - 128) + 0.5f;
        cr[i][0] = 0.0f;
    }
    for (i = 0; i < 9; i++) {
        tbl[i][3] = 0.0f;
        tbl[i][2] = 0.0f;
        tbl[i][1] = 0.0f;
        tbl[i][0] = a0;
    }
    for (i = 9; i < 134; i++) {
        v = 2.3181818f * cft_clip((Float32)i - 16.0f, 0.0f, 255.0f) + 0.5f;
        tbl[i][3] = v;
        tbl[i][2] = v;
        tbl[i][1] = v;
        tbl[i][0] = a1;
    }
    for (i = 134; i < 256; i++) {
        v = 2.3181818f * cft_clip(251.0f - (Float32)i, 0.0f, 255.0f) + 0.5f;
        tbl[i][3] = v;
        tbl[i][2] = v;
        tbl[i][1] = v;
        tbl[i][0] = a2;
    }
}

/* The alpha table of the linear key: the YCbCr terms of all three tables, then the alpha ramp
 * between lo and hi (rising for mode 1, falling otherwise); the table comes in untyped as for
 * fn_80408740. */
void fn_80408F2C(Sint32 mode, Sint32 lo, Sint32 hi, void *p) {
    CftEnt *tbl = p;
    CftEnt *y = tbl;
    CftEnt *cb = tbl + 0x100;
    CftEnt *cr = tbl + 0x200;
    Sint32 i, n;
    Float32 v, s;
    for (i = 0; i < 256; i++) {
        v = 1.164f * (Float32)(i - 16) + 0.5f;
        (*y)[3] = v;
        (*y)[2] = v;
        (*y)[1] = v;
        y++;
        (*cb)[3] = 2.017f * (Float32)(i - 128) + 0.5f;
        (*cb)[2] = -0.392f * (Float32)(i - 128) + 0.5f;
        (*cb)[1] = 0.0f;
        (*cb)[0] = 0.0f;
        cb++;
        (*cr)[3] = 0.0f;
        (*cr)[2] = -0.813f * (Float32)(i - 128) + 0.5f;
        (*cr)[1] = 1.596f * (Float32)(i - 128) + 0.5f;
        (*cr)[0] = 0.0f;
        cr++;
    }
    n = hi - lo;
    s = 255.0f / (Float32)n;
    if (mode == 1) {
        for (i = 0; i < 256; i++) {
            if (i < lo) {
                tbl[i][0] = 255.0f;
            } else if (i > hi) {
                tbl[i][0] = 0.0f;
            } else {
                tbl[i][0] = s * (Float32)(n - (i - lo));
            }
        }
    } else {
        for (i = 0; i < 256; i++) {
            if (i < lo) {
                tbl[i][0] = 0.0f;
            } else if (i > hi) {
                tbl[i][0] = 255.0f;
            } else {
                tbl[i][0] = s * (Float32)(i - lo);
            }
        }
    }
}

/* Converts planar YCbCr (4:2:0) to the RGBA8 texture through the coefficient tables tbl, two
 * pixel pairs at a time in paired singles: each 4x4 block is two cache lines (AR, then GB),
 * cleared with dcbz and filled with psq_st through GQR4 (u8, no scale), which is saved first and
 * restored at the end.  The block body is hand-scheduled paired-single code in asm volatile
 * statements on the function's register variables (every GPR of the body is one: t9..t28 are
 * placeholders named after retail's registers); the loops, the strides (spilled to stack slots)
 * and the GQR save and restore are the compiler's.  Unlike fn_8040977C it is compiled with
 * optimizewithasm on: asm volatile keeps the body as written (off, with plain asm: 17 rows).
 * Matches (wave 65, C8; probes/CRI_cftcnv_W65C8a.py r_y0).  The way there (waves 62-64, probes
 * W62C8a-W64C8a): arg->f00 through p; C ahead of the block's asm, which gives the block loop
 * weight 64; the dead multiply chain kk/kd for retail's seven round-0 spills and stmw r15.
 * Wave 65:
 * (1) The loop registers (tools/spillsim.py): t15 is pushed first in the final round once its one
 * base-register use goes through s15 (no r0 edge) and ystr's second name ystr0 is pushed ahead
 * of it, so the degree pass cascades from t15 and hands out retail's registers (212 to 39 rows).
 * (2) The peephole stays on (it folds lbl@l into the stw as retail has it); three empty loops
 * split the asm body where retail keeps a shift pair or an addi unmerged (39 to 34).
 * (3) As in fn_8040977C: dst and arg are pointers to const (the dst->f0C load no longer waits
 * behind the GQR word's store), and pv1/pu1 add the shift first (34 to 18).
 * (4) The entry block: tools/schedsim.py's pass-0 scheduler on each statement order, spillsim on
 * the result, then pass 1 re-run with retail's registers (build/t, not kept).  Retail colours
 * dst->f0C after skip and cpw (r16), so it is a declared local, yp, not a temporary (temporaries
 * are numbered above every local); cpw and skip keep both their steps in one register each; cpw
 * is halved before out1 is set and skip's * 16 comes last (skip's shift after ypw's, cpw's and
 * out1's in the first scheduling pass); ypw is declared before skip (18 to 0).
 * Each contrived form is commented where it stands and each is needed (taken out: r_kl1 1,
 * r_kl2 2, r_kl3 2, r_pv 2 rows; simulated colours wrong: r_const 5, r_kk 36, r_s15 32, r_tw 21,
 * r_cpw 3, r_skip 1, r_w 3). */
void fn_804091B4(const CftDst *dst, const CftArg *arg, register CftEnt *tbl) {
    register Uint32 *out0;
    register Uint32 *out1;
    register Uint32 *ys;
    register Uint16 *pu0;
    register Uint16 *pv0;
    register Sint32 t9;
    register Uint16 *u;
    register Uint16 *v;
    register CftEnt *ut;
    register CftEnt *vt;
    register Uint16 *pu1;
    register Uint16 *pv1;
    register Sint32 t28;
    register Sint32 ystr2;
    register Sint32 ystr;
    register Sint32 t25;
    register Sint32 t24;
    register Sint32 t23;
    register Sint32 t22;
    register Sint32 t21;
    register Sint32 t20;
    register Sint32 t19;
    register Sint32 t18;
    register Sint32 t17;
    register Sint32 t16;
    register Sint32 t15;
    /* Contrived, not the original's code: a second name for t15 in its one use as a base
     * register (add s15, tbl, t16 / lfs f9, 0x4(s15) in the third quarter; the same register
     * and value).  It takes that use's r0 edge off t15, so t15 is pushed first in the final
     * round and the degree pass hands out the loop registers in retail's order (r15 last). */
    register Sint32 s15;
    /* Contrived, not the original's code: ystr's second name (see the copies in the row loop),
     * numbered between zero and t15: pushed first in the final round, it lets t15 cascade
     * and is coloured last, with ystr's register, so the copies vanish as self-moves. */
    register Sint32 ystr0;
    register Sint32 zero;
    register Uint32 g;
    register Uint32 q;
    register Uint32 g2;
    Sint32 y, bw, bh, x;
    Uint32 ypw;
    Sint32 skip;
    Uint32 cpw;
    Sint32 yp;
    Uint32 *p;
    Sint32 k;
    Sint32 kk, kd;
    ut = tbl + 0x100;
    vt = tbl + 0x200;
    asm {
        mfspr g, GQR4
    }
    lbl_805DEFA0 = g;
    asm {
        li q, 4
        oris q, q, 4
        mtspr GQR4, q
    }
    zero = 0;
    yp = (Sint32)dst->f0C;
    bw = yp / 4;
    bh = (Sint32)arg->f08 / 4;
    skip = ((Sint32)arg->f0C - yp) / 4;
    u = dst->f04;
    v = dst->f08;
    ypw = (Uint32)yp / 4;
    ys = dst->f00;
    p = arg->f00;
    out0 = p;
    /* Contrived spelling of cpw = dst->f10 / 2 (the same value): one variable over both steps
     * keeps the load and the shift in one register, retail's lwz r15 / srwi r15, r15, 1. */
    cpw = (Uint32)dst->f10;
    cpw /= 2;
    out1 = p + 8;
    /* Contrived spelling of skip = (arg->f0C - yp) / 4 * 16 (the same value, ahead of the
     * loop): skip holds both steps in one register, retail's addze r9 / slwi r9, r9, 4. */
    skip *= 16;
    for (y = 0; y < bh; y++) {
        /* Contrived, not the original's code: ystr through a second name, ystr0 (see its
         * declaration and the copy at the end of the inner body). */
        ystr0 = ypw * 4;
        ystr = ystr0;
        ystr2 = ypw * 8;
        pu0 = u;
        pv0 = v;
        /* Contrived spelling of v + cpw and u + cpw (the same addresses): GC/2.7 keeps the
         * written operand order of an integer add when one operand is a shift, which gives
         * retail's add rD, step, v. */
        pv1 = (Uint16 *)((cpw << 1) + (Uint32)v);
        pu1 = (Uint16 *)((cpw << 1) + (Uint32)u);
        for (x = 0; x < bw; x++) {
            /* Contrived, not the original's code: kk is read only by the dead kd = kk * 3 after
             * the row loop, which the allocator deletes after round 0's liveness, so neither
             * multiply is emitted; in round 0 kk holds one more register over both loops, which
             * makes the allocator spill retail's seven values (stmw r15).  As C ahead of the asm it
             * also gives the block loop its own weight (64). */
            kk = (Uint32)ys * 3;
            asm volatile {
                lwz t16, 0x0(ys)
                lhz t9, 0x0(pu0)
                lhz t22, 0x0(pv0)
                dcbz out0, zero
                dcbz out1, zero
                rlwinm t19, t16, 20, 20, 27
                clrlslwi t25, t16, 24, 4
                rlwinm t17, t22, 28, 20, 27
                add t17, vt, t17
                rlwinm t15, t16, 12, 20, 27
                rlwinm t21, t16, 28, 20, 27
                add t16, tbl, t15
                add t20, tbl, t19
                clrlslwi t22, t22, 24, 4
                add t23, vt, t22
                rlwinm t18, t9, 28, 20, 27
                add t18, ut, t18
                clrlslwi t22, t9, 24, 4
                add t24, ut, t22
                add t28, tbl, t25
                add t22, tbl, t21
                lfs f6, 0x4(t16)
                lfs f7, 0x4(t20)
                lfs f12, 0x4(t17)
                ps_merge11 f1, f6, f7
                lfs f10, 0xc(t18)
                lfs f31, 0x8(t17)
                lfs f30, 0x8(t18)
                lfs f8, 0x4(t22)
                ps_add f27, f1, f12
                lfs f9, 0x4(t28)
                ps_add f31, f31, f30
                lfsx f0, tbl, t15
                ps_add f23, f1, f10
                lfs f29, 0x8(t23)
                lfs f28, 0x8(t24)
                ps_add f25, f1, f31
                ps_merge11 f2, f8, f9
                lfs f13, 0x4(t23)
                ps_add f29, f29, f28
                lfs f11, 0xc(t24)
                ps_merge00 f19, f25, f23
                lfsx f3, tbl, t19
                ps_merge10 f21, f0, f27
                lfsx f4, tbl, t21
                ps_add f26, f2, f13
                lfsx f5, tbl, t25
                ps_add f22, f2, f11
                ps_add f24, f2, f29
                ps_merge10 f20, f4, f26
                ps_merge11 f27, f3, f27
                ps_merge00 f18, f24, f22
                ps_merge11 f26, f5, f26
                ps_merge11 f23, f25, f23
                ps_merge11 f22, f24, f22
                psq_st f21, 0x0(out0), 0, 4
                psq_st f27, 0x2(out0), 0, 4
                psq_st f20, 0x4(out0), 0, 4
                psq_st f26, 0x6(out0), 0, 4
                psq_st f19, 0x0(out1), 0, 4
                psq_st f23, 0x2(out1), 0, 4
                psq_st f18, 0x4(out1), 0, 4
                psq_st f22, 0x6(out1), 0, 4
                extrwi t15, t9, 8, 16
                lfs f31, 0x8(t17)
                lwzx t16, ys, ystr
                rlwinm t17, t16, 12, 20, 27
                add t9, tbl, t17
                lfsx f0, tbl, t17
                lfs f6, 0x4(t9)
                extrwi t9, t16, 8, 8
            }
            /* Contrived, not the original's code: compiles to nothing, but splits the pcode
             * block, and the forward peephole merges shift pairs only inside one block, so
             * retail's extrwi + slwi pair on either side stays unmerged. */
            for (k = 0; k < 1; k++) {}
            asm volatile {
                slwi t18, t9, 4
                slwi t19, t15, 4
                add t9, tbl, t18
                rlwinm t17, t16, 28, 20, 27
                lfs f7, 0x4(t9)
                clrlslwi t15, t16, 24, 4
                add t19, ut, t19
                add t16, tbl, t17
                ps_merge11 f1, f6, f7
                add t9, tbl, t15
                lfs f30, 0x8(t19)
                lfs f29, 0x8(t23)
                ps_add f31, f31, f30
                lfs f8, 0x4(t16)
                lfs f9, 0x4(t9)
                ps_add f27, f1, f12
                ps_add f29, f29, f28
                lfsx f3, tbl, t18
                ps_merge11 f2, f8, f9
                lfsx f4, tbl, t17
                ps_merge10 f21, f0, f27
                lfsx f5, tbl, t15
                ps_add f25, f1, f31
                ps_add f26, f2, f13
                ps_add f23, f1, f10
                ps_add f24, f2, f29
                ps_add f22, f2, f11
                ps_merge10 f20, f4, f26
                ps_merge00 f19, f25, f23
                ps_merge00 f18, f24, f22
                ps_merge11 f27, f3, f27
                ps_merge11 f26, f5, f26
                ps_merge11 f23, f25, f23
                ps_merge11 f22, f24, f22
                psq_st f21, 0x8(out0), 0, 4
                psq_st f27, 0xa(out0), 0, 4
                psq_st f20, 0xc(out0), 0, 4
                psq_st f26, 0xe(out0), 0, 4
                psq_st f19, 0x8(out1), 0, 4
                psq_st f23, 0xa(out1), 0, 4
                psq_st f18, 0xc(out1), 0, 4
                psq_st f22, 0xe(out1), 0, 4
                add ys, ys, ystr2
                lwz t16, 0x0(ys)
                lhz t9, 0x0(pu1)
                rlwinm t24, t16, 12, 20, 27
                rlwinm t20, t16, 20, 20, 27
                lhz t22, 0x0(pv1)
                rlwinm t18, t16, 28, 20, 27
                rlwinm t15, t9, 28, 20, 27
                add t23, tbl, t24
                add t21, ut, t15
                rlwinm t17, t22, 28, 20, 27
                add t28, vt, t17
                add t19, tbl, t20
                add t17, tbl, t18
                lfs f6, 0x4(t23)
                lfsx f0, tbl, t24
                clrlwi t15, t9, 24
                lfs f12, 0x4(t28)
                clrlwi t23, t22, 24
                lfs f10, 0xc(t21)
                lfs f31, 0x8(t28)
                lfs f30, 0x8(t21)
                lfs f7, 0x4(t19)
                lfsx f3, tbl, t20
                lfs f8, 0x4(t17)
                lfsx f4, tbl, t18
            }
            /* Contrived, not the original's code: as above, for the clrlwi + slwi pair. */
            for (k = 0; k < 1; k++) {}
            asm volatile {
                slwi t17, t23, 4
                ps_merge11 f1, f6, f7
                add t18, vt, t17
                clrlslwi t16, t16, 24, 4
                slwi t17, t15, 4
                ps_add f31, f31, f30
                add t17, ut, t17
                add s15, tbl, t16
                lfs f29, 0x8(t18)
                lfs f9, 0x4(s15)
                ps_add f27, f1, f12
                lfs f28, 0x8(t17)
                ps_add f25, f1, f31
                ps_merge11 f2, f8, f9
                lfs f13, 0x4(t18)
                ps_add f29, f29, f28
                lfs f11, 0xc(t17)
                ps_merge10 f21, f0, f27
                ps_add f26, f2, f13
                ps_add f23, f1, f10
                lfsx f5, tbl, t16
                ps_add f24, f2, f29
                ps_add f22, f2, f11
                ps_merge10 f20, f4, f26
                ps_merge00 f19, f25, f23
                ps_merge00 f18, f24, f22
                ps_merge11 f27, f3, f27
                ps_merge11 f26, f5, f26
                ps_merge11 f23, f25, f23
                ps_merge11 f22, f24, f22
                psq_st f21, 0x10(out0), 0, 4
                psq_st f27, 0x12(out0), 0, 4
                psq_st f20, 0x14(out0), 0, 4
                psq_st f26, 0x16(out0), 0, 4
                psq_st f19, 0x10(out1), 0, 4
                psq_st f23, 0x12(out1), 0, 4
                psq_st f18, 0x14(out1), 0, 4
                psq_st f22, 0x16(out1), 0, 4
                clrlslwi t15, t22, 24, 4
                add t18, vt, t15
                clrlslwi t9, t9, 24, 4
                lwzx t16, ys, ystr
                add t17, ut, t9
                lfs f31, 0x8(t28)
                rlwinm t23, t16, 12, 20, 27
                rlwinm t21, t16, 20, 20, 27
                clrlslwi t15, t16, 24, 4
                rlwinm t19, t16, 28, 20, 27
                add t22, tbl, t23
                add t20, tbl, t21
                add t16, tbl, t19
                add t9, tbl, t15
                lfs f6, 0x4(t22)
                ps_add f31, f31, f30
                lfs f7, 0x4(t20)
                lfs f8, 0x4(t16)
                ps_merge11 f1, f6, f7
                lfs f9, 0x4(t9)
                lfs f29, 0x8(t18)
                lfs f28, 0x8(t17)
                ps_merge11 f2, f8, f9
                lfs f13, 0x4(t18)
                ps_add f29, f29, f28
                lfs f11, 0xc(t17)
                ps_add f27, f1, f12
                lfsx f0, tbl, t23
                lfsx f3, tbl, t21
                ps_add f26, f2, f13
                ps_merge10 f21, f0, f27
                lfsx f4, tbl, t19
                ps_add f25, f1, f31
                lfsx f5, tbl, t15
                ps_add f23, f1, f10
                ps_merge10 f20, f4, f26
                ps_add f24, f2, f29
                ps_add f22, f2, f11
                ps_merge00 f19, f25, f23
                ps_merge11 f27, f3, f27
                ps_merge00 f18, f24, f22
                ps_merge11 f26, f5, f26
                ps_merge11 f23, f25, f23
                ps_merge11 f22, f24, f22
                psq_st f21, 0x18(out0), 0, 4
                psq_st f27, 0x1a(out0), 0, 4
                psq_st f20, 0x1c(out0), 0, 4
                psq_st f26, 0x1e(out0), 0, 4
                psq_st f19, 0x18(out1), 0, 4
                psq_st f23, 0x1a(out1), 0, 4
                psq_st f18, 0x1c(out1), 0, 4
                psq_st f22, 0x1e(out1), 0, 4
                addi ys, ys, 0x4
                addi out1, out1, 0x40
            }
            /* Contrived, not the original's code: as above; ends the block after addi out1, so the
             * peephole does not sink that addi to the block's end. */
            for (k = 0; k < 1; k++) {}
            asm volatile {
                subf ys, ystr2, ys
                addi pu0, pu0, 0x2
                addi pu1, pu1, 0x2
                addi pv0, pv0, 0x2
                addi pv1, pv1, 0x2
                addi out0, out0, 0x40
            }
            /* Contrived, not the original's code: ystr gets ystr0's value again, so it is the same
             * stride; the second definition keeps the copy from being propagated or hoisted. */
            ystr = ystr0;
        }
        ys += ypw * 3;
        u += cpw * 2;
        v += cpw * 2;
        out0 += skip;
        out1 += skip;
    }
    kd = kk * 3; /* dead: see kk */
    g2 = lbl_805DEFA0;
    asm {
        mtspr GQR4, g2
    }
}

/* Never called, so the linker drops it (as CRI/adxt's adxt_order): not the original's code.
 * GC/2.7 lays out this file's .bss pool in the order the code first uses each static, and
 * fn_8040977C has to name the tables in another order (below).  Naming them here first, in
 * retail's .bss order (crr, crg, cbb, cbg, ytab), keeps that layout; nothing of it is linked. */
static void cftcnv_order(Float32 **t) {
    t[0] = lbl_805DEFA4;
    t[1] = lbl_805DF3A4;
    t[2] = lbl_805DF7A4;
    t[3] = lbl_805DFBA4;
    t[4] = lbl_805DFFC0;
}

/* The packed-input twin of fn_804091B4: the same 4x4 block conversion through this file's own
 * coefficient tables (the statics above), with the alpha fixed at 255.  Hand-scheduled
 * paired-single blocks in asm statements on the function's register variables (every GPR of the
 * asm body is one: t8..t25 are placeholders named after retail's registers); loops, strides and
 * the GQR4 save and restore are the compiler's.  optimizewithasm off and the strides set in the
 * row loop as in fn_804091B4 (header, wave 60).
 * Matches (wave 65, C5; probes/CRI_cftcnv_W65C5a.py r_loop1).  The way there (header, waves
 * 61-64; probes W61C5h loops48, W62C5a sh_mid_s, W63C5a x_ys_end, W64C5a l3): arg->f00 through
 * p; skip holding the * 16 and written after out1; the GQR save's li and oris as C round the C
 * store (q in r6); pv1/pu1 with the shift first; the declaration order below; and four
 * contrived forms, each commented where it stands: an empty loop between two asm statements,
 * a dead multiply chain (kk, kd), a second name for crr (crr0) and a dead multiply of u.
 * Wave 65 closed the last 11 rows, both scheduling only:
 * (1) dst and arg are pointers to const.  GC/2.7 gives a load through a pointer to const no
 * alias edge from an earlier store, so the dst->f0C load no longer waits two cycles behind the
 * GQR word's store and issues with li r29 right after the mtspr as in retail (11 to 4 rows).
 * The function only reads both blocks.
 * (2) The row loop names the tables in the order the asm body first uses them (ytab, crr, cbb,
 * crg, cbg): loop-invariant code motion hoists them into the preheader in that order, as retail
 * builds them.  Named so here, ytab would come first in the .bss pool; cftcnv_order above keeps
 * the pool's order (4 to 0).
 * With these, the wave 61 empty loop at the head of the inner body is no longer needed (r_loop1);
 * every other contrived form still is (r_u 9, r_twin 188, r_chain 12, r_loop2 2, r_pv 2 rows
 * when removed). */
#pragma optimizewithasm off
void fn_8040977C(const CftDst *dst, const CftArg *arg) {
    register Sint32 ystr2;
    register Sint32 ystr;
    register Float32 *cbg;
    register Float32 *crg;
    register Float32 *cbb;
    register Sint32 t8;
    register Float32 *crr;
    register Sint32 t10;
    register Float32 *ytab;
    register Sint32 t12;
    register Uint32 *out0;
    register Uint32 *out1;
    register Sint32 zero;
    register Uint32 *ys;
    register Uint16 *pu0;
    register Uint16 *pv0;
    register Sint32 t25;
    register Sint32 t24;
    register Sint32 t23;
    register Sint32 y;
    register Uint16 *u;
    register Uint16 *v;
    register Uint16 *pu1;
    register Uint16 *pv1;
    register Sint32 t17;
    register Sint32 t16;
    register Sint32 t15;
    register Uint32 g;
    register Uint32 q;
    register Uint32 g2;
    register Float32 alpha;
    Sint32 bw, bh, x, k, kk, kd;
    Float32 *crr0;
    Uint32 ypw, cpw;
    Sint32 skip;
    Uint32 *p;
    alpha = 255.0f;
    asm {
        mfspr g, GQR4
    }
    q = 4;
    lbl_805DEFA0 = g;
    q |= 0x40000;
    asm {
        mtspr GQR4, q
    }
    zero = 0;
    y = 0;
    bw = (Sint32)dst->f0C / 4;
    bh = (Sint32)arg->f08 / 4;
    u = dst->f04;
    /* Contrived, not the original's code: kd is dead and the slwi is gone before code is
     * emitted, but the first scheduling pass sees it, so u's load is urgent at the cycle
     * retail issues it and the entry block's pre-allocation order is retail's. */
    kd = (Sint32)u * 4;
    p = arg->f00;
    out0 = p;
    v = dst->f08;
    ypw = (Uint32)dst->f0C / 4;
    ys = dst->f00;
    cpw = (Uint32)dst->f10 / 2;
    out1 = p + 8;
    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;
    for (; y < bh; y++) {
        ystr = ypw * 4;
        ytab = lbl_805DFFC0;
        /* Contrived, not the original's code: crr through a second name, crr0 (see the copy at
         * the end of the inner body). */
        crr0 = lbl_805DEFA4;
        crr = crr0;
        cbb = lbl_805DF7A4;
        crg = lbl_805DF3A4;
        cbg = lbl_805DFBA4;
        ystr2 = ypw * 8;
        pu0 = u;
        pv0 = v;
        /* Contrived spelling of v + cpw and u + cpw (the same addresses): GC/2.7 keeps the
         * written operand order of an integer add when one operand is a shift, which gives
         * retail's add rD, step, v. */
        pv1 = (Uint16 *)((cpw << 1) + (Uint32)v);
        pu1 = (Uint16 *)((cpw << 1) + (Uint32)u);
        for (x = 0; x < bw; x++) {
            /* Contrived, not the original's code: kk is read only by the dead kd = kk * 3 after
             * the row loop, which the allocator deletes after round 0's liveness, so neither
             * multiply is emitted; in round 0 kk holds one more register over both loops, which
             * makes the allocator spill retail's six values (stmw r15). */
            kk = (Uint32)ys * 3;
            asm {
                lwz t25, 0x0(ys)
                lhz t24, 0x0(pu0)
                lhz t23, 0x0(pv0)
                dcbz out0, zero
                dcbz out1, zero
                rlwinm t12, t25, 10, 22, 29
                rlwinm t10, t23, 26, 22, 29
                rlwinm t8, t24, 26, 22, 29
                clrlslwi t23, t23, 24, 2
                clrlslwi t17, t24, 24, 2
                rlwinm t15, t25, 18, 22, 29
                rlwinm t16, t25, 26, 22, 29
                clrlslwi t25, t25, 24, 2
                lfsx f0, ytab, t12
                lfsx f3, ytab, t15
                lfsx f8, crr, t10
                ps_merge11 f1, f0, f3
                lfsx f6, cbb, t8
                lfsx f10, crg, t10
                lfsx f11, cbg, t8
                ps_add f31, f1, f8
                lfsx f4, ytab, t16
                lfsx f5, ytab, t25
                ps_add f10, f10, f11
                lfsx f12, crg, t23
                ps_add f27, f1, f6
                lfsx f13, cbg, t17
                ps_add f29, f1, f10
                ps_merge10 f25, alpha, f31
                lfsx f9, crr, t23
                ps_merge11 f2, f4, f5
                lfsx f7, cbb, t17
                ps_add f12, f12, f13
                ps_merge00 f23, f29, f27
                ps_add f30, f2, f9
                ps_add f28, f2, f12
                ps_add f26, f2, f7
                ps_merge10 f24, alpha, f30
                ps_merge11 f31, alpha, f31
                ps_merge00 f22, f28, f26
                ps_merge11 f30, alpha, f30
                ps_merge11 f27, f29, f27
                ps_merge11 f26, f28, f26
                psq_st f25, 0x0(out0), 0, 4
                psq_st f31, 0x2(out0), 0, 4
                psq_st f24, 0x4(out0), 0, 4
                psq_st f30, 0x6(out0), 0, 4
                psq_st f23, 0x0(out1), 0, 4
                psq_st f27, 0x2(out1), 0, 4
                psq_st f22, 0x4(out1), 0, 4
                psq_st f26, 0x6(out1), 0, 4
                clrlwi t16, t24, 24
                lwzx t25, ys, ystr
                lfsx f8, crr, t10
                rlwinm t15, t25, 10, 22, 29
                rlwinm t12, t25, 18, 22, 29
                lfsx f10, crg, t10
                extrwi t10, t25, 8, 16
                lfsx f0, ytab, t15
                lfsx f6, cbb, t8
                lfsx f11, cbg, t8
                lfsx f3, ytab, t12
                ps_merge11 f1, f0, f3
            }
            /* Contrived, not the original's code: compiles to nothing, but splits the pcode
             * block, and the forward peephole merges shift pairs only inside one block, so
             * retail's extrwi/clrlwi + slwi pairs on either side stay unmerged. */
            for (k = 0; k < 1; k++) {}
            asm {
                slwi t12, t10, 2
                slwi t10, t16, 2
                clrlslwi t8, t25, 24, 2
                lfsx f4, ytab, t12
                ps_add f10, f10, f11
                lfsx f5, ytab, t8
                ps_add f31, f1, f8
                lfsx f12, crg, t23
                ps_add f29, f1, f10
                lfsx f13, cbg, t10
                ps_add f27, f1, f6
                ps_merge10 f25, alpha, f31
                ps_merge11 f2, f4, f5
                lfsx f9, crr, t23
                ps_add f12, f12, f13
                lfsx f7, cbb, t10
                ps_merge00 f23, f29, f27
                ps_add f30, f2, f9
                ps_add f28, f2, f12
                ps_add f26, f2, f7
                ps_merge10 f24, alpha, f30
                ps_merge11 f31, alpha, f31
                ps_merge00 f22, f28, f26
                ps_merge11 f30, alpha, f30
                ps_merge11 f27, f29, f27
                ps_merge11 f26, f28, f26
                psq_st f25, 0x8(out0), 0, 4
                psq_st f31, 0xa(out0), 0, 4
                psq_st f24, 0xc(out0), 0, 4
                psq_st f30, 0xe(out0), 0, 4
                psq_st f23, 0x8(out1), 0, 4
                psq_st f27, 0xa(out1), 0, 4
                psq_st f22, 0xc(out1), 0, 4
                psq_st f26, 0xe(out1), 0, 4
                add ys, ys, ystr2
                lwz t25, 0x0(ys)
                lhz t24, 0x0(pu1)
                lhz t23, 0x0(pv1)
                rlwinm t17, t25, 10, 22, 29
                rlwinm t12, t24, 26, 22, 29
                clrlslwi t8, t24, 24, 2
                rlwinm t24, t23, 26, 22, 29
                clrlslwi t10, t23, 24, 2
                rlwinm t23, t25, 18, 22, 29
                rlwinm t16, t25, 26, 22, 29
                clrlslwi t15, t25, 24, 2
                lfsx f0, ytab, t17
                lfsx f3, ytab, t23
                lfsx f8, crr, t24
                ps_merge11 f1, f0, f3
                lfsx f6, cbb, t12
                lfsx f10, crg, t24
                lfsx f11, cbg, t12
                ps_add f31, f1, f8
                lfsx f4, ytab, t16
                lfsx f5, ytab, t15
                ps_add f10, f10, f11
                lfsx f12, crg, t10
                ps_add f27, f1, f6
                lfsx f13, cbg, t8
                ps_add f29, f1, f10
                ps_merge10 f25, alpha, f31
                lfsx f9, crr, t10
                ps_merge11 f2, f4, f5
                lfsx f7, cbb, t8
                ps_add f12, f12, f13
                ps_merge00 f23, f29, f27
                ps_add f30, f2, f9
                ps_add f28, f2, f12
                ps_add f26, f2, f7
                ps_merge10 f24, alpha, f30
                ps_merge11 f31, alpha, f31
                ps_merge00 f22, f28, f26
                ps_merge11 f30, alpha, f30
                ps_merge11 f27, f29, f27
                ps_merge11 f26, f28, f26
                psq_st f25, 0x10(out0), 0, 4
                psq_st f31, 0x12(out0), 0, 4
                psq_st f24, 0x14(out0), 0, 4
                psq_st f30, 0x16(out0), 0, 4
                psq_st f23, 0x10(out1), 0, 4
                psq_st f27, 0x12(out1), 0, 4
                psq_st f22, 0x14(out1), 0, 4
                psq_st f26, 0x16(out1), 0, 4
                lwzx t25, ys, ystr
                lfsx f8, crr, t24
                rlwinm t16, t25, 10, 22, 29
                rlwinm t15, t25, 18, 22, 29
                lfsx f0, ytab, t16
                rlwinm t16, t25, 26, 22, 29
                lfsx f3, ytab, t15
                clrlslwi t15, t25, 24, 2
                lfsx f10, crg, t24
                ps_merge11 f1, f0, f3
                lfsx f11, cbg, t12
                lfsx f4, ytab, t16
                lfsx f5, ytab, t15
                ps_add f10, f10, f11
                ps_add f31, f1, f8
                lfsx f6, cbb, t12
                ps_merge11 f2, f4, f5
                lfsx f9, crr, t10
                ps_add f29, f1, f10
                lfsx f7, cbb, t8
                ps_add f27, f1, f6
                lfsx f12, crg, t10
                lfsx f13, cbg, t8
                ps_add f30, f2, f9
                ps_merge10 f25, alpha, f31
                ps_add f12, f12, f13
                ps_merge10 f24, alpha, f30
                ps_merge00 f23, f29, f27
                ps_add f28, f2, f12
                ps_add f26, f2, f7
                ps_merge11 f31, alpha, f31
                ps_merge11 f30, alpha, f30
                ps_merge00 f22, f28, f26
                ps_merge11 f27, f29, f27
                ps_merge11 f26, f28, f26
                psq_st f25, 0x18(out0), 0, 4
                psq_st f31, 0x1a(out0), 0, 4
                psq_st f24, 0x1c(out0), 0, 4
                psq_st f30, 0x1e(out0), 0, 4
                psq_st f23, 0x18(out1), 0, 4
                psq_st f27, 0x1a(out1), 0, 4
                psq_st f22, 0x1c(out1), 0, 4
                psq_st f26, 0x1e(out1), 0, 4
                addi ys, ys, 0x4
                subf ys, ystr2, ys
                addi out0, out0, 0x40
                addi out1, out1, 0x40
                addi pu0, pu0, 0x2
                addi pu1, pu1, 0x2
                addi pv0, pv0, 0x2
                addi pv1, pv1, 0x2
            }
            /* Contrived, not the original's code: crr gets crr0's value again, so it is the same
             * pointer; the second definition keeps the copy from being propagated or hoisted and
             * gives the final round the extra node retail's colours need. */
            crr = crr0;
        }
        ys += ypw * 3;
        u += cpw * 2;
        v += cpw * 2;
        out0 += skip;
        out1 += skip;
    }
    g2 = lbl_805DEFA0;
    kd = kk * 3; /* dead: see kk */
    asm {
        mtspr GQR4, g2
    }
}

#pragma optimizewithasm reset
/* SFX's conversion callback: picks the converter for the frame's mode. */
#pragma opt_propagation off
void fn_80409C84(const CftFrm *frm, const CftSrc *src, const Uint32 *mode) {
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
        fn_804091B4(&dst, &arg, (CftEnt *)m);
    }
}
#pragma opt_propagation reset

/* Builds the YCbCr coefficient tables (not unrolled in retail).  The y product is a named local
 * and opt_propagation is off (as for fn_80409C84): that gives retail's float registers (18 rows to
 * 11, see the header). */
#pragma opt_unroll_loops off
#pragma opt_propagation off
void fn_80409D20(void) {
    Sint32 i;
    Float32 yv;
    Float32 *y = lbl_805DFFC0;
    Float32 *cbg = lbl_805DFBA4;
    Float32 *cbb = lbl_805DF7A4;
    Float32 *crr = lbl_805DEFA4;
    Float32 *crg = lbl_805DF3A4;
    for (i = 0; i < 256; i++) {
        yv = 1.164f * (Float32)(i - 16);
        *y++ = yv;
        *cbg++ = -0.392f * (Float32)(i - 128);
        *cbb++ = 2.017f * (Float32)(i - 128);
        *crr++ = 1.596f * (Float32)(i - 128);
        *crg++ = -0.813f * (Float32)(i - 128);
    }
}
#pragma opt_propagation reset
#pragma opt_unroll_loops reset
