/* CRI ADX: the encrypted ADPCM block decoders (0x803C4A78..0x803C5180, wave 45, share c2).
 * An ADX block is a 16-bit scale and 16 bytes of 4-bit samples (32 samples); the scale is masked
 * with a key that steps a linear congruential generator after every block, and a scale with the
 * top bit set (the end block) stops the decode. Each sample is the nibble times the scale plus
 * the prediction from the two previous samples ((k0 * s1 + k1 * s2) >> 12), clipped to 16 bits.
 * The mono decoder, the stereo one (two interleaved channels) and the stereo one that mixes both
 * channels down ((l + r) * 7 / 10 into both outputs); the dispatcher picks between the last two
 * by ADX's mono-output switch (0x805A7EF8, an earlier file's).
 *
 * Its .rodata is the low-nibble table (0x80515A00, after ADXGCSDK's strings; whether the table
 * opens a file of its own or ends ADXGCSDK's cannot be told from the layout). ADXF's banner
 * (0x80515A40) starts the next file.
 * C, built with cflags_cri_adx.
 * Matching since wave 64 (4/4): fn_803C502C (mono) matches with the scale an s16, the sample byte read before
 * the pointer steps, the low nibble's table value written back into the sample variable, and s2
 * declared before s1 (the trace showed s1 coloured first and taking r11). fn_803C4ADC (stereo)
 * MATCHES since wave 63 (C3; contrived forms, see the comment above it): it has the same table
 * write-back, and before wave 63 what was left was the table's address coloured first (r31; retail
 * r22, after scaleR) and two products of the fourth prediction in the other order. fn_803C4D3C (the mixing stereo decoder) clips each mixed sample to
 * 16 bits as well (wave 51: that was the 20 instructions it lacked); it MATCHES since wave 64
 * (C3; fn_803C4ADC's form plus contrived forms, see the comment above it). Before wave 64 it had
 * retail's 188 instructions (39 rows since wave 60) and the same question: the table's address
 * coloured first and taking r12 where retail has s2L, which moved s2L, scaleL and the table one
 * register each, plus two temporaries of the third prediction. The notes below are history.
 * Wave 56 (C3): alloctrace of fn_803C4ADC shows retail's r9/r10 parameters (k0, k1, key, mul,
 * add) need to be coloured in the third simplify pass; here s1R reaches degree 29 and is deferred
 * with them, and with s32 c0/c1 locals declared last k0/k1 move to pass 3 but v1L and dL follow.
 * A free renumbering hill climb (build/t, colsim) still leaves 27+ wrong registers, so the
 * interference graph itself differs from retail's (best 112 rows, not kept). Probe tables:
 * probes/CRI_adx_adpcm_w56C3*.py (history and v orders, c0/c1 locals).
 * Wave 57 (C3): both stereo decoders now write the new samples into the histories in place (v1L
 * into s2L, v2L into s1L, v2R into s1R) and copy v1R into s2R at the end of the loop:
 * fn_803C4ADC 116 rows to 113 with retail's 152 instructions, fn_803C4D3C 200 to 139 (187 of
 * 188). Retail's fn_803C4D3C copies v1R into s2R in the block after v1R's clamp (mr r31,r21) and
 * reads s2R for s1R; written that way here v1R and s2R take one register and the copy goes
 * (218 rows). The register question is unchanged: fn_803C4ADC needs key/mul/add alone in the
 * third simplify pass, every local in the second (nblk first) and the per-sample temps in the
 * first, but add and nblk have the same neighbours (degree 32 in the second pass), so no
 * declaration order parts them. Statement order at the entry changes nothing, k0/k1 copied into
 * locals first drop r9/r10 from nblk's neighbours only (30, still too many), and a local that
 * lives inside one block (hL = dL >> 4) becomes a back-end temp; a block-crossing one (the right
 * table value) keeps its index but costs an instruction. Probe tables:
 * probes/CRI_adx_adpcm_w57C3*.py.
 * Wave 58 (C3): the scales are s16 in both stereo decoders, as in the mono one (113 -> 109 and
 * 139 -> 136 rows), and each decoder's local declaration order comes from a hill climb over real
 * compiles (all swaps and single moves): fn_803C4ADC 94 rows, fn_803C4D3C 106 (still 187
 * of 188 instructions); shapesearch --depth 2 finds nothing better from there. What the trace says
 * is missing: retail's graph behaves as if two more coalesced nodes with nsmpl's neighbours were
 * live through the whole function, as if histL and histR had variables of their own coalesced into
 * r6/r8 the way src, nsmpl, dstL and dstR have here (a coalesced node still counts as a neighbour).
 * Adding two such nodes to fn_803C4ADC's graph in colsim takes the wrong registers from 52 to 24,
 * and to 7 with the locals renumbered; three live everywhere plus a free renumbering leave only
 * add (r0) and one r0 temp, and the higher degrees would also keep fn_803C4D3C's v1R from being
 * coalesced with s2R. Here histL/histR (and k0/k1) are read straight from their argument
 * registers, and no form tried gives them variables: local copies or walking pointers (folded
 * away), register/const/array parameter declarations, old-style definitions, optimizer pragmas
 * alone and in pairs, optimization_level 1-3. nsmpl keeps its variable only because it is returned
 * (returning nblk * 2 drops it). GC/1.3.2 to 2.7 build this unit identically. Probe tables:
 * probes/CRI_adx_adpcm_w58C3*.py.
 * Wave 59 (C3): the two nodes are histL and histR. A parameter gets a variable of its own when a
 * use is reached by two definitions, so both stereo decoders copy the pointers (hL/hR) and store
 * them back at the end of each block (marked below as not the original's code); GC/2.7 coalesces
 * the copies into r6/r8, live through the function like src, nsmpl, dstL and dstR, and k0/k1 then
 * keep r9/r10. With the table read through a declared pointer (its address no longer takes k0's
 * r9), the restore before the source step and the declarations climbed again over real compiles:
 * fn_803C4ADC 94 -> 28 rows (152 instructions), fn_803C4D3C 106 -> 60 with all 188 instructions
 * (an order climbed without that condition reaches 47 rows, but there v1R gets s2R's register and
 * the copy goes as a move to itself; this one keeps it, and autowant can align it). The table's
 * address is a back-end temporary, numbered above every local, so it is pushed after the
 * block-loop locals and coloured before them; retail colours it right after scaleR in both
 * decoders. A second definition of the pointer is folded into the same address, a third
 * live-everywhere phantom makes colsim worse, and dead assignments to histL/histR leave 107+
 * rows. In fn_803C4D3C the copy of v1R into s2R written where retail has it (after the first
 * mix, s1R's prediction reading s2R) gives both one register for every declaration order (187).
 * Probe tables: probes/CRI_adx_adpcm_w59C3*.py.
 * Wave 60 (C3): fn_803C4D3C copies v1R into s2R before the first mix and writes the mixed sample
 * back into v1R (s1R's prediction reads s2R, as retail's mr r31,r21 after the mix's add shows):
 * the mix's lifetime starts while s2R is live, so the copy stays, and with s2L and s2R's
 * declarations swapped (real-compile climb) 60 -> 39 rows, all 188 instructions; the second mix
 * in v1R or in a variable of its own builds the same. The table read straight from lbl_80515A00
 * (as in the mono decoder) gives fn_803C4D3C's table and /10 constant retail's r23/r22 but
 * costs elsewhere (85+ rows; fn_803C4ADC 31). colsim over every order of the declared locals and
 * of the reused variables' later lifetimes (wave 60 X2's numbering lever, dead initialisers)
 * leaves 7 wrong registers in fn_803C4ADC and 9 in fn_803C4D3C, no better than declaration order
 * alone, and real compiles agree (a dead initialiser on each local: same rows or worse). So the
 * rest is not numbering: the table's address, a back-end temporary, is still coloured before s2L
 * (even numbered as a declared local colsim leaves 5 wrong in fn_803C4D3C), fn_803C4ADC's fourth
 * prediction creates its two products in the other order, and fn_803C4D3C's third has a
 * product with one neighbour more than retail's. The restore of the history pointers placed at
 * the top of the block, inside the inner loop, before the loop or for one pointer only, costs
 * rows. Probe tables: probes/CRI_adx_adpcm_W60C3*.py.
 * Wave 61 (C3): fn_803C4ADC assigns the table pointer after nblk (28 -> 25 rows). schedsim: retail's
 * entry rows (srawi, lha add, addi of the table, li) come out of pass 1 only when pass 0 already
 * has nblk's srawi before the table's addi, i.e. when the address is generated after
 * `nblk = nsmpl / 2`; generated at the declaration it was live across the srawi (one neighbour
 * more, nsmpl's sign sum). Every block now schedules in retail's order; only registers differ.
 * colsim on that graph and on the direct-index form: the address is a back-end temporary, numbered
 * above every local and pushed last in their pass, so it is coloured first unless it is pushed one
 * pass earlier. In the direct-index form (address hoisted after k0/k1's extsh, no r9/r10 edge) it
 * misses that earlier pass by one neighbour; with one neighbour fewer (any of r0, r3-r8, the
 * coalesced parameters, add, hL/hR), s2L declared first, scaleL declared before scaleR and the
 * fourth prediction's products the other way round, colsim gives all of retail's registers. No form
 * tried takes one neighbour from the address alone: restoring the history pointers the other way
 * builds the same graph, and the final stores through hL with the restore left dead (also under
 * opt_dead_assignments off) lose both history nodes (113+ rows). In the declared form a free
 * renumbering needs three of the address's neighbours gone. fn_803C4D3C's entry rows (the /10
 * constant's lis and addi before the table's) imply the direct-index form there too. Probe tables:
 * probes/CRI_adx_adpcm_W61C3*.py.
 * Wave 62 (C3): colsim on fn_803C4ADC's direct-index graph (with s2L first, scaleL before scaleR and
 * the products swapped) also gives every register when histL/histR's own nodes end in the entry
 * (adjacent to the entry's nodes only, not the address) while hL/hR stay live everywhere, or with
 * one node per pointer live everywhere plus nodes of k0's and k1's own coalesced into r9/r10 and
 * ending at their extsh. No form builds these: s32 k0/k1 (the dispatcher's too, which keeps it
 * unchanged) narrowed in place or at each use extend straight from r9/r10; `hL = hL` in the loop is
 * removed before the allocator; the history pointers stepped by integer arithmetic at the entry or
 * at the end are folded (also under opt_propagation off). fn_803C4D3C in the direct-index form,
 * which its entry's order needs, with s2L declared first and scaleL right after dR: 45 rows with
 * all 188 instructions (colsim's 17 wrong registers exactly; src keeps the 39-row declared form).
 * There add (r0) must be pushed after k0/k1's extsh (one neighbour more: such an r9/r10 node again)
 * and the third prediction's dL * scaleL needs one neighbour fewer (any of r3-r8, the coalesced
 * parameters, hL/hR, i, s1R, s2R); both stereo decoders then come out of colsim whole. Probe
 * tables: probes/CRI_adx_adpcm_W62C3*.py.
 * Wave 64 (C9, spillsim on the direct-index form with block 1 rescheduled by schedsim's model,
 * build/t/pipe.py): the r9/r10 node works as a permanent extra neighbour of add only (a degree-only
 * phantom on add alone does the same; dir_ord 16 wrong -> 1); nblk's sum then still needs the history
 * loads read through the copies (hL/hR, so their mr's issue first and nblk's srawi comes before s2L's
 * load); and the third prediction's pair is fixed with no other change when the shift or the sum is
 * read by a dead instruction in a later block (B26..B28): the allocator's dead-code pass keeps the
 * liveness computed before it, so the shift gets s1L as one more neighbour. All three together: 0
 * wrong. No pragma-free form: s32 k0 read through (s16) extends straight from r9 (45 rows), and the
 * hL/hR loads are propagated back to histL. Probe table: probes/CRI_adx_adpcm_W64C9.py. */
