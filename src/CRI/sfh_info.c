/* CRI Sofdec (SFH): readers of a parsed Sofdec stream header, 0x803FF848..0x80401744
 * (wave 45, c7).  .text 0x803FF848..0x80401744, .data 0x80569CD0..0x80569CF8 (fn_804004C0's
 * switch table).
 *
 * About forty small functions, called from SFD's header reader fn_803F094C (and a few from
 * 0x804026E8), each checking the header (state and version), finding the stream entry with a
 * given stream id among the 26 entries of 0x40 bytes at +0x180 of the header data, classifying
 * the id (0xC0-0xDF audio, 0xE0-0xEF video, 0xBD/0xBF private) and returning one field.  The
 * checks are inline helpers expanded in every function.  This file runs past the share's end
 * (0x80400338): it ends at 0x80401744, where the functions that use the "Ver." and
 * "SofdecStream" strings after the "CRI SFH/GC Ver.1.19" banner begin.  It has no .rodata;
 * whether it belongs to SFH (the header library) or to SFD is not settled by the binary (its
 * callers are SFD's; its subject is SFH's), so it is named after the header it reads.  Deferred
 * inlining: definitions in reverse address order.  Built with cflags_cri_sfd.
 *
 * Status (wave 46): every function is written; the header checks are the inline helpers of
 * CRI/c7.h (CRI_SFH_INLINES), shared with src/CRI/sfh.c: the state test is a switch
 * (cases -1, 0, 1), the entry search an inline over the data pointer whose result starts as NULL
 * and whose counter retail keeps as a copy of that zero.  Open: the seven 32-bit byte-swapping
 * readers (fn_8040102C, fn_804010C8, fn_80401164, fn_80401200, fn_804014E0, fn_804016A8 and
 * fn_80400AD4): GC/2.7's peephole turns every shift-and-mask spelling, the __rlwinm/__rlwimi
 * intrinsics included, into stwbrx when the value is stored, where retail keeps the rlwinm and
 * three rlwimi; `#pragma peephole off` gives retail's sequence but acts on the whole file (the
 * state at the end of a deferred file), which breaks every other function.  fn_80400810 keeps
 * srawi/clrlwi for its 16-bit swap where GC/2.7 folds them into one rlwinm. Wave 49: `#pragma
 * peephole off` for the whole file gives srwi/rlwinm/slwi/or (8 rows), not retail's rlwimi chain;
 * GC/1.3.2, 2.0, 2.5 and 2.6 also emit stwbrx; optimization_level 1-3, optimize_for_size and
 * scheduling off do not help.
 *
 * Wave 50 (agent C4): not an asm routine; a compiler-version difference.  (1) `#pragma
 * defer_codegen off` at the top makes `#pragma peephole off/reset` act on one function (the
 * function order would then have to be reversed), and the __rlwinm/__rlwimi chain then gives
 * retail's four instructions with one register row left: the loaded word in r5 where retail has
 * r6 (tools/colsim.py: no single renumbering or neighbour change reaches r6).  (2) Retail's r6
 * fits an allocation made BEFORE the rlwimi merge: the shift/mask/or spelling compiled with the
 * peephole off keeps temporaries in r5 and r0 beside the word, and a post-allocation merge of
 * those into rlwimi leaves the word in r6 and the result in r0.  GC/2.7 merges before allocation
 * (with the peephole on the word is in r5 even for a volatile store) and adds the stwbrx rule.
 * (3) CodeWarrior optimises asm statements too: an `asm {}` block (register variables) is turned
 * into stwbrx, `asm volatile` keeps the chain but the store still becomes stwbrx, and naming r0/r6
 * in the block moves every other register of the function.  probes/CRI_sfh_info_C4a.py to C4i.py.
 * Wave 53 (agent C5): fn_80400810 matches with its own swap inline (SfhSwap16b, the high byte cast
 * to u8) and an if in place of the conditional; fn_8040157C keeps SfhSwap16.
 * probes/CRI_sfh_info_W53C5.py.
 * Wave 55 (agent C5): `#pragma optimizewithasm off` does not stop the stwbrx rule either (asm
 * statements and asm volatile blocks are still merged).  `#pragma defer_codegen off` with the
 * functions defined in address order keeps every other function at 0 rows, but per-function
 * `peephole off` leaves 5 rows per stwbrx reader (11 in fn_80400AD4, whose address folds move).
 * Still a compiler-version blocker.  probes/CRI_sfh_info_W55C5.py, CRI_sfh_info_W55C5b.py.
 * Wave 56 (agent C5): the whole file built with each other installed compiler (configure.py's
 * mw_version): GC/1.0, 1.1, 1.1p1, 1.2.5 and 1.2.5n keep 5 of the 28 functions and still emit
 * stwbrx; 1.3, 1.3.2r and 2.0p1 give GC/2.7's object (21/28); the 3.0a3 and 3.0a5 builds drop the
 * stwbrx rule (the word in r6, as retail) but match none of the 28 (prologues, scheduling and
 * colouring all move).  No installed compiler builds the file.
 * Wave 57 (agent C5): on wave 55's defer_codegen/peephole base with the __rlwinm/__rlwimi chain
 * (fn_8040102C 5 rows: the word in r5, retail r6) the chain as separate temporaries, nested, on a
 * copied input, through a pointer, into a block temporary or from a volatile read keeps the word
 * in r5 (r0 through the pointer): data dies at the load, so nothing in r5 is a neighbour of the
 * word.  probes/CRI_sfh_info_W57C5.py.
 * Wave 58 (agent C5): all 28 match, with the file deferred and the peephole on.  The stwbrx rule is
 * a pre-allocation peephole on a store whose value is the merged rlwinm/rlwimi chain of ONE
 * register that still holds the same value at the store: a chain over two registers, a store in
 * another block, or that register redefined between the swap and the store keeps the chain and a
 * plain stw.  A dead redefinition reaches the peephole only when it writes the carry (a signed
 * shift: a dead srwi, add, load or copy is deleted first), the variable is one web (opt_lifetimes
 * off) and dead assignments are kept (opt_dead_assignments off); the post-allocation peephole then
 * deletes it, so it leaves no code but still counts in the interference graph.  Each reader writes
 * `w = word; r = SfhSwap32(w); d = (s32)w >> 2; w = (s32)w >> 1; *out = r;`: the shift of w hides
 * the swap from the stwbrx rule, and the dead d (declared first, so coloured before w, beside the
 * chain's r0) takes the lowest free register (r5, or r4 in fn_80400AD4), which leaves the word
 * r6 as retail.  These two statements are NOT the original's code: retail's compiler (a later
 * CodeWarrior without the stwbrx rule, as the GC/3.0a builds show) needed neither; they are the
 * GC/2.7 workaround for a compiler-version difference.  `w = (s32)data >> 1` alone also matches
 * the six header readers (data kept live past the load holds r5); the dead statements inside an
 * inline function are deleted early (stwbrx again).  The swap high byte first gives retail's
 * rlwimi order.  probes/CRI_sfh_info_W58C5.py to W58C5d.py. */
