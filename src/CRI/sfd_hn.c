/* CRI Sofdec (SFD): handle creation, start/stop and the per-frame server, 0x803F90A8..0x803FB488
 * (wave 45, c7).  .text 0x803F90A8..0x803FB488, .rodata 0x80518770..0x80518908,
 * .data 0x80569CB0..0x80569CD0 (fn_803FB090's switch table), .bss 0x805DD688..0x805DD698.
 *
 * FILE BOUNDARIES.  The video handler file before this one (its handler table is the 14 entries
 * at 0x805186D0, its errors 0xFF000Fxx and 0x18x, its .bss 0x805CB5E8..0x805DD688) ends with the
 * helpers on its handle +0x1FC0 at 0x803F9064; this file starts with the public functions of
 * handle checks 0x131..0x144 (fn_803F90A8 is 0x144).  It ends with fn_803FB438, the
 * initialisation SFD's init calls (it checks the 0x5A5A5A5A guard word of the default creation
 * parameters at 0x80518770, also read by SFD's init, and clears 0x805DD688).  .rodata: those
 * parameters (named, first) and the float literal of fn_803F9FC4 (code order).  The four words
 * at 0x805DD688..0x805DD698 are used by fn_803F9654/fn_803FB438, fn_803F9FC4, the video handler
 * file (0x805DD690, fn_803F202C) and fn_803F9808: defined here in reverse address order, as
 * GC/2.7 writes .bss objects in reverse definition order.  Deferred inlining: definitions in
 * reverse address order (functions and .bss alike).  Built with cflags_cri_sfd.
 *
 * Status (wave 46): written were the small functions and fn_803F90A8 .. fn_803F9D5C except
 * fn_803F9808.  fn_803F917C is retail's out-of-line copy of an inline that fn_803F92FC also
 * expands (SfdHnSetPause): a non-static C `inline` is not emitted by GC/2.7, so the public
 * function wraps the static inline.  Scoped optimizer pragmas do nothing in this flag set
 * (deferred code generation takes the state at the end of the file).
 *
 * Wave 47 (agent c8): every function is written.  fn_803F9808, fn_803F9FC4, fn_803FA2C4,
 * fn_803FA444, fn_803FA700, fn_803FACE0, fn_803FB2F0 and fn_803FB344 match; fn_803FB090 is one
 * row off.  Shapes found: the per-state steps are inlines (SfdHnStepWait/Ready, SfdHnCanStart,
 * SfdHnStreamsReady, SfdHnBusy...); a switch case that only re-reads the state
 * (`n = hn->f_0048;`) is kept as a case of its own and gives retail's jump table (cases 0, 5, 6
 * of fn_803FB090) or compare tree (fn_803FA700's `case 6 / case 5 / case 4`), where an empty case
 * is merged into the default; the transfer entries are reached through a view of the handle with
 * the entry array as a member (SfdHnEnts), which forms (i * 0x74 + 0x1320) + hn as retail does;
 * the time-code words at +0x12E0 are copied as one 12-byte structure.  SfdHnRestart's tail
 * written with a goto took fn_803F9BF0 to one row (retail `beq; b +8` where GC/2.7 inverts to
 * `bne`) and fn_803F9D5C to registers only (the handle has 27 neighbours where 29 would colour
 * it r31 ahead of the library base).  Open: fn_803F917C, fn_803F92FC (the pause helper's own
 * zero, `li r0,0 ... mr r3,r0`, unchanged), fn_803F9BF0, fn_803F9D5C, fn_803FB090 (case 0's
 * table entry goes through a `b` to the join where retail points at the join).
 *
 * Wave 50 (agent C4): Matching, links.  fn_803F9BF0/fn_803F9D5C: the restart is written inside
 * SfdHnStop (its `if (r != 0) return r; return 0;` keeps retail's `beq; b` and `mr r3,r0`), and
 * fn_803F9D5C returns fn_803FDD98's result (CRI/mwsfcre.c tests it; r3 stays live across the
 * handle loop, which is why the loop uses r4/r5).  fn_803F917C is SfdHnSetPause written out as a
 * function of its own (not a wrapper of the inline): its r is then the return register and the
 * pause helper's result a value of its own (`li r0,0 ... mr r3,r0`); the helper keeps `return 0`
 * for the state test and `res = 0; if (r != 0) res = r;` after the call (fn_803F92FC).  fn_803FB090:
 * case 0 placed after case 4 (so its emptied block falls through into the join) and case 1 reading
 * the state again (`SfdHnStepWait(hn, hn->f_0048)`); with case 1 passing n, the state copy of
 * case 3 was coalesced first and n moved to a saved register.  The function order (fn_803F9FC4 /
 * fn_803FA2C4 and fn_803FA700..fn_803FB2F0) and the .bss order were also corrected, which
 * objdiff does not show. */
#include "CRI/c7.h"

