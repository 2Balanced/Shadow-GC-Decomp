/* CRI Sofdec (SFD): handle conditions, frame rates and the playback time, 0x803FC04C..0x803FDCD0
 * (wave 45, c7).  .text 0x803FC04C..0x803FDCD0, .rodata 0x80518908..0x80518988,
 * .bss 0x805DD698..0x805DD6B0.
 *
 * Public functions with the handle checks 0x111..0x11B and 0x123..0x129 (conditions get/set,
 * frame rate, time callback), the internal errors 0x221/0x222, the frame-rate table at 0x80518908
 * (also read by the video handler file), the table of timecode converters at 0x8051892C (one per
 * rate, fn_803FCB28 .. fn_803FCDF4) and the time functions to fn_803FD940 (the last user of the
 * file's literals: 10000.0f and the int-to-float constant before -1.0f).  The named tables come
 * first in .rodata and the literals follow in code order, as deferred inlining emits them; the
 * functions are defined in reverse address order.  Built with cflags_cri_sfd.
 *
 * Status (wave 46): written are fn_803FC04C .. fn_803FC468 and fn_803FC970 .. fn_803FD904;
 * fn_803FC4F0, fn_803FC728 and fn_803FD940 (the time-source table set-up, 912 bytes) are not.  The
 * .bss words are defined here in address order.  Open rows: fn_803FD830 (retail branches round
 * the 0x7FFFFFFF return where GC/2.7 makes a conditional return), fn_803FD3B0 (retail reaches the
 * conversion at +0xE48 through its own base register), fn_803FD578 and fn_803FD660 (load order
 * and registers), and wave 45's converters.
 *
 * Wave 47 (agent c8): fn_803FD940 (the timing block's set-up: the time-source table through the
 * handle, then the block passed beside it; the six time-code records are cleared through an
 * inline copy of fn_803FD904, the fourth first) matches.  fn_803FC4F0 and fn_803FC728 are
 * written: fn_803FC4F0 has the body itself (its first test returns directly) and fn_803FC728
 * expands the same body as an inline (its locals declared in the reverse order, as GC/2.7
 * colours an inline's locals); both are a few rows off (retail reloads +0xFFC for the time
 * callback's argument; fn_803FC728 also colours the inline's unit parameter ahead of the rate and
 * base).  The handle fields +0xFE0..+0xFF8 they use are spelled out in CRI/c7.h.  A stand-in that
 * the linker drops (SfdTimeStandInToFloat) puts the int-to-float constant ahead of 10000.0f in
 * .rodata, as retail has it.
 *
 * Wave 52 (agent C4): fn_803FD660 38 -> 2 rows: i declared ahead of hn (colsim: hn numbered
 * below i) and the three stack words declared unit, t, st (retail's frame has st lowest). Left:
 * the default time source's address is built in r0 and copied into r12 where retail builds it in
 * r12 (casts, a conditional, a block local, void * and s32 spellings of the pointer leave it;
 * probes/CRI_sfd_time_W52C4.py).
 *
 * Wave 53 (agent C5): the timecode converters are written through two rate-parameter inlines:
 * TcConvK (the plain rates: m * 60 * r first, so the compiler adds it last) matches
 * fn_803FCD90, fn_803FCD2C, fn_803FCCB4 and fn_803FCDF4; TcConvD (drop frame) brings
 * fn_803FCC30/fn_803FCBAC/fn_803FCB28 from 28 to 15 rows (the half-frame term's register and the
 * sum's association; full term-order and bracketing sweeps reach 12 at best).  fn_803FC0E8 (one
 * return 0 after an if/else-if chain), fn_803FD830 (v assigned in an if/else-if chain) and
 * fn_803FCA38 (an empty case 1, the two interrupt-guarded updates as inlines with their own state
 * word) match.  fn_803FD578 is 2 rows (dividend and divisor chosen in the if, one divw), fn_803FD104
 * 3 rows (no return at the end, the wrap as d + (wrap + 1); retail reloads time_last).
 * probes/CRI_sfd_time_W53C5*.py.
 *
 * Wave 54 (agent C5): fn_803FD660 (time source through inline SfdTimeGetSrc), fn_803FD104 (a
 * volatile read of time_last for retail's reload) and fn_803FC224 (the all-handles loop as
 * inline SfdCondSetAll) match; fn_803FC728 11 -> 7 rows (volatile f_0FFC read in HnFrameDue).
 * Open: the drop-frame converters (15 rows each), fn_803FD3B0 (8: hn+0xE48 folded into hn),
 * fn_803FC4F0 (2: retail reloads f_0FFC for the call), fn_803FC728 (7: unit/base r10/r12 swap).
 * probes/CRI_sfd_time_W54C5*.py.
 *
 * Wave 55 (agent C5): Matching, the file links (43/43).  GC/2.7 flattens a sum and rebuilds it
 * as first + (((second + third) + ...)), so the drop-frame converters keep the hours-to-seconds
 * sum in a named local under opt_propagation off (one operand of the outer sum) and read the two
 * frame fields into locals declared after it (their loads numbered above the minutes' common
 * subexpression).  fn_803FD3B0: the 0xE48 offset as a kept local, so hn + 0xE48 reaches code
 * generation as a sum and is not folded into the loads.  fn_803FC728: rate and base as the
 * caller's locals written through pointers by HnFrameDue.  fn_803FC4F0: the call's argument read
 * into a block local under opt_propagation off beside the volatile test, so the reload goes
 * through r0 while unit stays in r5.  The .bss words are defined in reverse address order
 * (deferred code generation writes them reversed).  probes/CRI_sfd_time_W55C5*.py. */
