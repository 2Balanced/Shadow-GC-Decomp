/* CRI Sofdec (SFD): the time-sync status record and its debug dump, 0x803FEB30..0x803FF848
 * (wave 45, c7).  .text 0x803FEB30..0x803FF848, .rodata 0x805189F8..0x80518B98,
 * .bss 0x805DD6B8..0x805DD6D0.
 *
 * A 0x1C0-byte record (fn_803FF678 clears and initialises it; its column header "tst,
 * help_time_sec, ... adxt_stat" is a local character array, which is why that string comes
 * before fn_803FEB30's format string in .rodata although fn_803FF678 is the later function) with
 * small setters (fn_803FF600 .. fn_803FF670), a 64-bit time accumulator (fn_803FF580) and the
 * printer fn_803FEB30 (sprintf with the "%p, %ld, ..." format).  The file starts after the clock
 * file's .bss word pair and ends before the SFH header readers (sfh_info.c, no .rodata of their
 * own) that precede the "CRI SFH/GC Ver.1.19" banner.  Deferred inlining: definitions in reverse
 * address order.  Built with cflags_cri_sfd.
 *
 * Status: fn_803FF678 and fn_803FEB30 are not written yet. */
#include "CRI/c7.h"

/* A pair of 64-bit values (copied with lfd/stfd). */
typedef struct SfdTstPair {
    s64 a;
    s64 b;
} SfdTstPair;

typedef struct SfdTst {
    s32 f_000;
    s32 f_004;
    s32 f_008;
    s32 f_00C;
    s32 f_010;
    u8 pad_014[0x128 - 0x14];
    s64 acc;                /* +0x128 */
    s64 rate;               /* +0x130 */
    SfdTstPair p138;
    SfdTstPair p148;
    SfdTstPair p158;
    SfdTstPair p168;
    u8 pad_178[0x1C0 - 0x178];
} SfdTst;

void fn_803FF670(SfdTst *tst, s32 v) {
    tst->f_000 = v;
}

void fn_803FF65C(SfdTst *tst, SfdTstPair *p) {
    tst->p138 = *p;
}

void fn_803FF648(SfdTst *tst, SfdTstPair *p) {
    tst->p148 = *p;
}

void fn_803FF634(SfdTst *tst, SfdTstPair *p) {
    tst->p158 = *p;
}

void fn_803FF620(SfdTst *tst, SfdTstPair *p) {
    tst->p168 = *p;
}

void fn_803FF610(SfdTst *tst, s32 v) {
    if (v > 0) {
        tst->f_010 = v;
    }
}

void fn_803FF608(SfdTst *tst, s32 v) {
    tst->f_004 = v;
}

void fn_803FF600(SfdTst *tst, s32 v) {
    tst->f_00C = v;
}

void fn_803FF580(SfdTst *tst, SfdTstPair *p) {
    if (tst->f_00C == 0) {
        tst->acc += tst->rate * p->a / p->b;
    }
}