extern s32 fn_803FD660(SfdHn *hn);
extern void fn_803FCA38(SfdHn *hn, s32 kind);
extern void fn_803FC460(SfdHn *hn, s32 v);
extern void fn_803EEEDC(SfdHn *hn, s32 v);
extern s32 fn_803EFBD8(SfdHn *hn, void *cprm);
extern s32 fn_803EF280(SfdHn *hn, s32 sj);
extern void fn_803EF290(SfdHn *hn, s32 sj, s32 v);
extern s64 fn_803FEA5C(void);
extern void fn_803F12BC(void *p);
extern void fn_803EFD90(SfdHn *hn);
extern s32 fn_803F9808(SfdHn *hn);
extern s32 fn_803F9118(SfdHn *hn);
typedef void (*SfdErrFn)(void *obj, s32 err);
extern s32 fn_803F13AC(SfdHn *hn, SfdErrFn fn, void *obj);
extern s32 fn_803FCFD0(SfdHn *hn, void *v);
extern s32 fn_803FCEF8(SfdHn *hn, SfdTimeFn fn, s32 wrap, s32 arg);
extern s32 fn_803FD064(SfdHn *hn, s32 v);
extern s32 fn_803F861C(SfdHn *hn, s32 *val, u32 size);
extern void fn_803F85A0(SfdHn *hn, s32 *val, s32 n);
extern s32 fn_803FBFD0(SfdHn *hn, SfdTimeInfo *ti);
extern s32 fn_803FB86C(SfdHn *hn, s32 v);
extern s32 fn_803FBA84(SfdHn *hn, s32 v);
extern s32 fn_803FB970(SfdHn *hn, s32 b, s32 c);
extern s32 fn_803FB7FC(SfdHn *hn, s32 v);
extern s32 fn_803FB720(SfdHn *hn, void *buf, s32 size);
s32 fn_803F90A8(SfdHn *hn, s32 v);
extern s64 fn_803FE96C(void);
extern s32 fn_803FD578(SfdHn *hn);
extern s32 fn_803FD3B0(SfdHn *hn, s32 *t, s32 *unit);
extern s32 fn_804021BC(s32 a, s32 b, s32 c, s32 d);
extern void fn_803F1358(s32 *state);
extern void fn_803F1338(s32 *state);
s32 fn_803FA444(SfdHn *hn);
s32 fn_803F917C(SfdHn *hn, s32 mode);
extern s32 fn_803EF3E4(SfdHn *hn, s32 i);
extern s32 fn_803EF478(SfdHn *hn, s32 i);
extern void fn_803FBFA0(SfdHn *hn, s32 a, s32 v);
extern s32 fn_80402510(void);
extern s32 fn_803EF168(SfdHn *hn, s32 i);
extern s32 fn_803FD398(SfdHn *hn, s32 *t, s32 *unit);
extern s32 fn_803FD044(s32 a, s32 b, s32 c, s32 d);
extern s32 fn_80402344(s32 a, s32 b, s32 c);
extern void fn_804022CC(void *dst, s32 val, s32 nwords);
extern void fn_803D35D4(void *dst, const void *src, s32 n);
extern void fn_803F1554(s32 *p);
extern void fn_803FE93C(SfdStat64 *st);
extern void fn_803F12D0(void *info);
extern void fn_803FD940(SfdHn *hn, void *blk);
extern s32 fn_803EFE5C(SfdHn *hn, void *ent, void *cprm);
extern s32 fn_803FE170(SfdHn *hn, SfdStm *stm, void *cprm, void *arg);
extern void fn_803FC02C(void *p);
extern void fn_803FBE08(SfdHn *hn);
extern void fn_803FE8A8(SfdStat64 *st, s64 dt);
s32 fn_803FACE0(SfdHn *hn);
s32 fn_803FA700(SfdHn *hn);
void fn_803FB090(SfdHn *hn);

/* The application's frame callback (fn_803F9654). */
typedef void (*SfdFrmFn)(SfdHn *hn, void *frm);

/* A handle event callback, stored as the value of condition 0x24 or 0x25. */
typedef void (*SfdEvtFn)(SfdHn *hn, s32 arg, s32 *cnt);

const s32 lbl_80518770[101] = {
    1, 1, 1, 1, 1, 1, 1, 0,
    0, 0, 0, 0, 1, 1, 0, 1,
    0, 1, -3, 1, -4, 1, 0, 3,
    0x1000, 0, 1, 60, 1, -1, -1, 0,
    0, 0, 0, 0, 0, 0, 1, 0,
    -30000, -14000, 0x1F40, 0xEA24, 0xFA0, 0xFA0, 41, 0,
    0, 0, 0, 5, 0, 5, 0x22291E0, 0,
    0, 0, 0x7FFFFFFF, 0, 0, 1, 10, 0x412B,
    0x30D40, -16683, -16683, 1, 0x104AC, 0x20958, 0x7D000, 1,
    1, 0, 0, 0, 0, 0, 0, 1,
    1, -1, -1, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0,
    0, 0x5A5A5A5A, 0, 0, 0,
};

s32 lbl_805DD694;
s32 lbl_805DD690;
s32 lbl_805DD68C;
SfdFrmFn lbl_805DD688;

/* Pause or resume the streams (fn_803F917C's three cases). */
static inline s32 SfdHnPause(SfdHn *hn, s32 k) {
    s32 r;
    s32 res;

    if (hn->f_004C != 3 && hn->f_004C != 4) {
        return 0;
    }
    fn_803FCA38(hn, k);
    r = fn_803FDD44(hn, 7, 8, k, 0);
    res = 0;
    if (r != 0) {
        res = r;
    }
    return res;
}

