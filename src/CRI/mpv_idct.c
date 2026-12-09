/* CRI MPV: macroblock reconstruction, 0x803DE58C..0x803DF9A8 (range c4, wave 45).
 * The macroblock decoders of the table in mpv_dec.c: skipped macroblocks (fn_803DE58C,
 * fn_803DEC08), intra (fn_803DF8FC), forward, backward and bidirectional prediction
 * (fn_803DF6CC, fn_803DF618, fn_803DF540), the motion-compensation dispatcher fn_803DF3A0, and
 * the routines they hand the blocks to.  .rodata: 1.0f for the paired-single routines.
 * fn_803DE67C, fn_803DED2C, fn_803DF124 and fn_803DF780 were hand-written assembly (paired
 * singles or dcbz copies, no compiler prologue) and are asm functions here (wave 46); all four
 * match.
 * .bss: the two tables of motion-compensation routines (filled by fn_803DFA6C, mpv_mc2.c).  They
 * belong here and not to mpv_mc2.c: GC/2.7 lays out a file's .bss in the order of first use, and
 * fn_803DF3A0 reads lbl_805CA920 first, where fn_803DFA6C writes lbl_805CA940 first.
 * Built with cflags_cri_mpv.  Status: Matching, 11/11 (wave 60; 10/11 from wave 47).  fn_803DF540,
 * fn_803DF618 and fn_803DF6CC match once MPV_SET_BLOCKS stores through a pointer to the block array
 * (b_); traced with tools/alloctrace.py, fn_803DF8FC and fn_803DEC08 match with the macroblock column, row and
 * column * 8 as named locals declared column first, kept as variables (opt_propagation and
 * opt_dead_assignments off for the function) so they are coloured in declaration order, the
 * offsets written as shifts ((row << 3) * stride gives retail's multiply operand order), and in
 * fn_803DEC08 the row * 8 a local too and the backward planes as dst + 1.  Then open: fn_803DF3A0,
 * about 90 rows off in its schedule and registers (retail saves 11 registers, GC/2.7 10: retail
 * keeps the chroma stride and the half-pel flag apart and adds them before each chroma call;
 * `hc + sC` in the second call gives the 11 registers and 82 rows, probes/CRI_mpv_idct_c5e.py).
 * Wave 52 (probes/CRI_mpv_idct_w52c1*.py): with `hc + sC`, the saved values declared in retail's
 * register order (sC, sY, offC, offY, mc, funcC, funcY, hy, hc, the scratch locals first or last)
 * give 75 rows, the first-pass schedule of the offset and motion-vector arithmetic still differing;
 * block-scope source pointers per call do not help.
 * Wave 53 (probes/CRI_mpv_idct_w53c1a.py): that 75-row shape is now the source.  Retail adds the
 * inner sums first ((cx >> 1) + (cy >> 1) * sC, then pos->offC + it); GC/2.7 reassociates the one
 * expression into (mul + pos->offC) + (cx >> 1), and only a separate statement for the inner sum
 * (offC = ...; offC = pos->offC + offC;) keeps retail's adds (register-blind rows 49 -> 36, but 86
 * rows until the registers follow).  schedtrace: retail's late `lis r6,lbl_805CA940@ha` is an
 * anti-dependence on the ref parameter's r6 in the post-allocation pass (the prologue block is
 * rescheduled there); GC/2.7 gives that lis r8 and places it at cycle 1.  Shapesearch climbs from
 * either shape stay at 74-76 rows.
 * Wave 54 (probes/CRI_mpv_idct_w54c1a..i.py): GC/2.7 reassociates `p + (a + b)` (pointer or
 * integer, at every optimization level, with every optimizer pragma) into `(p + b) + a`; retail
 * adds sC + hc first and then src in both chroma calls, and hy + src first, then sY, in the luma
 * call.  The sums kept as their own values under opt_dead_assignments off (a block-local
 * `d = sC + hc`, the second as `d = sC; d += hc` so the two are not merged into one saved value,
 * and the luma sum as an integer `t = hy + (s32)src`) give retail's adds and their place (66 rows),
 * and the macroblock offsets as `offC = inner; offC += pos->offC;` 65 (register-blind 31).  Still
 * open: retail computes x >> 1 and y >> 1 first after the motion-vector loads and has other
 * volatile registers throughout (autowant --greedy: ten nodes wrong after four renumberings).
 * Wave 55 (probes/CRI_mpv_idct_w55c1a..b.py): 56 rows.  The routine
 * tables are indexed in one expression, lbl_805CA920[set][y & 1][x & 1]: GC/2.7 then adds the
 * row ((base + set * 16) + (y & 1) * 8, then lwzx with (x & 1) * 4) as retail does, where a table
 * pointer local gives base + ((y & 1) * 8 + (x & 1) * 4); with it every instruction before the
 * motion-vector loads matches register-blind.  srawi writes XER, so the scheduler chains every
 * srawi in source order (a class-0 output edge with latency): retail's order x >> 1, y >> 1,
 * x / 2, cx >> 1, y / 2, cy >> 1 fixes the statement order (the luma offset first, then cx, its
 * shift, cy).  Still open: registers (x r25, y r11, cx r28 in retail), which also decide the
 * second scheduling pass (retail loads mv->x first because its successors are free of anti-
 * dependences); retail's cx >> 1 is its own value (r11) and pos->offC is added as the FIRST
 * operand into the same register (r29), which only `offC = pos->offC + offC` under
 * opt_lifetimes off gives, at the cost of one web for src across the three calls.
 * Wave 56 (probes/CRI_mpv_idct_w56c1a..d.py): 39 rows.  The chroma second source is written
 * `src + sC + hc`: GC/2.7 turns (p + a) + b into p + (a + b) and emits retail's `add r0,sC,hc;
 * add r0,src,r0`, recomputed after the first call, with no block-local sums and no
 * opt_dead_assignments (the luma `src + (sY + hy)` is reassociated into retail's order as before).
 * Every instruction now matches register-blind; opt_propagation and opt_lifetimes are off.  The
 * entry block is not scheduled before allocation (the first scheduling pass leaves it to the
 * second), so the interference graph follows the source order.  Still open: registers of the
 * offset and motion-vector part.  cx (30 neighbours) and cx >> 1 (32) are left for the stuck pass
 * and coloured first (r7, r6; retail r28, r11).  x / 2 and y / 2 written as repeated expressions
 * under opt_common_subs (no cx, cy, t) give cx retail's r28, but x & 1 becomes one value for hy
 * and the table index (56 rows); indexing the tables with hy and hc before `&= set` puts x & 1 in
 * hy's register (40 rows); separate variables for x >> 1, y >> 1, cy >> 1 are worse (87+).
 * optimization_level 1/2/3: 89/55/101 rows.  Statement/declaration/pragma searches from these
 * shapes stay at 39-45 rows (build-local tools, see the probe tables).
 * Wave 57 (probes/CRI_mpv_idct_w57c1a.py): traced, the 39 rows follow from the first scheduling
 * pass's interference graph and the node numbering together.  Retail's colours need cx and
 * cx >> 1 in the first simplify pass (30 and 32 neighbours now; cx declared before y is pushed
 * there and gets retail's r28, but eight other values move: 63 rows), an r6 value coloured
 * before set (r8: lis lbl_805CA940@ha or the pos->offY load left to the later pass), and
 * row << 4 and col << 4 live across col << 3 (r12), i.e. the pos->offC add scheduled after both
 * shifts.  Annealing the statement order, the declaration order and the cx/t/cy/x/y/mc/hy/hc
 * forms with the compiler in the loop (build-local, alloctrace colours as the score) gets to 15
 * of 58 values wrong, but the second scheduling pass follows the registers and those shapes
 * give 46-70 rows; the n1 shape (tables indexed by hy/hc before the & set, offY added after
 * offC) is 40.
 * Wave 58 (probes/CRI_mpv_idct_w58c1a.py): the entry block (up to the first call) is block 1 here
 * and IS scheduled before allocation (schedtrace: pass 0, flags 0x4), so the graph follows that
 * schedule.  Dead assignments `V = 0;` under opt_dead_assignments off (they reach the allocator,
 * which deletes them, and give V interference where they are scheduled): after V's last use or
 * before the first call y, cx, cy 39 rows (no change), col 40, row 43, x and t 45, set 51-56; at
 * the top hy, hc, offC, offY 39, cy 40, cx, t, x, y 53.
 * Wave 59 (probes/CRI_mpv_idct_w59c1a..b.py): each call set up by one static inline helper gives
 * 65-73 rows (one helper cannot give both retail's chroma src + (sC + hc) and luma sY + (hy + src)).
 * Matched by dataflow onto the allocator's IR, 21 of 68 values have other registers than retail.
 * The interference graph rebuilt from block 1's instruction order (exact for our order once the
 * call's r3/r12 uses, the r0 edge of every base register and the dropped dead clrlwi's are
 * modelled) and block 1 reordered freely within its dependences by annealing reaches 10 wrong at
 * best: the stuck group shrinks to y >> 1, x >> 1 and set as retail's colours imply, but src0,
 * the table temporaries and the pos->offY load stay off, so the first-pass order alone may not
 * explain retail's graph (an extra or missing temporary is the next thing to test).
 * Wave 60 (probes/CRI_mpv_idct_W60C1a..c.py): fn_803DF3A0 matches and the unit links.  The first
 * scheduling pass simulated exactly (its machine model is the one at 0x5D5B68 in GC/2.7's
 * mwcceppc.exe: two integer units, mullw on IU1 only, a six-entry completion ring, mtctr
 * serialising; not the 750 table tools/schedtrace.py names) showed the n1 shape of wave 59
 * (tables indexed by hy and hc before the & set) already schedules block 1 in retail's order, so
 * only the numbering of the values differed.  Searched with that model (statement order,
 * declaration order, values moved between the declared, common-subexpression and temporary
 * bands), five changes give retail's numbering: col << 3 and the pos->offY reload as declared
 * locals (c8, as in fn_803DF8FC, and pY), cx >> 1 inline in the chroma offset (a temporary
 * numbered after the luma table index), y / 2 written in both the chroma offset and the chroma
 * table row (a common subexpression, numbered right after set << 4), the luma table read before
 * x / 2, and the declarations in the order below.  Writing funcC's index as cx & 1 next to
 * hc = cx & 1 makes cx & 1 a common subexpression too (2 rows); indexing by hc does not.  An
 * inner-block local is numbered as the last declared local, not as a temporary. */