#include "CRI/c7.h"

extern s32 fn_80402344(s32 a, s32 b, s32 c);
extern s32 fn_804021BC(s32 a, s32 b, s32 c, s32 d);
extern void fn_803F1338(s32 *state);    /* restores the interrupt state */
extern void fn_803F1358(s32 *state);    /* disables interrupts, saving the state */

/* A timecode (hours at +8 .. frames at +0x14) as the converters read it. */
typedef struct SfdTc {
    s32 f_00;
    s32 f_04;
    s32 h;
    s32 m;
    s32 s;
    s32 f;
    s32 f_18;
    s16 f_1C;
    s16 half;
} SfdTc;

typedef void (*SfdTcConv)(s32 rate, SfdTc *tc, s32 *t, s32 *unit);

/* A time source of the handle (+0xD30 table, chosen by condition 0xF). */
typedef s32 (*SfdTimeSrc)(SfdHn *hn, s32 *t, s32 *unit);

s32 fn_803FD330(SfdHn *hn, s32 *t, s32 *unit);
s32 fn_803FD2C0(SfdHn *hn, s32 *t, s32 *unit);
s32 fn_803FD268(SfdHn *hn, s32 *t, s32 *unit);
s32 fn_803FD104(SfdHn *hn, s32 *t, s32 *unit);

/* A timing record of the audio side (fn_803FD448 .. fn_803FD4D0, called from sfd_adx.c). */
typedef struct SfdTmObj {
    u8 pad_000[0x110];
    s32 f_110;
    s32 f_114;
    s32 f_118;
    u8 pad_11C[0x20];
    s32 f_13C;
    s32 f_140;
    s32 f_144;
    s32 f_148;
    u8 pad_14C[0xC];
    s64 f_158;
} SfdTmObj;

/* Frame-interval statistics (fn_803FD830, fn_803FD868, called from sfd_mpv.c). */
typedef struct SfdIvl {
    u8 pad_000[0x294];
    s32 last;
    s32 avg;
    s32 max;
    s32 min;
} SfdIvl;

/* A timecode record as fn_803FD904 clears it (sfd_mpv.c). */
typedef struct SfdTcRec {
    s32 w[8];
    s16 h0;
    s16 h1;
    s32 rate;
    s32 one;
} SfdTcRec;

/* The time conversion of the handle at +0xE48 (fn_803FD3B0). */
typedef struct SfdHnTime {
    s32 on;
    u8 pad_04[0x20];
    s32 num;
    s32 den;
} SfdHnTime;

/* Defined in reverse address order: deferred code generation writes .bss objects in reverse
 * definition order. */
s64 lbl_805DD6A8;
s32 lbl_805DD6A0;
s32 lbl_805DD69C;
s32 lbl_805DD698;

const s32 lbl_80518908[9] = {1, 23976, 24000, 25000, 29970, 30000, 50000, 59940, 60000};

extern const SfdTcConv lbl_8051892C[9][2];

/* fn_803FD0C0 written out: nonzero when the handle is playing. */
static inline s32 HnPlaying(SfdHn *hn, s32 *t, s32 *unit) {
    s32 st = hn->f_0048;

    if (st != 4 && st != -4 && st != 6 && st != -6) {
        *t = -1;
        *unit = 1;
        return 0;
    }
    return 1;
}

/* The timing block of the handle at +0xD30 as fn_803FD940 sets it up (the time-source table
 * of its first 0x18 bytes is written through the handle). */
typedef struct SfdTmTc {
    s32 w[8];
    s16 h0;
    s16 h1;
} SfdTmTc;

