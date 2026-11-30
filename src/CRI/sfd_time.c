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
 * and registers), and wave 45's converters. */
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

s32 lbl_805DD698;
s32 lbl_805DD69C;
s32 lbl_805DD6A0;
s64 lbl_805DD6A8;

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
        return lo;
    }
    return (v < hi) ? hi : 0x7FFFFFFF;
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

void fn_803FD660(void) {
    SfdHn **pp = lbl_805CABA8.hn;
    SfdHn *hn;
    s32 i;
    SfdTimeSrc src;
    s32 st;
    s32 t;
    s32 unit;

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
        src = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)];
        if (src == NULL) {
            src = fn_803FD330;
        }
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
    SfdLib *lib;
    s32 lim;
    s32 d;

    if (fn_803FC0D8(hn, 6) == 0) {
        return 0;
    }
    lim = fn_803FC0D8(hn, 0x33);
    if (lim == 0) {
        return 0;
    }
    lib = &lbl_805CABA8;
    if (fn_803FC0D8(hn, 0x47) == 1) {
        d = (hn->f_0FD8 - hn->f_1000) / lib->f_190[10];
    } else {
        d = (hn->time_acc - hn->f_1000) / hn->time_unit;
    }
    if (d > lim) {
        return 1;
    }
    return 0;
}

s32 fn_803FD578(SfdHn *hn) {
    if (HnTimeOver(hn)) {
        fn_803F1478(hn, 0xFF000222);
        return 1;
    }
    return 0;
}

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

s32 fn_803FD3B0(SfdHn *hn, s32 *t, s32 *unit) {
    *t = hn->f_0FBC;
    *unit = hn->f_0FC0;
    if (*unit == 1) {
        return 0;
    }
    if (*unit == hn->f_0E78) {
        *t += hn->f_0E74;
    } else {
        HnTimeAdd((SfdHnTime *)&hn->f_0E48, t, *unit);
    }
    return 0;
}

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
    if (run && hn->time_last != -5) {
        d = a - hn->time_last;
        if (d < 0) {
            d = hn->time_wrap + d + 1;
        }
        hn->time_acc += d;
    }
    hn->time_last = a;
    hn->time_unit = b;
    *t = hn->time_acc;
    *unit = hn->time_unit;
    return 0;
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

void fn_803FCDF4(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = rate * (tc->m * 60 + tc->h * 3600 + tc->s) + (tc->f + tc->f_18) * 1000 + tc->half * 500;
    *unit = rate;
}

void fn_803FCD90(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = tc->m * 1440000 + (tc->h * 86400000 + tc->s * 24000 + (tc->f + tc->f_18) * 1000 +
                            tc->half * 500);
    *unit = 24000;
    *unit = rate;
}

void fn_803FCD2C(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = tc->m * 1800000 + (tc->h * 108000000 + tc->s * 30000 + (tc->f + tc->f_18) * 1000 +
                            tc->half * 500);
    *unit = 30000;
    *unit = rate;
}

void fn_803FCCB4(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = tc->m * 3600000 + (tc->h * 216000000 + tc->s * 60000 + (tc->f + tc->f_18) * 1000 +
                            tc->half * 500);
    *unit = 60000;
    *unit = rate;
}

void fn_803FCC30(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = (tc->f + (tc->h * 86292 + (tc->m * 1438 + tc->m / 10 * 2 + tc->s * 24) + tc->f_18)) * 1000 +
         tc->half * 500;
    *unit = rate;
}

void fn_803FCBAC(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = (tc->f + (tc->h * 107892 + (tc->m * 1798 + tc->m / 10 * 2 + tc->s * 30) + tc->f_18)) * 1000 +
         tc->half * 500;
    *unit = rate;
}

void fn_803FCB28(s32 rate, SfdTc *tc, s32 *t, s32 *unit) {
    *t = (tc->f + (tc->h * 215892 + (tc->m * 3598 + tc->m / 10 * 2 + tc->s * 60) + tc->f_18)) * 1000 +
         tc->half * 500;
    *unit = rate;
}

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

void fn_803FCA38(SfdHn *hn, s32 kind) {
    s32 num;
    s32 rate;
    s32 n;
    s32 st;

    switch (kind) {
    case 2:
        HnRate(hn, &num, &rate);
        n = fn_80402344(lbl_805CABA8.f_190[10], num, rate);
        fn_803F1358(&st);
        hn->f_0FD8 += n;
        hn->f_0FFC += n;
        fn_803F1338(&st);
        n = fn_80402344(hn->time_unit, num, rate);
        fn_803F1358(&st);
        hn->time_acc += n;
        fn_803F1338(&st);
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

s32 fn_803FC224(SfdHn *hn, s32 n, s32 v) {
    s32 i;
    SfdHn *h;

    if (hn == NULL) {
        for (i = 0; i < 8; i++) {
            h = lbl_805CABA8.hn[i];
            if (fn_803F1378(h) == 0 && CondAllowed(h, n, v)) {
                h->flag[n] = v;
            }
        }
        lbl_805CABA8.cond[n] = v;
        return 0;
    }
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000112);
    }
    if (CondAllowed(hn, n, v)) {
        hn->flag[n] = v;
    }
    if (CondAllowed(hn, n, v)) {
        hn->flag2[n] = v;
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
        return 0;
    }
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000113);
    }
    *v = hn->flag[n];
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