/* For the readers' dead shifts (see the header): one web per variable, dead assignments kept until
 * allocation.  Every other function of the file compiles the same with or without them. */
#pragma opt_lifetimes off
#pragma opt_dead_assignments off
#define CRI_SFH_INLINES
#include "CRI/c7.h"

/* The 32-bit swap, high byte first: GC/2.7's peephole merges it into retail's rlwinm and three
 * rlwimi in this order (the low byte first gives the same four in another order). */
static inline u32 SfhSwap32(u32 v) {
    return (v << 24) | ((v << 8) & 0xFF0000) | ((v >> 8) & 0xFF00) | (v >> 24);
}

static inline s16 SfhSwap16(s32 v) {
    return (s16)(u16)(((v << 8) & 0xFF00) | ((v >> 8) & 0xFF));
}

/* The same swap with the high byte cast to u8 (fn_80400810 keeps its srawi/clrlwi pair). */
static inline s16 SfhSwap16b(s32 v) {
    return (s16)(u16)(((v << 8) & 0xFF00) | (u8)(v >> 8));
}

s32 fn_804016A8(SfhInfo *sh, s32 *out) {
    SfhData *data;
    s32 d;
    u32 w;
    u32 r;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    w = data->f_80;
    r = SfhSwap32(w);
    d = (s32)w >> 2; /* dead: the stwbrx workaround (header) */
    w = (s32)w >> 1; /* dead */
    *out = r;
    return 1;
}