typedef struct SfdTmBlk {
    u8 pad_000[0x18];
    SfdTmTc tc;             /* 0x18 */
    SfdTcRec rec[6];        /* 0x3C */
    s32 x144;
    s32 x148;
    s32 x14c;
    s64 x150;
    s64 x158;
    s32 x160;
    s32 x164;
    s32 x168;
    s32 a[32];              /* 0x16C */
    s32 x1ec;
    s32 x1f0;
    s32 x1f4;
    s32 x1f8;
    s32 b[32];              /* 0x1FC */
    s32 x27c;
    s32 x280;
    s32 x284;
    s32 x288;
    s32 x28c;
    s32 x290;
    s32 last;               /* 0x294: the frame-interval statistics of fn_803FD868 */
    s32 avg;
    s32 max;
    s32 min;
    s32 x2a4;
    s32 x2a8;
    s32 x2ac;
    s32 x2b0;
    s32 x2b4;
    s32 x2b8;
    s32 x2bc;
    f32 x2c0;
    s32 x2c4;
    f32 x2c8;
    s32 x2cc;
    s32 x2d0;
    s32 x2d4;
    s32 x2d8;
    s32 x2dc;
    s32 x2e0;
    s32 x2e4;
    s32 x2e8;
    u8 pad_2EC[0x5B0 - 0x2EC];
    s32 x5b0;
    s32 x5b4;
    s32 x5b8;
} SfdTmBlk;

/* fn_803FD904 written out. */
static inline void TcRecClear(SfdTcRec *tc, s32 rate) {
    tc->w[0] = 0;
    tc->w[1] = 0;
    tc->w[2] = 0;
    tc->w[3] = 0;
    tc->w[4] = 0;
    tc->w[5] = 0;
    tc->w[6] = 0;
    tc->w[7] = 0;
    tc->h0 = 0;
    tc->h1 = 0;
    tc->rate = rate;
    tc->one = 1;
}

void fn_803FD940(SfdHn *hn, SfdTmBlk *b) {
    s32 i;

    hn->f_0D30[0] = (s32)fn_803FD330;
    hn->f_0D30[1] = (s32)fn_803FD2C0;
    hn->f_0D30[2] = 0;
    hn->f_0D30[3] = (s32)fn_803FD268;
    hn->f_0D40 = NULL;
    *(SfdTimeSrc *)((u8 *)hn + 0xD44) = fn_803FD104;
    b->tc.w[0] = 0;
    b->tc.w[1] = 0;
    b->tc.w[2] = 0;
    b->tc.w[3] = 0;
    b->tc.w[4] = 0;
    b->tc.w[5] = 0;
    b->tc.w[6] = 0;
    b->tc.w[7] = 0;
    b->tc.h0 = 0;
    b->tc.h1 = 0;
    TcRecClear(&b->rec[3], 0);
    TcRecClear(&b->rec[0], 0x7FFFFFFF);
    TcRecClear(&b->rec[1], -1);
    TcRecClear(&b->rec[2], -1);
    TcRecClear(&b->rec[4], -1);
    TcRecClear(&b->rec[5], 0x7FFFFFFF);
    b->x144 = 0;
    b->x148 = 0;
    b->x150 = -1;
    b->x158 = -1;
    b->x160 = 0;
    b->x164 = 0;
    b->x168 = 0;
    for (i = 0; i < 32; i++) {
        b->a[i] = 0;
    }
    b->x1ec = 1;
    b->x1f0 = 0;
    b->x1f4 = 0;
    b->x1f8 = 0;
    for (i = 0; i < 32; i++) {
        b->b[i] = 0;
    }
    b->x27c = -5;
    b->x280 = 1;
    b->x284 = -5;
    b->x288 = 1;
    b->x28c = -1;
    b->x290 = 1;
    b->last = -5;
    b->avg = 0x7FFFFFFF;
    b->max = 0;
    b->min = 0x7FFFFFFF;
    b->x2a4 = 0;
    b->x2a8 = 0;
    b->x2ac = 1000;
    b->x2b0 = 0;
    b->x2b4 = 0;
    b->x2b8 = 1;
    b->x2bc = 100;
    b->x2c0 = -1.0f;
    b->x2c4 = 0;
    b->x2c8 = -1.0f;
    b->x2cc = -1;
    b->x2d0 = b->x2a8;
    b->x2d4 = 0;
    b->x2d8 = -5;
    b->x2dc = 0;
    b->x2e0 = 1;
    b->x2e4 = -1;
    b->x2e8 = 0;
    b->x5b0 = 0;
    b->x5b4 = 0;
    b->x5b8 = 0;
}