/* The first frame request of a handle (fn_803F9588, fn_803F9654). */
static inline s32 SfdHnSetPause(SfdHn *hn, s32 mode) {
    s32 r = 0;

    switch (mode) {
    case 2:
        if (hn->f_0048 == 4) {
            r = SfdHnPause(hn, 2);
        }
        break;
    case 1:
        if (hn->f_0054++ == 0) {
            r = SfdHnPause(hn, 1);
        }
        break;
    case 0:
        if (--hn->f_0054 == 0) {
            r = SfdHnPause(hn, 0);
        }
        break;
    }
    return r;
}

static inline s32 SfdHnStart(SfdHn *hn) {
    if (hn->f_0058 == 0) {
        hn->f_0058 = 1;
        return 0;
    }
    if (hn->f_0058 == 1) {
        return 0;
    }
    return fn_803F1478(hn, 0xFF000207);
}

static inline s32 SfdHnHalt(SfdHn *hn) {
    s32 r;

    if (hn->f_0048 == 4) {
        r = fn_803FDD44(hn, 7, 7, 0, 0);
        if (r != 0) {
            return r;
        }
    }
    hn->f_0048 = 1;
    hn->f_004C = 1;
    return 0;
}

static inline s32 SfdHnStop(SfdHn *hn) {
    s32 r;

    if (hn->f_0048 == 1) {
        return 0;
    }
    r = SfdHnHalt(hn);
    if (r != 0) {
        return r;
    }
    hn->f_004C = 0;
    hn->f_0048 = 0;
    lbl_805CABA8.f_190[27] = 1;
    r = fn_803F9808(hn);
    lbl_805CABA8.f_190[27] = 0;
    if (r != 0) {
        return r;
    }
    return 0;
}

void fn_803FB438(void) {
    if (lbl_80518770[96] != 0x5A5A5A5A) {
        fn_803F1478(NULL, 0xFF000201);
    }
    lbl_805DD688 = 0;
}

s32 fn_803FB418(SfdHn *hn) {
    return fn_803FD660(hn);
}

s32 fn_803FB3F0(SfdHn *hn) {
    if ((u32)(hn->f_0048 - 1) > 3) {
        return 1;
    }
    return hn->f_0044 == 0;
}

/* fn_803FB3F0 written out. */
static inline s32 SfdHnIdle(SfdHn *hn) {
    if ((u32)(hn->f_0048 - 1) > 3) {
        return 1;
    }
    if (hn->f_0044 != 0) {
        return 0;
    }
    return 1;
}

/* Nonzero when every live handle is idle. */
s32 fn_803FB344(void) {
    SfdHn **pp = lbl_805CABA8.hn;
    s32 i;
    SfdHn *hn;

    for (i = 0; i < 8; i++, pp++) {
        hn = *pp;
        if (fn_803F1378(hn) == 0 && SfdHnIdle(hn) == 0) {
            return 0;
        }
    }
    return 1;
}

/* Whether the start condition of the streams is met (condition 0x19 picks how the two
 * streams' states combine). */
static inline s32 SfdHnStreamsReady(SfdHn *hn) {
    s32 a;
    s32 b;
    s32 r;

    if (hn->flag[6] == 0 && hn->flag[5] == 0) {
        r = 1;
    } else {
        r = 0;
        a = fn_803FDD04(hn, 6);
        b = fn_803FDD04(hn, 7);
        switch (fn_803FC0D8(hn, 0x19)) {
        case 1:
            r = b;
            break;
        case 2:
            r = a;
            break;
        case 3:
            r = b | a;
            break;
        case 0:
            r = b & a;
            break;
        }
    }
    return r;
}

static inline s32 SfdHnCanStart(SfdHn *hn) {
    if (hn->flag[14] == 0) {
        return 1;
    }
    if (hn->flag[5] == 0) {
        return 1;
    }
    if (hn->f_0FE0 != 0) {
        return 1;
    }
    if (hn->f_0FFC >= hn->flag[45]) {
        return 1;
    }
    if (SfdHnStreamsReady(hn)) {
        return 1;
    }
    return 0;
}

/* A transfer entry of the handle (three of 0x74 bytes from +0x1310, sfd_sj.c) as read here. */
typedef struct SfdHnSjVt {
    s32 (*fn[16])(void *sj, s32 a);
} SfdHnSjVt;

typedef struct SfdHnSj {
    SfdHnSjVt *vt;
} SfdHnSj;

/* The creation record of an entry's buffer (entry +0x10). */
typedef struct SfdHnEntCprm {
    s32 x00;
    SfdHnSj *sj;            /* 0x04 */
    void *buf;              /* 0x08 */
    s32 size;               /* 0x0C */
} SfdHnEntCprm;

typedef struct SfdHnEnt {
    u8 pad_00[0x10];
    SfdHnEntCprm cprm;      /* 0x10 */
    u8 pad_20[0x74 - 0x20];
} SfdHnEnt;

/* The handle seen through its transfer entries. */
typedef struct SfdHnEnts {
    u8 pad_0000[0x1310];
    SfdHnEnt ent[3];        /* 0x1310 */
} SfdHnEnts;

