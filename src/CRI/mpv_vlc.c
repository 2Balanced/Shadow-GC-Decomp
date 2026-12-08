/* CRI MPV: the VLC decoding tables, 0x803DE34C..0x803DE58C (range c4, wave 45).
 * fn_803DE34C (called by MPV_Init) builds the tables (the builders of mpv_vlctbl.c, called out of
 * line although fn_803DD55C would be expanded here, so they are another file), points the 22
 * table pointers at them and, given a work area, copies the most used tables there.  .rodata:
 * six coefficient tables; .bss: the tables and the pointers (lbl_805C92C8..lbl_805CA920), which
 * this file addresses from one pooled base.
 * Built with cflags_cri_mpv.  Status: Matching (2/2, wave 58).  The .bss is laid out in address
 * order by a stand-in the linker drops (MpvVlcBssOrder), and the data match.  fn_803DE578 is an asm
 * function (see there) and matches.  fn_803DE34C matches since wave 58 (see the end of this
 * comment).  History, when it was about 16 rows off: after the 0x280 copy retail forms
 * work + 0x300 once in a saved register and addresses the last five copies from it (-0x100 ..
 * -0x300); GC/2.7 forms each from work (a pointer variable, folded offsets and the pragmas do
 * not reproduce it).  Wave 47 (probes/CRI_mpv_vlc_c5.py): a running pointer, p - k from a local
 * p = work + 0x300 (with opt_propagation off too), integer arithmetic, u32 casts, an inline
 * helper taking the base and a constant held in a variable are all folded back to work + k; only
 * a base GC/2.7 cannot see through (the stored pointer read back) keeps a base register, and then
 * the 0x280 copy uses it too.  Wave 51 (probes/CRI_mpv_vlc_w51c2a.py): an inline result
 * p = work + 0x300 defined in the 0x300 copy's block next to the store of work + 0x300 is not
 * propagated into the later blocks (p - 0x100 ...: 6 rows, retail forms p one block later); defined
 * in the 0x280 block it is folded again.  Wave 52 (probes/CRI_mpv_vlc_w52c1*.py): block-scope
 * pointers per copy (const or not, with and without a base), a base made from work + 0x280 and a
 * typed u32 step are folded the same way; a base kept as a stored value (q = work + 0x280 stored
 * to lbl_805CA8F0) is not folded but then is that copy's address (10 rows).
 * Wave 53 (probes/CRI_mpv_vlc_w53c1*.py): the folding is value-based and happens before
 * allocation at -O2 and up (alloctrace --ir shows the uses already on work): reassigning work
 * (work += 0x300, work = p, work = 0 after p's definition, also under opt_lifetimes off), an inline
 * that writes its parameter, static const offsets, optimization_level 2/3 and the optimizer
 * pragmas together all fold.  Only a merge stops it: p = work + 0x300 followed by
 * `if (work == NULL) p = NULL;` keeps p in r18 with retail's addi r18,r29,768 and p - 0x100 ...
 * (10 rows), but the redundant test stays in the code.
 * Wave 54 (probes/CRI_mpv_vlc_w54c1a..d.py): p read back from lbl_805CA8E0 after the 0x300 call
 * is retail's code but for that one load (1 row: `lwz r18,5656(r31)` where retail has
 * `addi r18,r29,768`); read before the call it is forwarded from the store and folded (10 rows).
 * `p = work + 0x300; lbl_805CA8E0 = p;` keeps p unfolded as the 0x300 copy's own value (5 rows,
 * p one block early).  A second `work + 0x300` (unused, copied, compared), the definition
 * under opt_propagation/opt_lifetimes/opt_common_subs off, and the last five copies in a second
 * `if (work != NULL)` (not threaded: the test stays) do not give it.  The .bss in reverse
 * definition order without the stand-in is not retail's order: this file's .bss follows first use.
 * Wave 56 (probes/CRI_mpv_vlc_w56c1a.py): `#pragma optimization_level 1` keeps p = work + 0x300 as
 * retail's addi r18,r29,768 with p - 0x100 ... (level 1 folds only within a block), but level 1
 * has no global common subexpressions, so the five table addresses retail reuses inside the if
 * (lbl_805C92C8 in r4, four in r24-r27, `mr r4,r26` ...) are recomputed (15 rows); written as
 * locals assigned where they are stored they give retail's code but for four saved registers
 * (20 rows, no renumbering fixes it); levels 2 and 3 fold p as level 4 does.
 * Wave 58 (probes/CRI_mpv_vlc_w58c1a..j.py): the fold is the back end's add propagation (run after
 * value numbering and copy propagation): p = base + k is folded into a use only while base still
 * holds the value it had at p's definition.  A dead `work = NULL;` right after p = work + 0x300,
 * kept by opt_dead_assignments off, redefines work, so p stays a register of its own (retail's
 * addi r18,r29,768 and p - 0x100 ...) and the dead clear is deleted after the fold (0 rows).
 * `work = p` and `work += 0x300` are folded through (9 rows); copies, dead expression statements,
 * local arrays, if (1), offsets held in variables and the back-end pragmas do not stop the fold. */