void fn_803FD904(SfdTcRec *tc, s32 rate) {
    tc->w[0] = 0;
    tc->w[1] = 0;
    tc->w[2] = 0;
    tc->w[3] = 0;
    tc->w[4] = 0;
    tc->w[5] = 0;
    tc->w[6] = 0;
    tc->w[7] = 0;
    tc->h0 = 0;
    tc->h1 = 0;
    tc->rate = rate;
    tc->one = 1;
}

void fn_803FD868(SfdIvl *iv, s32 v) {
    s32 d;
    s32 q;

    if (iv->last == -5) {
        iv->last = v;
        return;
    }
    d = v - iv->last;
    if (d == 0) {
        return;
    }
    iv->last = v;
    iv->max = (iv->max > d) ? iv->max : d;
    iv->min = (iv->min < d) ? iv->min : d;
    if (iv->avg == 0x7FFFFFFF) {
        iv->avg = d;
        return;
    }
    if (iv->avg <= d) {
        iv->avg = d;
        return;
    }
    q = (iv->avg - d) / 8;
    if (q != 0) {
        iv->avg -= q;
        return;
    }
    iv->avg = d;
}

s32 fn_803FD830(SfdIvl *iv, s32 v) {
    s32 lo = iv->last + iv->avg;
    s32 hi = iv->last + iv->max;

    if (v < lo) {
        v = lo;
    } else if (v < hi) {
        v = hi;
    } else {
        return 0x7FFFFFFF;
    }
    return v;
}

static inline s32 HnRunning(SfdHn *hn) {
    if (hn->f_0048 != 4) {
        return 0;
    }
    if (hn->f_0050 != 0) {
        return 0;
    }
    if (hn->f_0970 != 0) {
        return 0;
    }
    return 1;
}

static inline s32 HnFrameCount(SfdHn *hn) {
    if (hn->f_0FFC == -1) {
        return 0;
    }
    if (hn->f_004C != 4) {
        return 0;
    }
    return 1;
}

static inline SfdTimeSrc SfdTimeGetSrc(SfdHn *hn) {
    SfdTimeSrc s = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)];
    if (s == NULL) {
        s = fn_803FD330;
    }
    return s;
}

void fn_803FD660(void) {
    SfdHn **pp = lbl_805CABA8.hn;
    s32 i;
    SfdHn *hn;
    SfdTimeSrc src;
    s32 unit;
    s32 t;
    s32 st;

    lbl_805CABA8.f_190[8]++;
    for (i = 0; i < 8; i++, pp++) {
        hn = *pp;
        if (fn_803F1378(hn) == -1) {
            continue;
        }
        if (HnRunning(hn)) {
            hn->f_0FD8 += hn->f_0FDC;
        }
        if (HnFrameCount(hn)) {
            hn->f_0FFC += hn->f_0FDC;
        }
        if (fn_803FC0D8(hn, 0x47) != 1) {
            continue;
        }
        fn_803F1358(&st);
        src = SfdTimeGetSrc(hn);
        src(hn, &t, &unit);
        fn_803F1338(&st);
        if (hn->f_0FBC != t || hn->f_0FC0 != unit) {
            if (fn_803FC0D8(hn, 0x47) == 1) {
                hn->f_1000 = hn->f_0FD8;
            } else {
                hn->f_1000 = hn->time_acc;
            }
            hn->f_0FBC = t;
            hn->f_0FC0 = unit;
        }
        hn->f_0044 = 1;
    }
}

static inline s32 HnTimeOver(SfdHn *hn) {
    s32 b;
    SfdLib *lib;
    s32 lim;
    s32 d;
    s32 u;

    if (fn_803FC0D8(hn, 6) == 0) {
        return 0;
    }
    lim = fn_803FC0D8(hn, 0x33);
    if (lim == 0) {
        return 0;
    }
    lib = &lbl_805CABA8;
    if (fn_803FC0D8(hn, 0x47) == 1) {
        d = hn->f_0FD8 - hn->f_1000;
        u = lib->f_190[10];
    } else {
        d = hn->time_acc;
        b = hn->f_1000;
        d -= b;
        u = hn->time_unit;
    }
    d /= u;
    if (d > lim) {
        return 1;
    }
    return 0;
}

#pragma opt_propagation off
s32 fn_803FD578(SfdHn *hn) {
    if (HnTimeOver(hn)) {
        fn_803F1478(hn, 0xFF000222);
        return 1;
    }
    return 0;
}
#pragma opt_propagation reset

s32 fn_803FD4D0(SfdTmObj *o, s32 unit) {
    s64 v = o->f_158;
    s32 r;

    if (v < 0) {
        return -1;
    }
    r = v * unit / 90000;
    lbl_805DD6A8 = v;
    lbl_805DD6A0 = r;
    return r;
}