#include "CRI/c4.h"

const float lbl_80518530[2] = {1.0f, 0.0f};

void *lbl_805CA920[2][2][2];
void *lbl_805CA940[2][2][2];

typedef struct MpvMbPos {
    s32 offC;                   /* 0x00: offset of the macroblock in a chroma plane */
    s32 offY;                   /* 0x04: in the luma plane */
} MpvMbPos;

void fn_803DE67C(MpvMbPos *pos, MpvPlanes *dst, MpvPlanes *src);
void fn_803DED2C(MpvBlkInfo *blk, MpvBlockDst *blocks, s32 n);
void fn_803DF124(MpvBlkInfo *blk, MpvBlockDst *blocks, s32 n);
void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv);
void fn_803DF780(void *work, MpvBlockDst *blocks, u8 *clip);

/* Skipped macroblocks of an intra picture: each is decoded by the skip callback. */
void fn_803DE58C(MpvHandle *h, s32 n) {
    s32 end;
    void (*func)(MpvHandle *h);

    h->unk34C = 0;
    n--;
    end = h->mbNext;
    func = h->skipFunc;
    h->mbNext = end - n;
    h->mbCol -= n;
    while (h->mbCol < 0) {
        h->mbCol += h->picInfo.mbWidth;
        h->mbRow--;
    }
    while (h->mbNext < end) {
        func(h);
        h->mbCol++;
        if (h->mbCol >= h->picInfo.mbWidth) {
            h->mbCol = 0;
            h->mbRow++;
        }
        h->mbNext++;
    }
}