#include "CRI/c2.h"

static const s32 lbl_80515A00[16] = {0, 1, 2, 3, 4, 5, 6, 7, -8, -7, -6, -5, -4, -3, -2, -1};

extern s32 lbl_805A7EF8; /* ADX: mix stereo down to mono */

#define CLIP16(v)                     \
    if ((v) > 0x7FFF || (v) < -0x8000) { \
        if ((v) < -0x8000) {          \
            (v) = -0x8000;            \
        } else if ((v) > 0x7FFF) {    \
            (v) = 0x7FFF;             \
        }                             \
    }

s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,
                s16 *key, s16 mul, s16 add);
s32 fn_803C4D3C(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,
                s16 *key, s16 mul, s16 add);

s32 fn_803C4A78(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,
                s16 *key, s16 mul, s16 add) {
    if (lbl_805A7EF8 == 0) {
        return fn_803C4ADC(src, nsmpl, dstL, histL, dstR, histR, k0, k1, key, mul, add);
    } else {
        return fn_803C4D3C(src, nsmpl, dstL, histL, dstR, histR, k0, k1, key, mul, add);
    }
}

/* fn_803C4ADC (wave 63, C3): matches. Not the original's code, all of it steering GC/2.7's
 * register allocator (traced with build/t/ptrace.py, colsim and autowant; probe tables
 * probes/CRI_adx_adpcm_W63C3*.py): the zero adds and the copies inL/keepL, inR/keepR give each
 * history pointer a value of its own that ends in the entry block (coalesced into r6/r8, a
 * neighbour of add and the entry's values but not of the table's address), hL/hR give each one
 * a value live through the function, and the k1 product written into dL numbers it below the k0
 * product; with s2L declared first and scaleL before scaleR every value gets retail's register.
 * opt_propagation off keeps `p + zero` and `p - zero` (and the copies) until the back end's
 * constant propagation folds them into moves (no instruction); opt_dead_assignments off keeps the
 * dead keepL/keepR updates, which keep inL/inR's copies moves up to the last copy propagation so
 * they are not replaced by r6/r8. Each contrived line is marked below. */