s32 fn_803FD454(SfdTmObj *o, s32 unit, s32 *mode) {
    s32 a;
    s32 c;
    s32 r;

    *mode = o->f_118;
    if (*mode != 0) {
        a = o->f_13C;
        c = o->f_140;
    } else if (o->f_110 >= 0) {
        a = o->f_110;
        c = o->f_114;
    } else {
        return -1;
    }
    r = fn_80402344(a, unit, c);
    lbl_805DD69C = a;
    lbl_805DD698 = r;
    return r;
}

void fn_803FD448(SfdTmObj *o, s32 a, s32 b) {
    o->f_144 = a;
    o->f_148 = b;
}

static inline void HnTimeAdd(SfdHnTime *tm, s32 *t, s32 unit) {
    if (tm->on != 0) {
        *t += fn_80402344(tm->num, unit, tm->den);
    }
}

#pragma opt_propagation off
/* The offset is a local kept by opt_propagation off: the sum reaches code generation as an add,
 * so hn + 0xE48 stays in a register of its own as retail has it (a constant offset is folded
 * into every load). */
s32 fn_803FD3B0(SfdHn *hn, s32 *t, s32 *unit) {
    s32 off = 0xE48;
    SfdHnTime *tm = (SfdHnTime *)((u8 *)hn + off);

    *t = hn->f_0FBC;
    *unit = hn->f_0FC0;
    if (*unit == 1) {
        return 0;
    }
    if (*unit == hn->f_0E78) {
        *t += hn->f_0E74;
    } else {
        HnTimeAdd(tm, t, *unit);
    }
    return 0;
}
#pragma opt_propagation reset

s32 fn_803FD398(SfdHn *hn, s32 *t, s32 *unit) {
    *t = hn->f_0FBC;
    *unit = hn->f_0FC0;
    return 0;
}

s32 fn_803FD330(SfdHn *hn, s32 *t, s32 *unit) {
    if (!HnPlaying(hn, t, unit)) {
        return 0;
    }
    *t = -2;
    *unit = 1;
    return 0;
}

s32 fn_803FD2C0(SfdHn *hn, s32 *t, s32 *unit) {
    if (!HnPlaying(hn, t, unit)) {
        return 0;
    }
    *t = hn->f_0FD8;
    *unit = lbl_805CABA8.f_190[10];
    return 0;
}

s32 fn_803FD268(SfdHn *hn, s32 *t, s32 *unit) {
    if (!HnPlaying(hn, t, unit)) {
        return 0;
    }
    return 0;
}

s32 fn_803FD104(SfdHn *hn, s32 *t, s32 *unit) {
    s32 a;
    s32 b;
    s32 run;
    s32 d;

    if (!HnPlaying(hn, t, unit)) {
        return 0;
    }
    if (hn->time_fn == NULL) {
        *t = -2;
        *unit = 1;
        return 0;
    }
    hn->time_fn(hn->time_arg, &a, &b);
    if (hn->f_0048 != 4) {
        run = 0;
    } else if (hn->f_0050 != 0) {
        run = 0;
    } else if (hn->f_0970 != 0) {
        run = 0;
    } else {
        run = 1;
    }
    /* time_last is re-read for the subtraction: the test reads it as volatile */
    if (run && *(volatile s32 *)&hn->time_last != -5) {
        d = a - hn->time_last;
        if (d < 0) {
            d = d + (hn->time_wrap + 1);
        }
        hn->time_acc += d;
    }
    hn->time_last = a;
    hn->time_unit = b;
    *t = hn->time_acc;
    *unit = hn->time_unit;
}

s32 fn_803FD0C0(SfdHn *hn, s32 *t, s32 *unit) {
    s32 st = hn->f_0048;

    if (st != 4 && st != -4 && st != 6 && st != -6) {
        *t = -1;
        *unit = 1;
        return 0;
    }
    return 1;
}

s32 fn_803FD064(SfdHn *hn, s32 v) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000124);
    }
    hn->f_0D48 = v;
    return 0;
}

s32 fn_803FD044(s32 a, s32 b, s32 c, s32 d) {
    return fn_804021BC(a, b, c, d);
}

s32 fn_803FCFD0(SfdHn *hn, void *v) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000123);
    }
    hn->f_0D40 = v;
    if (v != NULL) {
        fn_803FC178(hn, 15, 4);
    }
    return 0;
}