/* Copies a skipped macroblock from the reference picture to the frame.  Hand-written assembly (no prologue, dcbz on the destination lines, double-word FPR copies, registers used straight from the caller's arguments). */
asm void fn_803DE67C(MpvMbPos *pos, MpvPlanes *dst, MpvPlanes *src) {
    nofralloc
    lwz      r7, 0x0(r3)
    lha      r6, 0xc(r5)
    clrlwi.  r0, r7, 27
    srawi    r0, r6, 3
    addze    r9, r0
    bne      L_803DE7B4
    lwz      r0, 0x0(r5)
    lwz      r6, 0x0(r4)
    add      r10, r0, r7
    add      r6, r6, r7
    dcbz     r0, r10
    slwi     r7, r9, 3
    lfd      f0, 0x0(r6)
    dcbz     r10, r7
    slwi     r8, r9, 4
    lfdx     f1, r6, r7
    add      r6, r6, r8
    stfd     f0, 0x0(r10)
    stfdx    f1, r10, r7
    add      r10, r10, r8
    dcbz     r0, r10
    lfd      f0, 0x0(r6)
    dcbz     r10, r7
    lfdx     f1, r6, r7
    add      r6, r6, r8
    stfd     f0, 0x0(r10)
    stfdx    f1, r10, r7
    add      r10, r10, r8
    dcbz     r0, r10
    lfd      f0, 0x0(r6)
    dcbz     r10, r7
    lfdx     f1, r6, r7
    add      r6, r6, r8
    stfd     f0, 0x0(r10)
    stfdx    f1, r10, r7
    add      r10, r10, r8
    dcbz     r0, r10
    lfd      f0, 0x0(r6)
    dcbz     r10, r7
    lfdx     f1, r6, r7
    stfd     f0, 0x0(r10)
    stfdx    f1, r10, r7
    lwz      r6, 0x4(r4)
    lwz      r9, 0x0(r3)
    lwz      r0, 0x4(r5)
    add      r6, r6, r9
    add      r9, r0, r9
    dcbz     r0, r9
    lfd      f0, 0x0(r6)
    dcbz     r9, r7
    lfdx     f1, r6, r7
    add      r6, r6, r8
    stfd     f0, 0x0(r9)
    stfdx    f1, r9, r7
    add      r9, r9, r8
    dcbz     r0, r9
    lfd      f0, 0x0(r6)
    dcbz     r9, r7
    lfdx     f1, r6, r7
    add      r6, r6, r8
    stfd     f0, 0x0(r9)
    stfdx    f1, r9, r7
    add      r9, r9, r8
    dcbz     r0, r9
    lfd      f0, 0x0(r6)
    dcbz     r9, r7
    lfdx     f1, r6, r7
    add      r6, r6, r8
    stfd     f0, 0x0(r9)
    stfdx    f1, r9, r7
    add      r9, r9, r8
    dcbz     r0, r9
    lfd      f0, 0x0(r6)
    dcbz     r9, r7
    lfdx     f1, r6, r7
    stfd     f0, 0x0(r9)
    stfdx    f1, r9, r7
    b        L_803DE890
L_803DE7B4:
    lwz      r6, 0x0(r4)
    slwi     r8, r9, 3
    lwz      r0, 0x0(r5)
    slwi     r9, r9, 4
    add      r6, r6, r7
    lfd      f0, 0x0(r6)
    add      r7, r0, r7
    lfdx     f1, r6, r8
    add      r6, r6, r9
    stfd     f0, 0x0(r7)
    stfdx    f1, r7, r8
    add      r7, r7, r9
    lfd      f0, 0x0(r6)
    lfdx     f1, r6, r8
    add      r6, r6, r9
    stfd     f0, 0x0(r7)
    stfdx    f1, r7, r8
    add      r7, r7, r9
    lfd      f0, 0x0(r6)
    lfdx     f1, r6, r8
    add      r6, r6, r9
    stfd     f0, 0x0(r7)
    stfdx    f1, r7, r8
    add      r7, r7, r9
    lfd      f0, 0x0(r6)
    lfdx     f1, r6, r8
    stfd     f0, 0x0(r7)
    stfdx    f1, r7, r8
    lwz      r6, 0x4(r4)
    lwz      r7, 0x0(r3)
    lwz      r0, 0x4(r5)
    add      r6, r6, r7
    lfd      f0, 0x0(r6)
    add      r7, r0, r7
    lfdx     f1, r6, r8
    add      r6, r6, r9
    stfd     f0, 0x0(r7)
    stfdx    f1, r7, r8
    add      r7, r7, r9
    lfd      f0, 0x0(r6)
    lfdx     f1, r6, r8
    add      r6, r6, r9
    stfd     f0, 0x0(r7)
    stfdx    f1, r7, r8
    add      r7, r7, r9
    lfd      f0, 0x0(r6)
    lfdx     f1, r6, r8
    add      r6, r6, r9
    stfd     f0, 0x0(r7)
    stfdx    f1, r7, r8
    add      r7, r7, r9
    lfdx     f1, r6, r8
    lfd      f0, 0x0(r6)
    stfd     f0, 0x0(r7)
    stfdx    f1, r7, r8
L_803DE890:
    lwz      r6, 0x4(r3)
    lha      r3, 0xe(r5)
    clrlwi.  r0, r6, 27
    srawi    r0, r3, 3
    addze    r7, r0
    bne      L_803DEA78
    lwz      r3, 0x8(r4)
    lwz      r0, 0x8(r5)
    add      r3, r3, r6
    add      r4, r0, r6
    dcbz     r0, r4
    slwi     r0, r7, 3
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r0
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    add      r4, r4, r0
    dcbz     r0, r4
    lfd      f1, 0x8(r3)
    lfd      f0, 0x0(r3)
    stfd     f0, 0x0(r4)
    stfd     f1, 0x8(r4)
    blr
L_803DEA78:
    lwz      r3, 0x8(r4)
    slwi     r4, r7, 3
    lwz      r0, 0x8(r5)
    add      r3, r3, r6
    lfd      f0, 0x0(r3)
    add      r5, r0, r6
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f0, 0x0(r3)
    lfd      f1, 0x8(r3)
    add      r3, r3, r4
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    add      r5, r5, r4
    lfd      f1, 0x8(r3)
    lfd      f0, 0x0(r3)
    stfd     f0, 0x0(r5)
    stfd     f1, 0x8(r5)
    blr
}