/* Nonzero while a stream still has data to give. */
static inline s32 SfdHnBusy(SfdHn *hn) {
    s32 i;

    if (fn_803FC0D8(hn, 5) != 0 && fn_803FDD04(hn, 6) != 0) {
        return 1;
    }
    if (fn_803FC0D8(hn, 6) != 0 && fn_803FDD04(hn, 7) != 0) {
        return 1;
    }
    for (i = 0; i < 8; i++) {
        if (fn_803EF280(hn, i) != 0) {
            return 1;
        }
    }
    return 0;
}

/* Nonzero when the audio buffer is filled enough. */
static inline s32 SfdHnAudioFull(SfdHn *hn) {
    SfdHnEntCprm *c = &((SfdHnEnts *)hn)->ent[hn->stm[2].sj].cprm;
    s32 n = c->sj->vt->fn[9](c->sj, 1);

    if (n >= c->size * 80 / 100 || n >= fn_803FC0D8(hn, 0x46)) {
        return 1;
    }
    return 0;
}

/* Nonzero when the end time of conditions 20/21 has been reached. */
static inline s32 SfdHnEndReached(SfdHn *hn) {
    s32 end = hn->flag[20];
    s32 unit = hn->flag[21];
    s32 t;
    s32 u;

    if (end == -4) {
        return 0;
    }
    fn_803FD398(hn, &t, &u);
    if (t < 0) {
        return 0;
    }
    if (fn_804021BC(t, u, end, unit) != 0) {
        return 0;
    }
    return 1;
}

static inline s32 SfdHnLate(SfdHn *hn) {
    if (hn->f_0048 != 4 || hn->f_0050 == 1 || hn->f_0970 == 1) {
        return 0;
    }
    if (fn_803FD578(hn) != 0) {
        return 1;
    }
    return 0;
}

static inline s32 SfdHnTimeUp(SfdHn *hn) {
    s32 t;
    s32 u;

    if (hn->f_0048 != 4 || hn->f_0050 == 1 || hn->f_0970 == 1) {
        return 0;
    }
    if (fn_803FD3B0(hn, &t, &u) != 0) {
        return 0;
    }
    if (t < 0) {
        return 0;
    }
    if (fn_803FD044(fn_803FC0D8(hn, 0x36), 1000, t, u) != 0) {
        return 1;
    }
    return 0;
}

/* Stops at the end and records the playback statistics. */
static inline s32 SfdHnFinish(SfdHn *hn) {
    s32 r;
    s64 d;

    r = SfdHnHalt(hn);
    if (r != 0) {
        return r;
    }
    hn->f_004C = 6;
    hn->t_3628 = fn_803FEA5C();
    hn->t_3630 = fn_803FE96C();
    hn->f_3638 = hn->f_0968;
    d = hn->t_3628 - hn->t_3620;
    if (d != 0) {
        hn->f_363C = (f32)(hn->f_3638 * hn->t_3630) / (f32)d;
    }
    return 0;
}

/* Whether a skip in progress may end. */
static inline s32 SfdHnSkipDone(SfdHn *hn) {
    SfdHnEntCprm *c;
    s32 t;
    s32 u;
    s32 d;
    s32 b;

    if (SfdHnBusy(hn)) {
        return 1;
    }
    if (fn_803FC0D8(hn, 5) == 1 && SfdHnAudioFull(hn)) {
        return 1;
    }
    if (fn_803FC0D8(hn, 6) == 1) {
        c = &((SfdHnEnts *)hn)->ent[hn->stm[3].sj].cprm;
        if (c->sj->vt->fn[9](c->sj, 1) >= c->size * 80 / 100) {
            return 1;
        }
    }
    fn_803FD398(hn, &t, &u);
    d = hn->f_0FB4;
    b = hn->f_0FB8;
    d -= fn_80402344(fn_803FC0D8(hn, 0x45), b, 1000000);
    if (fn_803FD044(t, u, d, b) != 0) {
        return 1;
    }
    return 0;
}

/* Nonzero when stream slot s is done or its condition c is off. */
static inline s32 SfdHnStmDone(SfdHn *hn, s32 c, s32 s) {
    s32 x;

    if (fn_803FC0D8(hn, c) == 0) {
        return 1;
    }
    x = fn_803FDD24(hn, s);
    return x | fn_803FDD04(hn, s);
}

static inline s32 SfdHnStmsDone(SfdHn *hn) {
    s32 a = SfdHnStmDone(hn, 5, 6);
    s32 v = SfdHnStmDone(hn, 6, 7);

    if (a == 0 || v == 0) {
        return 0;
    }
    return 1;
}

/* Clears the transfer flag of entry i once its data are used up. */
static inline void SfdHnEntDone(SfdHn *hn, s32 *flag, s32 i) {
    if (*flag == 1 && fn_803EF3E4(hn, i) == 0 && fn_803EF478(hn, i) == 0) {
        *flag = 0;
    }
}

/* State 1: waiting for the streams to be prepared. */
static inline s32 SfdHnStepWait(SfdHn *hn, s32 st) {
    switch (hn->f_004C) {
    case 2:
    case 3:
    case 4:
    case 6:
        return 2;
    }
    return st;
}

/* State 3: prepared, waiting for the start condition. */
static inline s32 SfdHnStepReady(SfdHn *hn, s32 st) {
    s32 n = st;

    switch (hn->f_004C) {
    case 2:
        n = 2;
        break;
    case 3:
        n = 3;
        break;
    case 4:
    case 6:
        if (SfdHnCanStart(hn)) {
            fn_803FDD44(hn, 7, 6, 0, 0);
            n = 4;
        }
        break;
    }
    return n;
}