s32 fn_80401618(SfhInfo *sh, s32 *out) {
    SfhData *data;

    *out = -1;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    *out = data->f_84;
    return 1;
}

s32 fn_8040157C(SfhInfo *sh, s32 *out) {
    SfhData *data;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    *out = SfhSwap16(data->f_88);
    return 1;
}

s32 fn_804014E0(SfhInfo *sh, s32 *out) {
    SfhData *data;
    s32 d;
    u32 w;
    u32 r;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    w = data->f_8C;
    r = SfhSwap32(w);
    d = (s32)w >> 2; /* dead: the stwbrx workaround (header) */
    w = (s32)w >> 1; /* dead */
    *out = r;
    return 1;
}

s32 fn_80401454(SfhInfo *sh, s32 *out) {
    SfhData *data;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    *out = data->f_B0;
    return 1;
}

s32 fn_804013C8(SfhInfo *sh, s32 *out) {
    SfhData *data;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    *out = data->f_B1;
    return 1;
}

s32 fn_8040133C(SfhInfo *sh, s32 *out) {
    SfhData *data;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    *out = data->f_B2;
    return 1;
}

s32 fn_804012B0(SfhInfo *sh, s32 *out) {
    SfhData *data;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    *out = data->f_B3;
    return 1;
}

s32 fn_80401200(SfhInfo *sh, s32 *out) {
    SfhData *data;
    s32 d;
    u32 w;
    u32 r;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    if (sh->ver < 110) {
        return 0;
    }
    w = data->f_B4;
    r = SfhSwap32(w);
    d = (s32)w >> 2; /* dead: the stwbrx workaround (header) */
    w = (s32)w >> 1; /* dead */
    *out = r;
    return 1;
}

s32 fn_80401164(SfhInfo *sh, s32 *out) {
    SfhData *data;
    s32 d;
    u32 w;
    u32 r;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    w = data->f_B8;
    r = SfhSwap32(w);
    d = (s32)w >> 2; /* dead: the stwbrx workaround (header) */
    w = (s32)w >> 1; /* dead */
    *out = r;
    return 1;
}

s32 fn_804010C8(SfhInfo *sh, s32 *out) {
    SfhData *data;
    s32 d;
    u32 w;
    u32 r;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    w = data->f_BC;
    r = SfhSwap32(w);
    d = (s32)w >> 2; /* dead: the stwbrx workaround (header) */
    w = (s32)w >> 1; /* dead */
    *out = r;
    return 1;
}

s32 fn_8040102C(SfhInfo *sh, s32 *out) {
    SfhData *data;
    s32 d;
    u32 w;
    u32 r;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    w = data->f_C0;
    r = SfhSwap32(w);
    d = (s32)w >> 2; /* dead: the stwbrx workaround (header) */
    w = (s32)w >> 1; /* dead */
    *out = r;
    return 1;
}

s32 fn_80400EDC(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;

    *out = -1;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (SfhKind(id) != 0xC0) {
        return 0;
    }
    *out = e->u.v.f_19;
    return 1;
}

s32 fn_80400D7C(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;

    *out = 0;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (SfhKind(id) != 0xC0) {
        return 0;
    }
    if (e->u.v.f_19 != 1) {
        return 0;
    }
    *out = e->u.a.f_1A;
    return 1;
}