#include "CRI/c4.h"

void fn_803DDD90(void);
void fn_803DD9CC(void);
void fn_803DD610(void);
void fn_803DD55C(void);
void fn_803DD3F0(void);
void fn_803DD014(void);
void fn_803DC638(void);
void fn_803DC3B4(void);
void fn_803DC140(void);
void fn_803DBC38(void);
void fn_803DB7CC(void);
void fn_803DB504(void);
void fn_803DCE6C(u8 *table);
void fn_80402208(void *dst, const void *src, s32 words);

const u16 lbl_80518480[16] = {
    0x1201, 0x1101, 0x1001, 0x0F01, 0x0306, 0x0210, 0x020F, 0x020E,
    0x020D, 0x020C, 0x020B, 0x011F, 0x011E, 0x011D, 0x011C, 0x011B,
};
const u16 lbl_805184A0[16] = {
    0x2800, 0x2700, 0x2600, 0x2500, 0x2400, 0x2300, 0x2200, 0x2100,
    0x2000, 0x0E01, 0x0D01, 0x0C01, 0x0B01, 0x0A01, 0x0901, 0x0801,
};
const u16 lbl_805184C0[16] = {
    0x1F00, 0x1E00, 0x1D00, 0x1C00, 0x1B00, 0x1A00, 0x1900, 0x1800,
    0x1700, 0x1600, 0x1500, 0x1400, 0x1300, 0x1200, 0x1100, 0x1000,
};
const u16 lbl_805184E0[16] = {
    0x020A, 0x0209, 0x0305, 0x0403, 0x0502, 0x0701, 0x0601, 0x0F00,
    0x0E00, 0x0D00, 0x0C00, 0x011A, 0x0119, 0x0118, 0x0117, 0x0116,
};
const u16 lbl_80518500[16] = {
    0x0B00, 0x0208, 0x0304, 0x0A00, 0x0402, 0x0207, 0x0115, 0x0114,
    0x0900, 0x0113, 0x0112, 0x0501, 0x0303, 0x0800, 0x0206, 0x0111,
};
const u16 lbl_80518520[8] = {
    0x0110, 0x0205, 0x0700, 0x0302, 0x0401, 0x010F, 0x010E, 0x0204,
};

u8 lbl_805C92C8[0x200];
u8 lbl_805C94C8[0x400];
u8 lbl_805C98C8[0x400];
u8 lbl_805C9CC8[0x80];
u8 lbl_805C9D48[0x80];
u8 lbl_805C9DC8[0x400];
u8 lbl_805CA1C8[0x40];
u8 lbl_805CA208[0x100];
u8 lbl_805CA308[0x80];
u8 lbl_805CA388[0x40];
u8 lbl_805CA3C8[0x40];
u8 lbl_805CA408[0x100];
u8 lbl_805CA508[0x40];
u8 lbl_805CA548[0x100];
u8 lbl_805CA648[0x80];
u8 lbl_805CA6C8[0x200];
void *lbl_805CA8C8;
void *lbl_805CA8CC;
void *lbl_805CA8D0;
void *lbl_805CA8D4;
void *lbl_805CA8D8;
void *lbl_805CA8DC;
void *lbl_805CA8E0;
void *lbl_805CA8E4;
void *lbl_805CA8E8;
void *lbl_805CA8EC;
void *lbl_805CA8F0;
void *lbl_805CA8F4;
void *lbl_805CA8F8;
void *lbl_805CA8FC;
void *lbl_805CA900;
void *lbl_805CA904;
void *lbl_805CA908;
void *lbl_805CA90C;
void *lbl_805CA910;
void *lbl_805CA914;
void *lbl_805CA918;
void *lbl_805CA91C;

/* Stand-in, not in the game: an uncalled function that the linker drops.  GC/2.7 lays the
 * file's .bss out in the order of first use, and retail has the tables and then the pointers in
 * address order; touching each of them here, in that order, ahead of fn_803DE34C keeps them so. */
void MpvVlcBssOrder(void) {
    lbl_805C92C8[0] = 0;
    lbl_805C94C8[0] = 0;
    lbl_805C98C8[0] = 0;
    lbl_805C9CC8[0] = 0;
    lbl_805C9D48[0] = 0;
    lbl_805C9DC8[0] = 0;
    lbl_805CA1C8[0] = 0;
    lbl_805CA208[0] = 0;
    lbl_805CA308[0] = 0;
    lbl_805CA388[0] = 0;
    lbl_805CA3C8[0] = 0;
    lbl_805CA408[0] = 0;
    lbl_805CA508[0] = 0;
    lbl_805CA548[0] = 0;
    lbl_805CA648[0] = 0;
    lbl_805CA6C8[0] = 0;
    lbl_805CA8C8 = 0;
    lbl_805CA8CC = 0;
    lbl_805CA8D0 = 0;
    lbl_805CA8D4 = 0;
    lbl_805CA8D8 = 0;
    lbl_805CA8DC = 0;
    lbl_805CA8E0 = 0;
    lbl_805CA8E4 = 0;
    lbl_805CA8E8 = 0;
    lbl_805CA8EC = 0;
    lbl_805CA8F0 = 0;
    lbl_805CA8F4 = 0;
    lbl_805CA8F8 = 0;
    lbl_805CA8FC = 0;
    lbl_805CA900 = 0;
    lbl_805CA904 = 0;
    lbl_805CA908 = 0;
    lbl_805CA90C = 0;
    lbl_805CA910 = 0;
    lbl_805CA914 = 0;
    lbl_805CA918 = 0;
    lbl_805CA91C = 0;
}