s32 fn_803FB2F0(SfdHn *hn) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000138);
    }
    fn_803FB090(hn);
    return 0;
}

/* The per-frame server of one handle: steps its state (+0x48) and times the step. */
void fn_803FB090(SfdHn *hn) {
    s32 st = hn->f_0048;
    s64 t0;
    s32 n;

    if ((u32)(st - 1) > 3) {
        return;
    }
    if (hn->f_0044 == 0) {
        return;
    }
    hn->f_0044 = 0;
    t0 = fn_803FEA5C();
    if ((u32)(st - 2) <= 1 || st == 4) {
        fn_803FDD98(hn, 2);
        fn_803FBE08(hn);
    }
    n = hn->f_0048;
    switch (n) {
    case 1:
        n = SfdHnStepWait(hn, hn->f_0048);
        break;
    case 2:
        n = fn_803FACE0(hn);
        break;
    case 3:
        n = SfdHnStepReady(hn, n);
        break;
    case 4:
        n = fn_803FA700(hn);
        break;
    case 0:
        n = hn->f_0048;
        break;
    case 5:
        n = hn->f_0048;
        break;
    case 6:
        n = hn->f_0048;
        break;
    default:
        n = hn->f_0048;
        break;
    }
    hn->f_0048 = n;
    fn_803FE8A8(&hn->st5, fn_803FEA5C() - t0);
}

/* State 2: the streams are being prepared. */
s32 fn_803FACE0(SfdHn *hn) {
    s32 sub;
    s32 st;
    s32 m;
    s32 r;

    st = hn->f_0048;
    sub = hn->f_004C;

    if (!SfdHnStmsDone(hn)) {
        return st;
    }
    SfdHnEntDone(hn, &hn->flag[5], 1);
    SfdHnEntDone(hn, &hn->flag[6], 2);
    fn_803FBFA0(hn, hn->flag[5], hn->flag[6]);
    if (hn->flag[6] == 0 && hn->flag[15] == 2) {
        fn_803FC178(hn, 0xF, 1);
    }
    if (hn->flag[5] == 0 && hn->flag[15] == 1) {
        fn_803FC178(hn, 0xF, 2);
    }
    m = 0;
    if (hn->flag[6] == 1) {
        m |= 1;
    }
    if (hn->flag[5] == 1) {
        m |= 2;
    }
    switch (m) {
    case 1:
        r = 1;
        break;
    case 2:
        r = 2;
        break;
    case 3:
        r = fn_803FC0D8(hn, 0x19);
        if (r == 0 && (fn_80402510() != 0 || fn_803FC0D8(hn, 0x48) == 0)) {
            r = 3;
        }
        break;
    default:
        r = 3;
        break;
    }
    fn_803FC178(hn, 0x19, r);
    switch (sub) {
    case 2:
        st = 2;
        break;
    case 3:
        st = 3;
        break;
    case 4:
    case 6:
        if (SfdHnCanStart(hn)) {
            fn_803FDD44(hn, 7, 6, 0, 0);
            st = 4;
        } else {
            st = 3;
        }
        break;
    }
    return st;
}

/* State 4: playing. */
s32 fn_803FA700(SfdHn *hn) {
    s32 r;
    s32 lock[2];
    s32 st;

    if (SfdHnEndReached(hn) || SfdHnStreamsReady(hn) || SfdHnLate(hn) || SfdHnTimeUp(hn)) {
        r = SfdHnFinish(hn);
    } else {
        r = 0;
    }
    if (r != 0) {
        return hn->f_0048;
    }
    fn_803F1358(lock);
    r = 0;
    if (hn->f_0970 == 0) {
        if (fn_803FA444(hn) != 0) {
            hn->f_0970 = 1;
            hn->f_0974++;
            r = fn_803F917C(hn, 1);
        }
    } else if (SfdHnSkipDone(hn)) {
        hn->f_0970 = 0;
        r = fn_803F917C(hn, 0);
    }
    fn_803F1338(lock);
    if (r != 0) {
        return hn->f_0048;
    }
    st = hn->f_0048;
    switch (hn->f_004C) {
    case 6:
        st = 6;
        break;
    case 5:
        st = hn->f_0048;
        break;
    case 4:
        break;
    }
    return st;
}

/* Whether the playback may skip ahead (condition 0x43). */
s32 fn_803FA444(SfdHn *hn) {
    s32 t;
    s32 unit;
    s32 d;
    s32 b;

    if (fn_803FC0D8(hn, 0x43) == 0) {
        return 0;
    }
    if (fn_803FC0D8(hn, 0xF) == 0) {
        return 0;
    }
    if (hn->f_0050 != 0) {
        return 0;
    }
    if (hn->f_0048 != 4) {
        return 0;
    }
    if (SfdHnBusy(hn)) {
        return 0;
    }
    if (fn_803FC0D8(hn, 5) == 1 && hn->f_0978 == 0) {
        return 0;
    }
    if (fn_803FC0D8(hn, 6) == 1 && fn_803EF168(hn, 2) > 0) {
        return 0;
    }
    if (fn_803FDCE8(hn, 1) != 0 && fn_803EF168(hn, 0) > 0) {
        return 0;
    }
    if (fn_803FC0D8(hn, 5) == 1 && SfdHnAudioFull(hn)) {
        return 0;
    }
    fn_803FD398(hn, &t, &unit);
    d = hn->f_0FB4;
    b = hn->f_0FB8;
    d -= fn_80402344(fn_803FC0D8(hn, 0x44), b, 1000000);
    if (t <= 0 || d <= 0) {
        return 0;
    }
    return fn_803FD044(t, unit, d, b) == 0;
}