s32 fn_80400C30(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;

    *out = 0;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (SfhKind(id) != 0xC0) {
        return 0;
    }
    *out = e->u.a.f_1B;
    return 1;
}

s32 fn_80400AD4(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;
    s32 d;
    u32 w;
    u32 r;

    *out = 0;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (SfhKind(id) != 0xC0) {
        return 0;
    }
    w = e->u.a.f_1C;
    r = SfhSwap32(w);
    d = (s32)w >> 2; /* dead: the stwbrx workaround (header) */
    w = (s32)w >> 1; /* dead */
    *out = r;
    return 1;
}

s32 fn_80400984(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;

    *out = -1;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (SfhKind(id) != 0xE0) {
        return 0;
    }
    *out = e->u.v.f_19;
    return 1;
}

s32 fn_80400810(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;
    s32 v;

    *out = 0;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (SfhKind(id) != 0xE0) {
        return 0;
    }
    v = SfhSwap16b(e->u.v.f_1A);
    if (v == 0xFFFF) {
        v = 0;
    }
    *out = v;
    return 1;
}

s32 fn_8040067C(SfhInfo *sh, u8 id, s32 *w, s32 *h) {
    SfhEnt *e;

    *w = 0;
    *h = 0;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (SfhKind(id) != 0xE0) {
        return 0;
    }
    *w = e->u.v.f_1C;
    *w = (*w << 4) | ((e->u.v.f_1D >> 4) & 0xF);
    *w &= 0xFFF;
    *h = e->u.v.f_1D;
    *h = (*h << 8) | e->u.v.f_1E;
    *h &= 0xFFF;
    return 1;
}

s32 fn_804004C0(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;
    s32 v;

    *out = 0;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (SfhKind(id) != 0xE0) {
        return 0;
    }
    switch (e->u.v.f_1F) {
    case 1:
        v = 23976;
        break;
    case 2:
        v = 24000;
        break;
    case 3:
        v = 25000;
        break;
    case 4:
        v = 29970;
        break;
    case 5:
        v = 30000;
        break;
    case 6:
        v = 50000;
        break;
    case 7:
        v = 59940;
        break;
    case 8:
        v = 60000;
        break;
    default:
        v = 0;
        break;
    }
    *out = v;
    return 1;
}

s32 fn_80400338(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;

    *out = -1;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (!SfhIsVideo1(e, id)) {
        return 0;
    }
    *out = e->u.v.f_21;
    return 1;
}

s32 fn_804001B0(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;

    *out = -1;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (!SfhIsVideo1(e, id)) {
        return 0;
    }
    *out = e->u.v.f_22;
    return 1;
}

s32 fn_80400028(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;

    *out = 0;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (!SfhIsVideo1(e, id)) {
        return 0;
    }
    *out = e->u.v.f_23 & 1;
    return 1;
}

s32 fn_803FFEA0(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;

    *out = 0;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (!SfhIsVideo1(e, id)) {
        return 0;
    }
    *out = (e->u.v.f_23 >> 4) & 1;
    return 1;
}

s32 fn_803FFD1C(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;

    *out = 0;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (!SfhIsVideo1(e, id)) {
        return 0;
    }
    *out = e->u.v.f_24;
    return 1;
}

s32 fn_803FFB80(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;

    *out = -1;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (!SfhIsVideo1(e, id)) {
        return 0;
    }
    *out = e->u.v.f_25;
    if (*out > 0x3F) {
        *out = -1;
    }
    return 1;
}

s32 fn_803FF9E4(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;

    *out = -1;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (!SfhIsVideo1(e, id)) {
        return 0;
    }
    *out = e->u.v.f_26;
    if (*out > 0x3F) {
        *out = -1;
    }
    return 1;
}

s32 fn_803FF848(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;

    *out = -1;
    e = SfhFind(sh, id);
    if (e == NULL) {
        return 0;
    }
    if (!SfhIsVideo1(e, id)) {
        return 0;
    }
    if (sh->ver < 210) {
        return 0;
    }
    *out = e->u.v.f_27;
    return 1;
}