s32 fn_803FCEF8(SfdHn *hn, SfdTimeFn fn, s32 wrap, s32 arg) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000129);
    }
    if (fn != NULL) {
        hn->time_fn = fn;
        hn->time_wrap = wrap;
        hn->time_arg = arg;
        fn_803FC178(hn, 15, 5);
        fn_803FC178(hn, 71, 0);
    } else {
        fn_803FC178(hn, 71, 1);
        fn_803FC178(hn, 15, 1);
        hn->time_arg = arg;
        hn->time_wrap = wrap;
        hn->time_fn = NULL;
    }
    return 0;
}

void fn_803FCEE8(SfdHn *hn, s32 v, s32 i) {
    hn->f_0D30[i] = v;
}

void fn_803FCE40(s32 *sel, s32 *t, s32 *unit) {
    s32 rate = lbl_80518908[sel[0]];
    SfdTcConv conv = lbl_8051892C[sel[0]][sel[1]];

    if (conv == NULL) {
        fn_803F1478(NULL, 0xFF000221);
        *t = 0;
        *unit = 1;
        return;
    }
    conv(rate, (SfdTc *)sel, t, unit);
}

static inline void TcConvK(s32 r, SfdTc *tc, s32 *t, s32 *unit) {
    *t = tc->m * 60 * r + tc->h * 3600 * r + tc->s * r + (tc->f + tc->f_18) * 1000 + tc->half * 500;
    *unit = r;
}

void fn_803FCDF4(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    TcConvK(rate, tc, t, unit);
}

void fn_803FCD90(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    TcConvK(24000, tc, t, unit);
    *unit = rate;
}

void fn_803FCD2C(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    TcConvK(30000, tc, t, unit);
    *unit = rate;
}

void fn_803FCCB4(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    TcConvK(60000, tc, t, unit);
    *unit = rate;
}

/* The drop-frame count of the timecode, then the time in 1/1000 frames.  fr is a named local kept
 * by opt_propagation off (the converters below): GC/2.7 flattens and rebuilds a sum, and only a
 * kept local leaves the hours-to-seconds sum as one operand of the outer sum.  ff and g number the
 * two frame-field loads above the minutes' common subexpression, as retail colours them. */
static inline void TcConvD(s32 r, SfdTc *tc, s32 *t) {
    s32 fr;
    s32 ff;
    s32 g;

    fr = tc->h * (3600 * r - 108) + tc->m * (60 * r - 2) + tc->m / 10 * 2 + tc->s * r;
    ff = tc->f;
    g = tc->f_18;
    fr = ff + fr + g;
    *t = fr * 1000 + tc->half * 500;
}

#pragma opt_propagation off
void fn_803FCC30(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    TcConvD(24, tc, t);
    *unit = rate;
}

void fn_803FCBAC(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    TcConvD(30, tc, t);
    *unit = rate;
}

void fn_803FCB28(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    TcConvD(60, tc, t);
    *unit = rate;
}
#pragma opt_propagation reset

/* [rate][drop frame]: the converter for each entry of lbl_80518908. */
const SfdTcConv lbl_8051892C[9][2] = {
    {NULL, NULL},
    {fn_803FCD90, fn_803FCC30},
    {fn_803FCDF4, fn_803FCDF4},
    {fn_803FCDF4, fn_803FCDF4},
    {fn_803FCD2C, fn_803FCBAC},
    {fn_803FCDF4, fn_803FCDF4},
    {fn_803FCDF4, fn_803FCDF4},
    {fn_803FCCB4, fn_803FCB28},
    {fn_803FCDF4, fn_803FCDF4},
};

/* fn_803FC9F8 written out. */
static inline void HnRate(SfdHn *hn, s32 *num, s32 *rate) {
    s32 i = hn->f_0920;

    if (i == 0) {
        *num = 0;
        *rate = 29970;
    } else {
        *num = 1000;
        *rate = lbl_80518908[i];
    }
}

static inline void HnAddPlay(SfdHn *hn, s32 n) {
    s32 st;

    fn_803F1358(&st);
    hn->f_0FD8 += n;
    hn->f_0FFC += n;
    fn_803F1338(&st);
}

static inline void HnAddTime(SfdHn *hn, s32 n) {
    s32 st;

    fn_803F1358(&st);
    hn->time_acc += n;
    fn_803F1338(&st);
}

void fn_803FCA38(SfdHn *hn, s32 kind) {
    s32 num;
    s32 rate;
    s32 n;

    switch (kind) {
    case 1:
        break;
    case 2:
        HnRate(hn, &num, &rate);
        n = fn_80402344(lbl_805CABA8.f_190[10], num, rate);
        HnAddPlay(hn, n);
        n = fn_80402344(hn->time_unit, num, rate);
        HnAddTime(hn, n);
        break;
    }
}