#pragma opt_propagation off
#pragma opt_dead_assignments off
s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,
                s16 *key, s16 mul, s16 add) {
    int zero = 0; /* not the original's: added to pointers below, folded into moves */
    s32 s2L; /* declared first, and scaleL before scaleR: the numbering retail's registers need */
    s32 s2R;
    s32 s1R;
    s32 j;
    s32 nblk;
    s32 s1L;
    s32 i;
    s32 dL;
    s32 dR;
    s16 scaleL;
    s16 scaleR;
    s32 v1R;
    s16 *hL;
    s16 *inR;   /* not the original's (inR..keepL): see the entry and the end of the block */
    s16 *keepR;
    s16 *inL;
    s16 *keepL;
    s16 *hR;

    nblk = nsmpl / 2;
    /* Not the original's code: inL/inR equal histL/histR (zero is 0, folded into a move); the
     * histories are read through them, so each pointer has a value of its own that ends in the
     * entry block. keepL/keepR are never read (kept by opt_dead_assignments off): they keep
     * the copies moves until the last copy propagation. */
    inL = (s16 *)((u8 *)histL - zero);
    keepL = inL;
    inR = (s16 *)((u8 *)histR - zero);
    keepR = inR;
    /* Not the original's code: hL/hR equal histL/histR throughout (see the end of the block). */
    hL = histL;
    hR = histR;
    s1L = inL[0];
    s2L = inL[1];
    s1R = inR[0];
    s2R = inR[1];
    for (i = 0; i < nblk; i++) {
        /* The scale halfword is read twice (one load, a common subexpression, as retail's single
         * lha); read into scaleL first, opt_propagation off swaps the two scales' numbering. */
        if (*(s16 *)src & 0x8000) {
            return i * 2;
        }
        scaleL = (s16)(((*(s16 *)src ^ *key) & 0x1FFF) + 1);
        *key = *key * mul + add;
        *key &= 0x7FFF;
        if (*(s16 *)(src + 0x12) & 0x8000) {
            return i * 2;
        }
        scaleR = (s16)(((*(s16 *)(src + 0x12) ^ *key) & 0x1FFF) + 1);
        *key = *key * mul + add;
        *key &= 0x7FFF;
        src += 2;
        for (j = 0; j < 16; j++) {
            dL = src[0];
            dR = src[0x12];
            src++;
            s2L = (dL >> 4) * scaleL + ((k0 * s1L + k1 * s2L) >> 12);
            CLIP16(s2L);
            v1R = (dR >> 4) * scaleR + ((k0 * s1R + k1 * s2R) >> 12);
            CLIP16(v1R);
            dstL[0] = s2L;
            dstR[0] = v1R;
            dL = lbl_80515A00[dL & 0xF];
            dR = lbl_80515A00[dR & 0xF];
            s1L = dL * scaleL + ((k0 * s2L + k1 * s1L) >> 12);
            CLIP16(s1L);
            /* Not the original's code: dL is dead here, so writing the k1 product into it
             * changes no value; as a later lifetime of dL the product is numbered below the k0
             * product (retail's r26 and r21) while the multiplies keep retail's order. */
            s1R = dR * scaleR + ((k0 * v1R + (dL = k1 * s1R)) >> 12);
            CLIP16(s1R);
            dstL[1] = s1L;
            dstR[1] = s1R;
            s2R = v1R;
            dstL += 2;
            dstR += 2;
        }
        /* Not the original's code: zero is 0, so the pointers keep their values. hL/hR's
         * second definition gives each history pointer a value of its own coalesced into r6/r8
         * and live through the function (the final stores go through it), as src, nsmpl, dstL
         * and dstR have; keepL/keepR's updates are dead (see the entry). */
        keepL = (s16 *)((u8 *)keepL + zero);
        hL = (s16 *)((u8 *)hL + zero);
        keepR = (s16 *)((u8 *)keepR + zero);
        hR = (s16 *)((u8 *)hR + zero);
        src += 0x12;
    }
    hL[0] = s1L;
    hL[1] = s2L;
    hR[0] = s1R;
    hR[1] = s2R;
    return nsmpl;
}
#pragma opt_dead_assignments reset
#pragma opt_propagation reset