/* Skipped macroblocks of a predicted picture: copied from the forward reference. */
#pragma opt_dead_assignments off
#pragma opt_propagation off
void fn_803DEC08(MpvHandle *h, s32 n) {
    s32 end;
    MpvPlanes *dst;
    MpvPlanes *src;
    MpvMbPos pos;

    dst = &h->frame.fwd;
    n--;
    end = h->mbNext;
    src = dst + 1;
    h->mbNext = end - n;
    h->mbCol -= n;
    while (h->mbCol < 0) {
        h->mbCol += h->picInfo.mbWidth;
        h->mbRow--;
    }
    while (h->mbNext < end) {
        s32 col;
        s32 row;
        s32 c8;
        s32 r8;

        row = h->mbRow;
        col = h->mbCol;
        r8 = row << 3;
        c8 = col << 3;
        pos.offC = c8 + r8 * dst->strideC;
        pos.offY = (col << 4) + (row << 4) * dst->strideY;
        fn_803DE67C(&pos, dst, src);
        h->mbCol++;
        if (h->mbCol >= h->picInfo.mbWidth) {
            h->mbCol = 0;
            h->mbRow++;
        }
        h->mbNext++;
    }
}

#pragma opt_dead_assignments reset
#pragma opt_propagation reset

/* Inverse DCT of the blocks, added to the prediction.  Hand-written assembly (no prologue, dcbz on the destination lines, paired-single arithmetic, registers used straight from the caller's arguments). */
asm void fn_803DED2C(MpvBlkInfo *blk, MpvBlockDst *blocks, s32 n) {
    nofralloc
    lis      r6, lbl_80518530@ha
    lwz      r8, 0x4(r3)
    addi     r6, r6, lbl_80518530@l
    lwz      r7, 0x8(r3)
    psq_l    f8, 0x0(r6), 1, 0
    addi     r9, r4, 0x4
    lwz      r3, 0xc(r3)
    li       r10, 0x0
    ps_merge11 f8, f8, f8
L_803DED50:
    cmpwi    r5, 0x0
    lwz      r4, 0x0(r9)
    lwz      r6, 0x4(r9)
    addi     r9, r9, 0x8
    blt      L_803DEEFC
    clrlwi.  r0, r4, 27
    bne      L_803DEE38
    li       r0, 0x4
    mtctr    r0
    addi     r8, r8, 0x80
L_803DED78:
    dcbz     r0, r4
    psq_l    f0, 0x0(r7), 0, 4
    psq_l    f4, 0x0(r3), 0, 4
    psq_l    f1, 0x2(r7), 0, 4
    psq_l    f5, 0x2(r3), 0, 4
    psq_l    f2, 0x4(r7), 0, 4
    psq_l    f6, 0x4(r3), 0, 4
    psq_l    f3, 0x6(r7), 0, 4
    psq_l    f7, 0x6(r3), 0, 4
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    ps_add   f0, f0, f8
    ps_add   f1, f1, f8
    ps_add   f2, f2, f8
    ps_add   f3, f3, f8
    psq_st   f0, 0x0(r4), 0, 5
    psq_st   f1, 0x2(r4), 0, 5
    psq_st   f2, 0x4(r4), 0, 5
    psq_st   f3, 0x6(r4), 0, 5
    add      r4, r4, r6
    dcbz     r0, r4
    psq_l    f0, 0x8(r7), 0, 4
    psq_l    f4, 0x8(r3), 0, 4
    psq_l    f1, 0xa(r7), 0, 4
    psq_l    f5, 0xa(r3), 0, 4
    psq_l    f2, 0xc(r7), 0, 4
    psq_l    f6, 0xc(r3), 0, 4
    psq_l    f3, 0xe(r7), 0, 4
    psq_l    f7, 0xe(r3), 0, 4
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    ps_add   f0, f0, f8
    ps_add   f1, f1, f8
    ps_add   f2, f2, f8
    ps_add   f3, f3, f8
    psq_st   f0, 0x0(r4), 0, 5
    psq_st   f1, 0x2(r4), 0, 5
    psq_st   f2, 0x4(r4), 0, 5
    psq_st   f3, 0x6(r4), 0, 5
    add      r4, r4, r6
    addi     r7, r7, 0x10
    addi     r3, r3, 0x10
    bdnz     L_803DED78
    b        L_803DF110
L_803DEE38:
    li       r0, 0x4
    mtctr    r0
    addi     r8, r8, 0x80
L_803DEE44:
    psq_l    f0, 0x0(r7), 0, 4
    psq_l    f4, 0x0(r3), 0, 4
    psq_l    f1, 0x2(r7), 0, 4
    psq_l    f5, 0x2(r3), 0, 4
    psq_l    f2, 0x4(r7), 0, 4
    psq_l    f6, 0x4(r3), 0, 4
    psq_l    f3, 0x6(r7), 0, 4
    psq_l    f7, 0x6(r3), 0, 4
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    ps_add   f0, f0, f8
    ps_add   f1, f1, f8
    ps_add   f2, f2, f8
    ps_add   f3, f3, f8
    psq_st   f0, 0x0(r4), 0, 5
    psq_st   f1, 0x2(r4), 0, 5
    psq_st   f2, 0x4(r4), 0, 5
    psq_st   f3, 0x6(r4), 0, 5
    add      r4, r4, r6
    psq_l    f0, 0x8(r7), 0, 4
    psq_l    f4, 0x8(r3), 0, 4
    psq_l    f1, 0xa(r7), 0, 4
    psq_l    f5, 0xa(r3), 0, 4
    psq_l    f2, 0xc(r7), 0, 4
    psq_l    f6, 0xc(r3), 0, 4
    psq_l    f3, 0xe(r7), 0, 4
    psq_l    f7, 0xe(r3), 0, 4
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    ps_add   f0, f0, f8
    ps_add   f1, f1, f8
    ps_add   f2, f2, f8
    ps_add   f3, f3, f8
    psq_st   f0, 0x0(r4), 0, 5
    psq_st   f1, 0x2(r4), 0, 5
    psq_st   f2, 0x4(r4), 0, 5
    psq_st   f3, 0x6(r4), 0, 5
    add      r4, r4, r6
    addi     r7, r7, 0x10
    addi     r3, r3, 0x10
    bdnz     L_803DEE44
    b        L_803DF110
L_803DEEFC:
    clrlwi.  r0, r4, 27
    bne      L_803DF010
    li       r0, 0x4
    mtctr    r0
L_803DEF0C:
    dcbz     r0, r4
    psq_l    f0, 0x0(r7), 0, 4
    psq_l    f4, 0x0(r3), 0, 4
    psq_l    f1, 0x2(r7), 0, 4
    psq_l    f5, 0x2(r3), 0, 4
    psq_l    f2, 0x4(r7), 0, 4
    psq_l    f6, 0x4(r3), 0, 4
    psq_l    f3, 0x6(r7), 0, 4
    psq_l    f7, 0x6(r3), 0, 4
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    psq_l    f4, 0x0(r8), 0, 5
    psq_l    f5, 0x4(r8), 0, 5
    psq_l    f6, 0x8(r8), 0, 5
    psq_l    f7, 0xc(r8), 0, 5
    ps_add   f0, f0, f8
    ps_add   f1, f1, f8
    ps_add   f2, f2, f8
    ps_add   f3, f3, f8
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    psq_st   f0, 0x0(r4), 0, 5
    psq_st   f1, 0x2(r4), 0, 5
    psq_st   f2, 0x4(r4), 0, 5
    psq_st   f3, 0x6(r4), 0, 5
    add      r4, r4, r6
    dcbz     r0, r4
    psq_l    f0, 0x8(r7), 0, 4
    psq_l    f4, 0x8(r3), 0, 4
    psq_l    f1, 0xa(r7), 0, 4
    psq_l    f5, 0xa(r3), 0, 4
    psq_l    f2, 0xc(r7), 0, 4
    psq_l    f6, 0xc(r3), 0, 4
    psq_l    f3, 0xe(r7), 0, 4
    psq_l    f7, 0xe(r3), 0, 4
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    psq_l    f4, 0x10(r8), 0, 5
    psq_l    f5, 0x14(r8), 0, 5
    psq_l    f6, 0x18(r8), 0, 5
    psq_l    f7, 0x1c(r8), 0, 5
    ps_add   f0, f0, f8
    ps_add   f1, f1, f8
    ps_add   f2, f2, f8
    ps_add   f3, f3, f8
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    psq_st   f0, 0x0(r4), 0, 5
    psq_st   f1, 0x2(r4), 0, 5
    psq_st   f2, 0x4(r4), 0, 5
    psq_st   f3, 0x6(r4), 0, 5
    add      r4, r4, r6
    addi     r7, r7, 0x10
    addi     r3, r3, 0x10
    addi     r8, r8, 0x20
    bdnz     L_803DEF0C
    b        L_803DF110
L_803DF010:
    li       r0, 0x4
    mtctr    r0
L_803DF018:
    psq_l    f0, 0x0(r7), 0, 4
    psq_l    f4, 0x0(r3), 0, 4
    psq_l    f1, 0x2(r7), 0, 4
    psq_l    f5, 0x2(r3), 0, 4
    psq_l    f2, 0x4(r7), 0, 4
    psq_l    f6, 0x4(r3), 0, 4
    psq_l    f3, 0x6(r7), 0, 4
    psq_l    f7, 0x6(r3), 0, 4
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    psq_l    f4, 0x0(r8), 0, 5
    psq_l    f5, 0x4(r8), 0, 5
    psq_l    f6, 0x8(r8), 0, 5
    psq_l    f7, 0xc(r8), 0, 5
    ps_add   f0, f0, f8
    ps_add   f1, f1, f8
    ps_add   f2, f2, f8
    ps_add   f3, f3, f8
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    psq_st   f0, 0x0(r4), 0, 5
    psq_st   f1, 0x2(r4), 0, 5
    psq_st   f2, 0x4(r4), 0, 5
    psq_st   f3, 0x6(r4), 0, 5
    add      r4, r4, r6
    psq_l    f0, 0x8(r7), 0, 4
    psq_l    f4, 0x8(r3), 0, 4
    psq_l    f1, 0xa(r7), 0, 4
    psq_l    f5, 0xa(r3), 0, 4
    psq_l    f2, 0xc(r7), 0, 4
    psq_l    f6, 0xc(r3), 0, 4
    psq_l    f3, 0xe(r7), 0, 4
    psq_l    f7, 0xe(r3), 0, 4
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    psq_l    f4, 0x10(r8), 0, 5
    psq_l    f5, 0x14(r8), 0, 5
    psq_l    f6, 0x18(r8), 0, 5
    psq_l    f7, 0x1c(r8), 0, 5
    ps_add   f0, f0, f8
    ps_add   f1, f1, f8
    ps_add   f2, f2, f8
    ps_add   f3, f3, f8
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    psq_st   f0, 0x0(r4), 0, 5
    psq_st   f1, 0x2(r4), 0, 5
    psq_st   f2, 0x4(r4), 0, 5
    psq_st   f3, 0x6(r4), 0, 5
    add      r4, r4, r6
    addi     r7, r7, 0x10
    addi     r3, r3, 0x10
    addi     r8, r8, 0x20
    bdnz     L_803DF018
L_803DF110:
    addi     r10, r10, 0x1
    slwi     r5, r5, 1
    cmpwi    r10, 0x6
    blt      L_803DED50
    blr
}