/* Builds the VLC tables and points the table pointers at them (and at copies in work).
 * The copies below work + 0x300 are addressed from p = work + 0x300, after which work is cleared.
 * The clear is a dead assignment, kept by opt_dead_assignments off, and it is what keeps p:
 * GC/2.7's back end folds p = base + k into each use ("add propagation") only while the base is
 * unchanged from p's definition to the use, so with work redefined p stays a register of its own
 * (retail's addi r18,r29,768 and p - 0x100 ...); the clear itself is deleted later (wave 58). */
#pragma opt_dead_assignments off
void fn_803DE34C(u8 *work) {
    u8 *p; /* the end of the lower tables in work */

    fn_803DDD90();
    fn_803DD9CC();
    fn_803DD610();
    fn_803DD55C();
    fn_803DD3F0();
    fn_803DD014();
    fn_803DCE6C(lbl_805C9DC8);
    fn_803DC638();
    fn_803DC3B4();
    fn_803DC140();
    fn_803DBC38();
    fn_803DB7CC();
    fn_803DB504();
    lbl_805CA91C = lbl_805CA6C8;
    lbl_805CA918 = lbl_805CA648;
    lbl_805CA914 = lbl_805CA548;
    lbl_805CA910 = lbl_805CA508;
    lbl_805CA90C = lbl_805CA408;
    lbl_805CA908 = lbl_805CA3C8;
    lbl_805CA904 = lbl_805CA388;
    lbl_805CA900 = lbl_805CA308;
    lbl_805CA8FC = lbl_805CA208;
    lbl_805CA8F8 = lbl_805CA1C8;
    lbl_805CA8F4 = lbl_805C9DC8;
    lbl_805CA8F0 = lbl_805C9D48;
    lbl_805CA8EC = lbl_805C9CC8;
    lbl_805CA8E8 = lbl_805C98C8;
    lbl_805CA8E4 = lbl_805C94C8;
    lbl_805CA8E0 = (void *)lbl_80518480;
    lbl_805CA8DC = (void *)lbl_805184A0;
    lbl_805CA8D8 = (void *)lbl_805184C0;
    lbl_805CA8D4 = (void *)lbl_805184E0;
    lbl_805CA8D0 = (void *)lbl_80518500;
    lbl_805CA8CC = (void *)lbl_80518520;
    lbl_805CA8C8 = lbl_805C92C8;
    if (work != NULL) {
        lbl_805CA8C8 = work + 0x3B0;
        fn_80402208(lbl_805CA8C8, lbl_805C92C8, 0x80);
        lbl_805CA8CC = work + 0x3A0;
        fn_80402208(lbl_805CA8CC, lbl_80518520, 0x4);
        lbl_805CA8D0 = work + 0x380;
        fn_80402208(lbl_805CA8D0, lbl_80518500, 0x8);
        lbl_805CA8D4 = work + 0x360;
        fn_80402208(lbl_805CA8D4, lbl_805184E0, 0x8);
        lbl_805CA8D8 = work + 0x340;
        fn_80402208(lbl_805CA8D8, lbl_805184C0, 0x8);
        lbl_805CA8DC = work + 0x320;
        fn_80402208(lbl_805CA8DC, lbl_805184A0, 0x8);
        lbl_805CA8E0 = work + 0x300;
        fn_80402208(lbl_805CA8E0, lbl_80518480, 0x8);
        lbl_805CA8F0 = work + 0x280;
        p = work + 0x300;
        work = NULL;
        fn_80402208(lbl_805CA8F0, lbl_805C9D48, 0x20);
        lbl_805CA8EC = p - 0x100;
        fn_80402208(lbl_805CA8EC, lbl_805C9CC8, 0x20);
        lbl_805CA8FC = p - 0x200;
        fn_80402208(lbl_805CA8FC, lbl_805CA208, 0x40);
        lbl_805CA8F8 = p - 0x240;
        fn_80402208(lbl_805CA8F8, lbl_805CA1C8, 0x10);
        lbl_805CA904 = p - 0x280;
        fn_80402208(lbl_805CA904, lbl_805CA388, 0x10);
        lbl_805CA900 = p - 0x300;
        fn_80402208(lbl_805CA900, lbl_805CA308, 0x20);
    }
}
#pragma opt_dead_assignments reset

/* The decoder's own check at MPV_Init: always 0.  Hand-written assembly: an unconditional branch
 * over a dead blr, which GC/2.7 never leaves at any optimisation level, ahead of a 0 >> 31 that
 * it would have folded. */
asm s32 fn_803DE578(void) {
    nofralloc
    b skip
    blr
skip:
    li r0, 0
    srwi r3, r0, 31
    blr
}