/* fn_803C4D3C (wave 64, C3): matches. Not the original's code, all of it steering GC/2.7's
 * register allocator (spillsim and schedsim on the traced IR; probe table
 * probes/CRI_adx_adpcm_W64C3.py). The base is fn_803C4ADC's form as C9 ported it in wave 63 (zero,
 * inL/keepL, inR/keepR, hL/hR, s2L declared first, scaleL before scaleR; see the comment above
 * fn_803C4ADC). Three pieces more, each marked below:
 * - add is read once through pa into the field ad.v. A struct field kept in a register is numbered
 *   above the optimizer's common subexpressions (k0's and k1's extsh), so add is coloured after
 *   them and takes retail's r0; as the parameter's own node (numbered below them) it takes r24 and
 *   every loop value one register off. The load is the same lha from the caller's frame.
 * - Two dead loads into dd (kept by opt_dead_assignments off up to the allocator, which deletes
 *   them: no instruction). `dd = *dstL;` after the history loads is seen by the first scheduling
 *   pass only: it puts nblk's srawi between add's load and s2L's (nblk's sum then takes r12) and the
 *   /10 constant's addi after s1R's load (the constant's lis then takes r20, the table's r21).
 * - `dd = *(s16 *)v1R;` reads the third prediction's sum, written into v1R where v1R is dead.
 *   Liveness is computed before the allocator deletes that load, so the sum stays live to the end
 *   of its block and meets the shift: the shift is coloured before the dL * scaleL product
 *   (retail's r20 and r27). */