/* Adds the coded blocks to the prediction.  Hand-written assembly (no prologue, dcbz on the destination lines, paired-single loads and stores, registers used straight from the caller's arguments). */
asm void fn_803DF124(MpvBlkInfo *blk, MpvBlockDst *blocks, s32 n) {
    nofralloc
    lwz      r6, 0x4(r3)
    addi     r7, r4, 0x4
    lwz      r3, 0x8(r3)
    li       r9, 0x0
L_803DF134:
    cmpwi    r5, 0x0
    lwz      r4, 0x0(r7)
    lwz      r8, 0x4(r7)
    addi     r7, r7, 0x8
    blt      L_803DF240
    clrlwi.  r0, r4, 27
    addi     r6, r6, 0x80
    srwi     r0, r8, 3
    bne      L_803DF1DC
    dcbz     r0, r4
    slwi     r0, r0, 3
    lfd      f8, 0x0(r3)
    add      r8, r4, r0
    lfd      f9, 0x8(r3)
    lfd      f10, 0x10(r3)
    lfd      f11, 0x18(r3)
    stfd     f8, 0x0(r4)
    dcbz     r0, r8
    stfd     f9, 0x0(r8)
    add      r8, r8, r0
    dcbz     r0, r8
    stfd     f10, 0x0(r8)
    add      r8, r8, r0
    dcbz     r0, r8
    stfd     f11, 0x0(r8)
    add      r8, r8, r0
    dcbz     r0, r8
    lfd      f9, 0x28(r3)
    lfd      f10, 0x30(r3)
    lfd      f11, 0x38(r3)
    lfd      f8, 0x20(r3)
    stfd     f8, 0x0(r8)
    add      r8, r8, r0
    dcbz     r0, r8
    stfd     f9, 0x0(r8)
    add      r8, r8, r0
    dcbz     r0, r8
    stfd     f10, 0x0(r8)
    add      r8, r8, r0
    dcbz     r0, r8
    stfd     f11, 0x0(r8)
    b        L_803DF238
L_803DF1DC:
    lfd      f8, 0x0(r3)
    slwi     r0, r0, 3
    lfd      f9, 0x8(r3)
    add      r8, r4, r0
    lfd      f10, 0x10(r3)
    lfd      f11, 0x18(r3)
    stfd     f8, 0x0(r4)
    stfd     f9, 0x0(r8)
    add      r8, r8, r0
    stfd     f10, 0x0(r8)
    add      r8, r8, r0
    stfd     f11, 0x0(r8)
    add      r8, r8, r0
    lfd      f9, 0x28(r3)
    lfd      f10, 0x30(r3)
    lfd      f11, 0x38(r3)
    lfd      f8, 0x20(r3)
    stfd     f8, 0x0(r8)
    add      r8, r8, r0
    stfd     f9, 0x0(r8)
    add      r8, r8, r0
    stfd     f10, 0x0(r8)
    stfdx    f11, r8, r0
L_803DF238:
    addi     r3, r3, 0x40
    b        L_803DF38C
L_803DF240:
    clrlwi.  r0, r4, 27
    bne      L_803DF2F0
    li       r0, 0x4
    mtctr    r0
L_803DF250:
    dcbz     r0, r4
    psq_l    f0, 0x0(r6), 0, 3
    psq_l    f4, 0x0(r3), 0, 4
    psq_l    f1, 0x4(r6), 0, 3
    psq_l    f5, 0x2(r3), 0, 4
    psq_l    f2, 0x8(r6), 0, 3
    psq_l    f6, 0x4(r3), 0, 4
    psq_l    f3, 0xc(r6), 0, 3
    psq_l    f7, 0x6(r3), 0, 4
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    psq_st   f0, 0x0(r4), 0, 4
    psq_st   f1, 0x2(r4), 0, 4
    psq_st   f2, 0x4(r4), 0, 4
    psq_st   f3, 0x6(r4), 0, 4
    add      r4, r4, r8
    dcbz     r0, r4
    psq_l    f0, 0x10(r6), 0, 3
    psq_l    f4, 0x8(r3), 0, 4
    psq_l    f1, 0x14(r6), 0, 3
    psq_l    f5, 0xa(r3), 0, 4
    psq_l    f2, 0x18(r6), 0, 3
    psq_l    f6, 0xc(r3), 0, 4
    psq_l    f3, 0x1c(r6), 0, 3
    psq_l    f7, 0xe(r3), 0, 4
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    psq_st   f0, 0x0(r4), 0, 4
    psq_st   f1, 0x2(r4), 0, 4
    psq_st   f2, 0x4(r4), 0, 4
    psq_st   f3, 0x6(r4), 0, 4
    add      r4, r4, r8
    addi     r3, r3, 0x10
    addi     r6, r6, 0x20
    bdnz     L_803DF250
    b        L_803DF38C
L_803DF2F0:
    li       r0, 0x4
    mtctr    r0
L_803DF2F8:
    psq_l    f0, 0x0(r6), 0, 3
    psq_l    f4, 0x0(r3), 0, 4
    psq_l    f1, 0x4(r6), 0, 3
    psq_l    f5, 0x2(r3), 0, 4
    psq_l    f2, 0x8(r6), 0, 3
    psq_l    f6, 0x4(r3), 0, 4
    psq_l    f3, 0xc(r6), 0, 3
    psq_l    f7, 0x6(r3), 0, 4
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    psq_st   f0, 0x0(r4), 0, 4
    psq_st   f1, 0x2(r4), 0, 4
    psq_st   f2, 0x4(r4), 0, 4
    psq_st   f3, 0x6(r4), 0, 4
    add      r4, r4, r8
    psq_l    f0, 0x10(r6), 0, 3
    psq_l    f4, 0x8(r3), 0, 4
    psq_l    f1, 0x14(r6), 0, 3
    psq_l    f5, 0xa(r3), 0, 4
    psq_l    f2, 0x18(r6), 0, 3
    psq_l    f6, 0xc(r3), 0, 4
    psq_l    f3, 0x1c(r6), 0, 3
    psq_l    f7, 0xe(r3), 0, 4
    ps_add   f0, f0, f4
    ps_add   f1, f1, f5
    ps_add   f2, f2, f6
    ps_add   f3, f3, f7
    psq_st   f0, 0x0(r4), 0, 4
    psq_st   f1, 0x2(r4), 0, 4
    psq_st   f2, 0x4(r4), 0, 4
    psq_st   f3, 0x6(r4), 0, 4
    add      r4, r4, r8
    addi     r3, r3, 0x10
    addi     r6, r6, 0x20
    bdnz     L_803DF2F8
L_803DF38C:
    addi     r9, r9, 0x1
    slwi     r5, r5, 1
    cmpwi    r9, 0x6
    blt      L_803DF134
    blr
}