/* The creation parameters of a handle (copied whole to the start of the handle). */
typedef struct SfdHnCprm {
    void *x00;
    u32 buf;                /* 0x04: aligned to 32 bytes on creation */
    s32 x08[13];
    u8 *work;               /* 0x3C: the handle's work area */
    u32 size;               /* 0x40: its size */
} SfdHnCprm;

SfdHn *fn_803F9FC4(SfdHnCprm *cprm, void *arg);

/* Checks the creation parameters. */
static inline s32 SfdHnCprmCheck(SfdHnCprm *cprm) {
    if (cprm->buf == 0) {
        return fn_803F1478(NULL, 0xFF000204);
    }
    if (cprm->size < 0x3660) {
        return fn_803F1478(NULL, 0xFF000205);
    }
    return 0;
}

static inline s32 SfdHnFreeSlot(SfdHn **pp) {
    s32 i;

    for (i = 0; i < 8; i++) {
        if (pp[i] == NULL) {
            return i;
        }
    }
    return -1;
}

/* Creates a handle in a free slot of the library. */
SfdHn *fn_803FA2C4(SfdHnCprm *cprm, void *arg) {
    SfdHn **pp = lbl_805CABA8.hn;
    s32 i;

    if (SfdHnCprmCheck(cprm) != 0) {
        return NULL;
    }
    i = SfdHnFreeSlot(pp);
    if (i == -1) {
        fn_803F1478(NULL, 0xFF000206);
        return NULL;
    }
    return pp[i] = fn_803F9FC4(cprm, arg);
}

/* Sets up a handle in the work area of the parameters. */
SfdHn *fn_803F9FC4(SfdHnCprm *cprm, void *arg) {
    u32 size;
    u32 nw;
    SfdHn *hn;
    s32 i;
    SfdStat64 *st;
    u8 *work;

    work = cprm->work;
    size = cprm->size;
    nw = size >> 2;
    if (work == NULL) {
        return NULL;
    }
    if ((s32)size <= 0 || size > 0x6CC0) {
        return NULL;
    }
    if (lbl_805DD68C != 0 && lbl_805DD68C != (s32)size) {
        return NULL;
    }
    lbl_805DD68C = size;
    fn_804022CC(work, 0, nw);
    hn = (SfdHn *)(((u32)work + 31) & ~31);
    hn->f_004C = 0;
    hn->f_0048 = 0;
    cprm->buf = (cprm->buf + 31) & ~31;
    *(SfdHnCprm *)hn = *cprm;
    hn->f_0044 = 1;
    hn->f_0050 = 0;
    hn->f_0054 = 0;
    hn->f_0058 = 0;
    hn->f_005C = 0;
    fn_803F12D0(hn->f_0078);
    fn_804022CC(hn->f_090C, 0, 0x10);
    hn->f_090C[0] = 0;
    hn->f_090C[1] = 0;
    hn->f_090C[2] = 0;
    hn->f_090C[3] = 0;
    hn->f_090C[4] = 0;
    hn->f_0920 = 0;
    hn->f_0924[0] = 0;
    hn->f_0924[1] = 1;
    hn->f_0924[2] = 0;
    hn->f_0924[3] = -1;
    hn->f_0924[4] = -1;
    hn->f_0938 = -1;
    fn_804022CC(&hn->f_0950, 0, 0x2A);
    hn->f_0950 = 0;
    hn->f_0954 = 0;
    hn->f_0958 = 0;
    hn->f_095C = 0;
    hn->f_0960 = 0;
    hn->f_0968 = 0;
    hn->f_096C = 0;
    hn->f_0970 = 0;
    hn->f_0974 = 0;
    hn->f_0978 = 0;
    hn->f_097C = 0;
    hn->f_0980 = 0;
    hn->f_0988[0] = 0;
    hn->f_0988[1] = 0;
    hn->f_0988[2] = 0;
    hn->f_0988[3] = 0;
    hn->f_0988[4] = 0;
    hn->f_0988[5] = 0;
    hn->f_0988[6] = 0;
    hn->f_0988[7] = 0;
    hn->f_0988[8] = 0;
    hn->f_0988[9] = 0;
    hn->f_0988[10] = 0;
    hn->f_0988[11] = 0;
    fn_804022CC(hn->st, 0, 0x38);
    for (i = 0, st = hn->st; i < 5; i++, st++) {
        fn_803FE93C(st);
    }
    fn_803FE93C(&hn->st5);
    hn->t_3620 = 0;
    hn->t_3628 = 0;
    hn->t_3630 = 0;
    hn->f_3638 = 0;
    hn->f_363C = 0.0f;
    fn_803F1554(&hn->f_09F8);
    fn_803D35D4(hn->flag, lbl_805CABA8.cond, sizeof(lbl_805CABA8.cond));
    fn_803D35D4(hn->flag2, lbl_805CABA8.cond, sizeof(lbl_805CABA8.cond));
    fn_803FD940(hn, (u8 *)hn + 0xD30);
    if (fn_803EFE5C(hn, hn->f_1310, cprm) != 0) {
        return NULL;
    }
    fn_803FE170(hn, hn->stm, cprm, arg);
    fn_803FC02C(&hn->tinfo);
    if (fn_803FDD98(hn, 3) != 0) {
        return NULL;
    }
    hn->f_004C = 1;
    hn->f_0048 = 1;
    return hn;
}