void fn_803FC9F8(SfdHn *hn, s32 *num, s32 *rate) {
    s32 i = hn->f_0920;

    if (i == 0) {
        *num = 0;
        *rate = 29970;
    } else {
        *num = 1000;
        *rate = lbl_80518908[i];
    }
}

s32 fn_803FC970(SfdHn *hn, s32 *rate) {
    *rate = -1;
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF00011B);
    }
    if (hn->f_0920 == 0) {
        return 0;
    }
    *rate = lbl_80518908[hn->f_0920];
    return 0;
}

/* Whether a frame stamped t (in 1/unit seconds) is due: by the time-source callback when the
 * rate is 1, else against the playback time in 1/10000 s with the tolerance of condition 46.  The
 * shared body of fn_803FC728 and fn_803FC4F0.  The base time and the rate are the caller's locals
 * written through pointers, so that they are numbered as caller locals below the expansion's
 * (fn_803FC728's unit and rate registers). */
static inline s32 HnFrameDue(SfdHn *hn, s32 t, s32 unit, s32 *pbase, s32 *prate) {
    f32 tol;
    f32 fn;
    f32 ft;
    s32 cnt;
    s32 lim;
    s32 res;
    s32 k;
    SfdLib *lib;

    if (hn->flag[14] != 0) {
        return 1;
    }
    lib = &lbl_805CABA8;
    *prate = hn->f_0FC0;
    k = hn->flag[44];
    *pbase = hn->f_0FBC;
    if (*prate == 1) {
        if (*pbase == -2) {
            res = 1;
        } else if (*(volatile s32 *)&hn->f_0FFC < 0) {
            hn->f_0FFC = 0;
            res = 1;
        } else if (fn_804021BC(t, unit, hn->f_0FFC, lib->f_190[10]) != 0) {
            res = 1;
        } else {
            res = 0;
        }
    } else {
        *pbase += *prate * k / lib->f_190[10];
        ft = 10000.0f * t / unit;
        fn = 10000.0f * *pbase / *prate;
        if (hn->flag[15] != 1) {
            tol = hn->flag[46];
            if (fn + tol < ft) {
                res = 0;
            } else if (fn - tol >= ft) {
                res = 1;
                if (hn->f_0FF8 != ft && hn->f_0FF0 != ft) {
                    hn->f_0FF0 = ft;
                    hn->f_0FEC++;
                }
            } else {
                cnt = hn->f_0FEC;
                lim = 0;
                if (lib->f_190[10] == 59940 && hn->f_0920 <= 2 && hn->f_0FDC == 1000) {
                    lim = 1;
                }
                if (cnt <= (lim != 0)) {
                    res = hn->f_0FF4;
                } else if (fn < ft) {
                    res = 0;
                } else {
                    res = 1;
                }
                hn->f_0FEC = 0;
                hn->f_0FF4 = res;
                hn->f_0FF8 = ft;
            }
        } else if (ft <= fn) {
            res = 1;
        } else {
            res = 0;
        }
    }
    return res;
}

typedef struct SfdTimeFrm {
    u8 pad_00[0x14];
    s32 t;
    s32 unit;
} SfdTimeFrm;

s32 fn_803FC728(SfdHn *hn, SfdTimeFrm *frm) {
    s32 rate;
    s32 base;

    if (frm == NULL) {
        return 0;
    }
    return HnFrameDue(hn, frm->t, frm->unit, &base, &rate);
}

/* The test reads f_0FFC as volatile and the call's argument is read again into c, kept by
 * opt_propagation off: retail reloads it into r0 and copies it into r5 after unit has moved. */