/* Predicts the three planes of a macroblock from ref with the motion vector mv: works out the
 * macroblock's offsets in the frame (into pos), then hands each block to the motion-compensation
 * routine of its half-pixel phase (lbl_805CA940 for chroma, lbl_805CA920 for luma; params[3]
 * selects the set and allows the half-pixel phases). */
#pragma opt_propagation off
#pragma opt_lifetimes off
void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {
    s32 sC;
    s32 row;
    s32 cx;
    u8 *src2;
    s32 sY;
    s32 pY;
    s32 offC;
    s32 offY;
    MpvMcArgs *mc;
    s32 col;
    s32 x;
    u8 *src1;
    s32 y;
    u8 *src0;
    s32 set;
    s32 c8;
    void (*funcC)(MpvMcArgs *mc);
    void (*funcY)(MpvMcArgs *mc);
    s32 hy;
    s32 hc;

    sC = ref->strideC;
    set = h->params[3];
    col = h->mbCol;
    row = h->mbRow;
    sY = ref->strideY;
    c8 = col << 3; /* named as in fn_803DF8FC */
    pos->offC = c8 + (row << 3) * sC;
    pos->offY = (col << 4) + (row << 4) * ref->strideY;
    y = mv->y;
    x = mv->x;
    hy = x & 1;
    offY = (x >> 1) + (y >> 1) * sY;
    pY = pos->offY; /* the luma offset read back from pos */
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][hy];
    cx = x / 2;
    offC = (cx >> 1) + ((y / 2) >> 1) * sC; /* y / 2: the chroma row, read again below */
    offC = pos->offC + offC;
    offY = pY + offY;
    hc = cx & 1;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][(y / 2) & 1][hc];
    hc &= set;
    hy &= set;
    mc = &h->sub078.mc;
    mc->stride = sC;
    mc->coef = coef;
    src0 = ref->u + offC;
    mc->src = src0;
    mc->src2 = src0 + sC + hc;
    funcC(mc);
    mc->coef = coef + 0x20;
    src1 = ref->v + offC;
    mc->src = src1;
    mc->src2 = src1 + sC + hc;
    funcC(mc);
    mc->stride = sY;
    mc->coef = coef + 0x40;
    src2 = ref->y + offY;
    mc->src = src2;
    mc->src2 = src2 + (sY + hy);
    funcY(mc);
}
#pragma opt_propagation reset
#pragma opt_lifetimes reset