void fn_803F9F50(SfdHn *hn, s32 n, s32 arg) {
    s32 *cnt = &hn->f_0950;
    SfdEvtFn fn;

    hn->f_0950 += n;
    fn = (SfdEvtFn)fn_803FC0D8(hn, 0x24);
    if (fn != NULL) {
        fn(hn, arg, cnt);
    }
}

void fn_803F9EDC(SfdHn *hn, s32 n, s32 arg) {
    s32 *cnt = &hn->f_0950;
    SfdEvtFn fn;

    hn->f_0954 += n;
    fn = (SfdEvtFn)fn_803FC0D8(hn, 0x25);
    if (fn != NULL) {
        fn(hn, arg, cnt);
    }
}

s32 fn_803F9D5C(SfdHn *hn) {
    s32 i;
    SfdHn **pp;
    s32 r;

    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000131);
    }
    SfdHnStop(hn);
    fn_803F12BC(hn->f_0078);
    fn_803EFD90(hn);
    hn->f_0048 = 0;
    hn->f_004C = 0;
    r = fn_803FDD98(hn, 4);
    pp = lbl_805CABA8.hn;
    for (i = 0; i < 8; i++, pp++) {
        if (*pp == hn) {
            *pp = NULL;
        }
    }
    return r;
}

s32 fn_803F9CE0(SfdHn *hn) {
    s32 r;

    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000132);
    }
    if (fn_803FC0D8(hn, 0x2F) == 1) {
        r = fn_803F9118(hn);
    } else {
        hn->f_004C = 4;
        r = 0;
    }
    hn->f_0044 = 1;
    return r;
}

s32 fn_803F9BF0(SfdHn *hn) {
    s32 r;

    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000133);
    }
    r = SfdHnStop(hn);
    hn->f_0044 = 1;
    return r;
}

s32 fn_803F9BE0(void) {
    return lbl_805CABA8.f_190[27];
}

/* The synchronisation values of the streams (stream request 9 / 10, checks 0x134/0x135). */
static inline s32 SfdHnGetSync(SfdHn *hn, s32 *sync) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000134);
    }
    return fn_803FDD44(hn, 0, 9, (s32)sync, 0);
}

static inline s32 SfdHnSetSync(SfdHn *hn, s32 a, s32 b) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000135);
    }
    return fn_803FDD44(hn, 0, 10, a, b);
}

/* fn_803F977C written out. */
static inline s32 SfdHnFeed(SfdHn *hn) {
    s32 sj;

    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000135);
    }
    sj = hn->stm[0].f_14;
    if (fn_803EF280(hn, sj) == 1) {
        return 0;
    }
    fn_803EF290(hn, sj, 1);
    hn->f_0044 = 1;
    return 0;
}

/* The three words at handle +0x12E0 (a time code the application gets back). */
typedef struct SfdHnTc {
    u32 a;
    s32 b;
    s32 c;
} SfdHnTc;

typedef void (*SfdHnTcFn)(SfdHnTc *tc);