#pragma opt_propagation off
s32 fn_803FC4F0(SfdHn *hn, s32 t, s32 unit) {
    SfdLib *lib;
    s32 rate;
    s32 k;
    s32 base;
    s32 res;
    s32 lim;
    s32 cnt;
    f32 ft;
    f32 fn;
    f32 tol;

    if (hn->flag[14] != 0) {
        return 1;
    }
    lib = &lbl_805CABA8;
    rate = hn->f_0FC0;
    k = hn->flag[44];
    base = hn->f_0FBC;
    if (rate == 1) {
        if (base == -2) {
            res = 1;
        } else if (*(volatile s32 *)&hn->f_0FFC < 0) {
            hn->f_0FFC = 0;
            res = 1;
        } else {
            s32 c = hn->f_0FFC;
            if (fn_804021BC(t, unit, c, lib->f_190[10]) != 0) {
                res = 1;
            } else {
                res = 0;
            }
        }
    } else {
        base += rate * k / lib->f_190[10];
        ft = 10000.0f * t / unit;
        fn = 10000.0f * base / rate;
        if (hn->flag[15] != 1) {
            tol = hn->flag[46];
            if (fn + tol < ft) {
                res = 0;
            } else if (fn - tol >= ft) {
                res = 1;
                if (hn->f_0FF8 != ft && hn->f_0FF0 != ft) {
                    hn->f_0FF0 = ft;
                    hn->f_0FEC++;
                }
            } else {
                cnt = hn->f_0FEC;
                lim = 0;
                if (lib->f_190[10] == 59940 && hn->f_0920 <= 2 && hn->f_0FDC == 1000) {
                    lim = 1;
                }
                if (cnt <= (lim != 0)) {
                    res = hn->f_0FF4;
                } else if (fn < ft) {
                    res = 0;
                } else {
                    res = 1;
                }
                hn->f_0FEC = 0;
                hn->f_0FF4 = res;
                hn->f_0FF8 = ft;
            }
        } else if (ft <= fn) {
            res = 1;
        } else {
            res = 0;
        }
    }
    return res;
}
#pragma opt_propagation reset

/* Stand-in, not linked: retail's .rodata has the int-to-float constant ahead of fn_803FC4F0's
 * 10000.0f, so a function generated before it (defined after it) converted an integer to a
 * float; the game does not link that function.  This one only reproduces the conversion and
 * is dropped by the linker. */
f32 SfdTimeStandInToFloat(s32 v) {
    return v;
}

s32 fn_803FC468(SfdHn *hn) {
    s32 t = hn->f_0FAC;
    s32 u = hn->f_0FB0;

    if (hn->f_0950 == 0) {
        return 1;
    }
    if (t == -5) {
        return 0;
    }
    t += u * 2000 / 59940;
    return fn_804021BC(t, u, hn->f_0FBC, hn->f_0FC0) != 0;
}

void fn_803FC460(SfdHn *hn, s32 v) {
    hn->f_0FDC = v;
}

s32 fn_803FC458(SfdHn *hn) {
    return hn->f_0FDC;
}

s32 fn_803FC410(SfdHn *hn) {
    if (fn_803F1378(hn) != 0) {
        fn_803F1478(NULL, 0xFF000111);
    }
    return hn->f_0048;
}

/* Whether a condition may take a value: conditions 5 and 6 can only be switched on when the
 * handle has stream slot 2 or 3 (written out in fn_803FC178 and fn_803FC224). */
static inline s32 CondAllowed(SfdHn *hn, s32 n, s32 v) {
    if (n == 6 && v == 1 && fn_803FDCE8(hn, 3) == 0) {
        return 0;
    }
    if (n == 5 && v == 1 && fn_803FDCE8(hn, 2) == 0) {
        return 0;
    }
    return 1;
}

/* The loop over the eight handles (an inline: its counter, cursor and handle are numbered above
 * the condition offset n * 4, which then takes r28 as in retail). */
static inline void SfdCondSetAll(s32 n, s32 v) {
    SfdHn **pp;
    s32 i;
    SfdHn *h;
    pp = lbl_805CABA8.hn;
    for (i = 0; i < 8; i++, pp++) {
        h = *pp;
        if (fn_803F1378(h) == 0 && CondAllowed(h, n, v)) {
            h->flag[n] = v;
        }
    }
}

s32 fn_803FC224(SfdHn *hn, s32 n, s32 v) {
    if (hn == NULL) {
        SfdCondSetAll(n, v);
        lbl_805CABA8.cond[n] = v;
    } else {
        if (fn_803F1378(hn) != 0) {
            return fn_803F1478(NULL, 0xFF000112);
        }
        if (CondAllowed(hn, n, v)) {
            hn->flag[n] = v;
        }
        if (CondAllowed(hn, n, v)) {
            hn->flag2[n] = v;
        }
    }
    return 0;
}

void fn_803FC178(SfdHn *hn, s32 n, s32 v) {
    if (CondAllowed(hn, n, v)) {
        hn->flag[n] = v;
    }
}

s32 fn_803FC0E8(SfdHn *hn, s32 n, s32 *v) {
    if (hn == NULL) {
        *v = lbl_805CABA8.cond[n];
    } else if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000113);
    } else {
        *v = hn->flag[n];
    }
    return 0;
}

s32 fn_803FC0D8(SfdHn *hn, s32 n) {
    return hn->flag[n];
}

s32 fn_803FC04C(SfdHn *hn, s32 idx, s32 *v) {
    s32 *p;

    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000117);
    }
    p = hn->stm[idx].p08;
    if (p == NULL) {
        *v = 0;
    } else {
        *v = *p;
    }
    return 0;
}