/* Points the six blocks at the macroblock in the frame being decoded. */
#define MPV_SET_BLOCKS(h, pos) \
    do { \
        MpvBlockDst *b_ = (h)->blocks; \
        b_[0].dst = (h)->bufU + (pos).offC; \
        b_[1].dst = (h)->bufV + (pos).offC; \
        b_[2].dst = (h)->bufY + (pos).offY; \
        b_[3].dst = b_[2].dst + 8; \
        b_[4].dst = b_[2].dst + (h)->strideY * 8; \
        b_[5].dst = b_[4].dst + 8; \
    } while (0)

/* A bidirectionally predicted macroblock. */
void fn_803DF540(MpvHandle *h) {
    MpvMbPos pos;
    MpvPlanes *ref = &h->frame.fwd;
    MpvBlkInfo *blk = &h->blk;

    fn_803DF3A0(h, h->blk.coef0, &pos, ref, (MpvMotion *)h->unk2F0);
    fn_803DF3A0(h, blk->coef1, &pos, &ref[1], (MpvMotion *)h->unk314);
    MPV_SET_BLOCKS(h, pos);
    fn_803DED2C(blk, h->blocks, h->unk34C);
}

/* A macroblock predicted from the backward reference. */
void fn_803DF618(MpvHandle *h) {
    MpvMbPos pos;
    MpvBlkInfo *blk = &h->blk;

    fn_803DF3A0(h, blk->coef0, &pos, &h->frame.bwd, (MpvMotion *)h->unk314);
    MPV_SET_BLOCKS(h, pos);
    fn_803DF124(blk, h->blocks, h->unk34C);
}

/* A macroblock predicted from the forward reference. */
void fn_803DF6CC(MpvHandle *h) {
    MpvMbPos pos;
    MpvBlkInfo *blk = &h->blk;

    fn_803DF3A0(h, blk->coef0, &pos, &h->frame.fwd, (MpvMotion *)h->unk2F0);
    MPV_SET_BLOCKS(h, pos);
    fn_803DF124(blk, h->blocks, h->unk34C);
}