#pragma opt_propagation off
#pragma opt_dead_assignments off
s32 fn_803C4D3C(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,
                s16 *key, s16 mul, s16 add) {
    const s16 *pa = &add; /* not the original's: add is read once through it (see above) */
    struct {
        s32 v;
    } ad;         /* not the original's: holds add (see above) */
    s32 dd;       /* not the original's: the two dead loads' target (see above) */
    int zero = 0; /* not the original's: added to pointers below, folded into moves */
    s32 s2L; /* declared first, and scaleL before scaleR: the numbering retail's registers need */
    s32 s2R;
    s32 s1R;
    s32 j;
    s32 nblk;
    s32 s1L;
    s32 i;
    s32 dL;
    s32 dR;
    s16 scaleL;
    s16 scaleR;
    s32 v1R;
    s16 *hL;
    s16 *inR;   /* not the original's (inR..keepL): see the entry and the end of the block */
    s16 *keepR;
    s16 *inL;
    s16 *keepL;
    s16 *hR;

    /* Not the original's code: ad.v is add (one lha from the caller's frame, as retail's). */
    ad.v = *pa;
    nblk = nsmpl / 2;
    /* Not the original's code: inL/inR equal histL/histR (zero is 0, folded into a move); the
     * histories are read through them, so each pointer has a value of its own that ends in the
     * entry block. keepL/keepR are never read (kept by opt_dead_assignments off): they keep
     * the copies moves until the last copy propagation. */
    inL = (s16 *)((u8 *)histL - zero);
    keepL = inL;
    inR = (s16 *)((u8 *)histR - zero);
    keepR = inR;
    /* Not the original's code: hL/hR equal histL/histR throughout (see the end of the block). */
    hL = histL;
    hR = histR;
    s1L = inL[0];
    s2L = inL[1];
    s1R = inR[0];
    s2R = inR[1];
    /* Not the original's code: a dead load (deleted by the allocator) that orders the entry
     * block's first scheduling pass (see above). */
    dd = *dstL;
    for (i = 0; i < nblk; i++) {
        /* The scale halfword is read twice (one load, a common subexpression, as retail's single
         * lha); read into scaleL first, opt_propagation off swaps the two scales' numbering. */
        if (*(s16 *)src & 0x8000) {
            return i * 2;
        }
        scaleL = (s16)(((*(s16 *)src ^ *key) & 0x1FFF) + 1);
        *key = *key * mul + ad.v; /* ad.v is add (see the entry) */
        *key &= 0x7FFF;
        if (*(s16 *)(src + 0x12) & 0x8000) {
            return i * 2;
        }
        scaleR = (s16)(((*(s16 *)(src + 0x12) ^ *key) & 0x1FFF) + 1);
        *key = *key * mul + ad.v;
        *key &= 0x7FFF;
        src += 2;
        for (j = 0; j < 16; j++) {
            dL = src[0];
            dR = src[0x12];
            src++;
            s2L = (dL >> 4) * scaleL + ((k0 * s1L + k1 * s2L) >> 12);
            CLIP16(s2L);
            v1R = (dR >> 4) * scaleR + ((k0 * s1R + k1 * s2R) >> 12);
            CLIP16(v1R);
            s2R = v1R;
            v1R = (s2L + v1R) * 7 / 10;
            CLIP16(v1R);
            dstR[0] = v1R;
            dstL[0] = v1R;
            dL = lbl_80515A00[dL & 0xF];
            dR = lbl_80515A00[dR & 0xF];
            /* Not the original's code: v1R is dead from the stores above to the second mix, so
             * writing the prediction's sum into it changes no value, and the load through it is
             * dead (deleted by the allocator; no instruction). It keeps the sum live to the end
             * of this block (see above). */
            s1L = dL * scaleL + ((v1R = k0 * s2L + k1 * s1L) >> 12);
            CLIP16(s1L);
            dd = *(s16 *)v1R;
            s1R = dR * scaleR + ((k0 * s2R + k1 * s1R) >> 12);
            CLIP16(s1R);
            v1R = (s1L + s1R) * 7 / 10;
            CLIP16(v1R);
            dstR[1] = v1R;
            dstL[1] = v1R;
            dstL += 2;
            dstR += 2;
        }
        /* Not the original's code: zero is 0, so the pointers keep their values. hL/hR's
         * second definition gives each history pointer a value of its own coalesced into r6/r8
         * and live through the function (the final stores go through it), as src, nsmpl, dstL
         * and dstR have; keepL/keepR's updates are dead (see the entry). */
        keepL = (s16 *)((u8 *)keepL + zero);
        hL = (s16 *)((u8 *)hL + zero);
        keepR = (s16 *)((u8 *)keepR + zero);
        hR = (s16 *)((u8 *)hR + zero);
        src += 0x12;
    }
    hL[0] = s1L;
    hL[1] = s2L;
    hR[0] = s1R;
    hR[1] = s2R;
    return nsmpl;
}
#pragma opt_dead_assignments reset
#pragma opt_propagation reset

s32 fn_803C502C(s8 *src, s32 nblk, s16 *dst, s16 *hist, s16 k0, s16 k1, s16 *key, s16 mul, s16 add) {
    s32 j;
    s32 s2;
    s32 s1;
    s32 i;
    s16 scale;
    s32 d;
    s32 v1;
    s32 v2;

    s1 = hist[0];
    s2 = hist[1];
    for (i = 0; i < nblk; i++) {
        scale = *(s16 *)src;
        if (scale & 0x8000) {
            return i;
        }
        scale = (s16)(((scale ^ *key) & 0x1FFF) + 1);
        *key = *key * mul + add;
        *key &= 0x7FFF;
        src += 2;
        for (j = 0; j < 16; j++) {
            d = *src;
            src++;
            v1 = (d >> 4) * scale + ((k0 * s1 + k1 * s2) >> 12);
            CLIP16(v1);
            dst[0] = v1;
            d = lbl_80515A00[d & 0xF];
            v2 = d * scale + ((k0 * v1 + k1 * s1) >> 12);
            CLIP16(v2);
            dst[1] = v2;
            s2 = v1;
            s1 = v2;
            dst += 2;
        }
    }
    hist[0] = s1;
    hist[1] = s2;
    return nblk;
}