/* Re-creates a handle in place, keeping its settings (fn_803F9D5C's restart). */
s32 fn_803F9808(SfdHn *hn) {
    s32 sync[7];
    s32 save[16];
    SfdHnCprm cprm;
    s32 flags[100];
    SfdHnTc tc;
    s32 seek;
    s32 pos;
    s32 n;
    s32 r;
    SfdErrFn errfn;
    void *errobj;
    void *d40;
    SfdTimeFn tfn;
    s32 twrap;
    s32 targ;
    void *d48;
    s32 rate;
    SfdTimeInfo *ti;
    s32 x21;
    s32 x20;
    s32 x19;
    s32 x18;
    s32 x17;
    void *qbuf;
    s32 qsize;

    pos = 0;
    cprm = *(SfdHnCprm *)hn;
    seek = hn->flag[8];
    if (seek != 0) {
        SfdHnGetSync(hn, sync);
        pos = sync[5];
    }
    fn_803F12BC(hn->f_0078);
    fn_803EFD90(hn);
    errobj = (void *)hn->f_09FC;
    errfn = (SfdErrFn)hn->f_09F8;
    d40 = hn->f_0D40;
    tfn = hn->time_fn;
    twrap = hn->time_wrap;
    targ = hn->time_arg;
    d48 = (void *)hn->f_0D48;
    rate = hn->f_0FDC;
    tc = *(SfdHnTc *)hn->f_12E0;
    ti = hn->tinfo;
    if (ti != NULL) {
        x21 = ti->f_DD0;
        x20 = ti->f_DC4;
        x19 = ti->f_DC8;
        x18 = ti->f_DCC;
        x17 = ti->f_DD4;
    } else {
        x17 = 0;
        x18 = 0;
        x19 = 0;
        x20 = 0;
        x21 = 0;
    }
    qbuf = *(void **)((u8 *)hn + 0x13BC);
    qsize = *(s32 *)((u8 *)hn + 0x13C0) << 4;
    n = fn_803F861C(hn, save, sizeof(save));
    hn->f_0048 = 0;
    hn->f_004C = 0;
    r = fn_803FDD98(hn, 4);
    if (r != 0) {
        return r;
    }
    fn_803D35D4(flags, hn->flag2, sizeof(flags));
    hn = fn_803F9FC4(&cprm, NULL);
    if (hn == NULL) {
        return fn_803F1478(NULL, 0xFF000202);
    }
    fn_803D35D4(hn->flag, flags, sizeof(flags));
    fn_803D35D4(hn->flag2, flags, sizeof(flags));
    fn_803F85A0(hn, save, n);
    if (seek != 0) {
        r = SfdHnGetSync(hn, sync);
        if (r != 0) {
            return r;
        }
        r = SfdHnSetSync(hn, pos, sync[5]);
        if (r != 0) {
            return r;
        }
        SfdHnFeed(hn);
    }
    if (errfn != NULL) {
        fn_803F13AC(hn, errfn, errobj);
    }
    if (d40 != NULL) {
        fn_803FCFD0(hn, d40);
    }
    if (tfn != NULL) {
        fn_803FCEF8(hn, tfn, twrap, targ);
    }
    if (d48 != NULL) {
        fn_803FD064(hn, (s32)d48);
    }
    if (rate != 1000) {
        fn_803F90A8(hn, rate);
    }
    if (tc.a != 0) {
        *(SfdHnTc *)hn->f_12E0 = tc;
        if ((SfdHnTcFn)lbl_805DD694 != NULL) {
            ((SfdHnTcFn)lbl_805DD694)(&tc);
        }
    }
    if (ti != NULL) {
        fn_803FBFD0(hn, ti);
        fn_803FB86C(hn, x21);
        fn_803FBA84(hn, x20);
        fn_803FB970(hn, x19, x18);
        fn_803FB7FC(hn, x17);
    }
    if (qbuf != NULL) {
        fn_803FB720(hn, qbuf, qsize);
    }
    return 0;
}

s32 fn_803F977C(SfdHn *hn) {
    s32 sj;

    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000135);
    }
    sj = hn->stm[0].f_14;
    if (fn_803EF280(hn, sj) == 1) {
        return 0;
    }
    fn_803EF290(hn, sj, 1);
    hn->f_0044 = 1;
    return 0;
}

s32 fn_803F9654(SfdHn *hn, void **frm) {
    s32 r;

    *frm = NULL;
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000136);
    }
    r = SfdHnStart(hn);
    if (r != 0) {
        return r;
    }
    r = fn_803FDD44(hn, 6, 11, (s32)frm, 0);
    if (*frm != NULL && hn->f_0968 == hn->f_096C) {
        if (hn->f_0968 == 0) {
            hn->t_3620 = fn_803FEA5C();
        }
        hn->f_0968++;
    }
    if (lbl_805DD688 != NULL) {
        lbl_805DD688(hn, *frm);
    }
    return r;
}

s32 fn_803F9588(SfdHn *hn, s32 frm) {
    s32 r;

    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000137);
    }
    r = SfdHnStart(hn);
    if (r != 0) {
        return r;
    }
    if (hn->f_096C < hn->f_0968) {
        hn->f_096C++;
    }
    return fn_803FDD44(hn, 6, 12, frm, 0);
}

s32 fn_803F9528(SfdHn *hn, void *cprm) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000139);
    }
    return fn_803EFBD8(hn, cprm);
}

s32 fn_803F94D8(SfdHn *hn) {
    if (fn_803F1378(hn) != 0) {
        fn_803F1478(NULL, 0xFF000141);
        return 0;
    }
    return hn->f_0050;
}

s32 fn_803F92FC(SfdHn *hn, s32 on) {
    s32 mode;
    s32 prev;
    s32 r;

    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000142);
    }
    prev = hn->f_0050;
    if (on == 0) {
        if (prev == 0) {
            return 0;
        }
        mode = 0;
    } else if (prev == 0) {
        mode = 1;
    } else {
        mode = 2;
    }
    hn->f_0050 = on;
    r = SfdHnSetPause(hn, mode);
    hn->f_0044 = 1;
    return r;
}

s32 fn_803F917C(SfdHn *hn, s32 mode) {
    s32 r = 0;

    switch (mode) {
    case 2:
        if (hn->f_0048 == 4) {
            r = SfdHnPause(hn, 2);
        }
        break;
    case 1:
        if (hn->f_0054++ == 0) {
            r = SfdHnPause(hn, 1);
        }
        break;
    case 0:
        if (--hn->f_0054 == 0) {
            r = SfdHnPause(hn, 0);
        }
        break;
    }
    return r;
}

s32 fn_803F9128(SfdHn *hn) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000143);
    }
    hn->f_004C = 3;
    return 0;
}

s32 fn_803F9118(SfdHn *hn) {
    hn->f_004C = 3;
    return 0;
}

s32 fn_803F90A8(SfdHn *hn, s32 v) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000144);
    }
    fn_803FC460(hn, v);
    fn_803EEEDC(hn, v);
    return 0;
}