/* Stores the inverse-DCT output of intra blocks.  Hand-written assembly (no prologue, dcbz on the destination lines, paired-single quantised loads and stores, registers used straight from the caller's arguments). */
asm void fn_803DF780(void *work, MpvBlockDst *blocks, u8 *clip) {
    nofralloc
    addi     r4, r4, 0x4
    li       r5, 0x6
L_803DF788:
    lwz      r7, 0x0(r4)
    lwz      r6, 0x4(r4)
    addi     r4, r4, 0x8
    clrlwi.  r0, r7, 27
    bne      L_803DF850
    li       r0, 0x2
    mtctr    r0
L_803DF7A4:
    dcbz     r0, r7
    psq_l    f0, 0x0(r3), 0, 3
    psq_l    f1, 0x4(r3), 0, 3
    psq_l    f2, 0x8(r3), 0, 3
    psq_l    f3, 0xc(r3), 0, 3
    psq_st   f0, 0x0(r7), 0, 3
    psq_st   f1, 0x2(r7), 0, 3
    psq_st   f2, 0x4(r7), 0, 3
    psq_st   f3, 0x6(r7), 0, 3
    add      r7, r7, r6
    dcbz     r0, r7
    psq_l    f0, 0x10(r3), 0, 3
    psq_l    f1, 0x14(r3), 0, 3
    psq_l    f2, 0x18(r3), 0, 3
    psq_l    f3, 0x1c(r3), 0, 3
    psq_st   f0, 0x0(r7), 0, 3
    psq_st   f1, 0x2(r7), 0, 3
    psq_st   f2, 0x4(r7), 0, 3
    psq_st   f3, 0x6(r7), 0, 3
    add      r7, r7, r6
    dcbz     r0, r7
    psq_l    f0, 0x20(r3), 0, 3
    psq_l    f1, 0x24(r3), 0, 3
    psq_l    f2, 0x28(r3), 0, 3
    psq_l    f3, 0x2c(r3), 0, 3
    psq_st   f0, 0x0(r7), 0, 3
    psq_st   f1, 0x2(r7), 0, 3
    psq_st   f2, 0x4(r7), 0, 3
    psq_st   f3, 0x6(r7), 0, 3
    add      r7, r7, r6
    dcbz     r0, r7
    psq_l    f0, 0x30(r3), 0, 3
    psq_l    f1, 0x34(r3), 0, 3
    psq_l    f2, 0x38(r3), 0, 3
    psq_l    f3, 0x3c(r3), 0, 3
    psq_st   f0, 0x0(r7), 0, 3
    psq_st   f1, 0x2(r7), 0, 3
    psq_st   f2, 0x4(r7), 0, 3
    psq_st   f3, 0x6(r7), 0, 3
    add      r7, r7, r6
    addi     r3, r3, 0x40
    bdnz     L_803DF7A4
    b        L_803DF8F0
L_803DF850:
    li       r0, 0x2
    mtctr    r0
L_803DF858:
    psq_l    f0, 0x0(r3), 0, 3
    psq_l    f1, 0x4(r3), 0, 3
    psq_l    f2, 0x8(r3), 0, 3
    psq_l    f3, 0xc(r3), 0, 3
    psq_st   f0, 0x0(r7), 0, 3
    psq_st   f1, 0x2(r7), 0, 3
    psq_st   f2, 0x4(r7), 0, 3
    psq_st   f3, 0x6(r7), 0, 3
    add      r7, r7, r6
    psq_l    f0, 0x10(r3), 0, 3
    psq_l    f1, 0x14(r3), 0, 3
    psq_l    f2, 0x18(r3), 0, 3
    psq_l    f3, 0x1c(r3), 0, 3
    psq_st   f0, 0x0(r7), 0, 3
    psq_st   f1, 0x2(r7), 0, 3
    psq_st   f2, 0x4(r7), 0, 3
    psq_st   f3, 0x6(r7), 0, 3
    add      r7, r7, r6
    psq_l    f0, 0x20(r3), 0, 3
    psq_l    f1, 0x24(r3), 0, 3
    psq_l    f2, 0x28(r3), 0, 3
    psq_l    f3, 0x2c(r3), 0, 3
    psq_st   f0, 0x0(r7), 0, 3
    psq_st   f1, 0x2(r7), 0, 3
    psq_st   f2, 0x4(r7), 0, 3
    psq_st   f3, 0x6(r7), 0, 3
    add      r7, r7, r6
    psq_l    f0, 0x30(r3), 0, 3
    psq_l    f1, 0x34(r3), 0, 3
    psq_l    f2, 0x38(r3), 0, 3
    psq_l    f3, 0x3c(r3), 0, 3
    psq_st   f0, 0x0(r7), 0, 3
    psq_st   f1, 0x2(r7), 0, 3
    psq_st   f2, 0x4(r7), 0, 3
    psq_st   f3, 0x6(r7), 0, 3
    add      r7, r7, r6
    addi     r3, r3, 0x40
    bdnz     L_803DF858
L_803DF8F0:
    subic.   r5, r5, 0x1
    bgt      L_803DF788
    blr
}

/* An intra macroblock. */
#pragma opt_dead_assignments off
#pragma opt_propagation off
void fn_803DF8FC(MpvHandle *h) {
    s32 sY = h->strideY;
    s32 col;
    s32 row;
    s32 c8;
    MpvBlockDst *b_;
    MpvMbPos pos;

    row = h->mbRow;
    col = h->mbCol;
    c8 = col << 3;
    pos.offC = c8 + (row << 3) * h->strideC;
    pos.offY = (col << 4) + (row << 4) * sY;
    b_ = h->blocks;
    b_[0].dst = h->bufU + pos.offC;
    b_[1].dst = h->bufV + pos.offC;
    b_[2].dst = h->bufY + pos.offY;
    b_[3].dst = b_[2].dst + 8;
    b_[4].dst = b_[2].dst + sY * 8;
    b_[5].dst = b_[4].dst + 8;
    fn_803DF780((u8 *)h + 0x3A0, h->blocks, h->clip);
}
#pragma opt_dead_assignments reset
#pragma opt_propagation reset
