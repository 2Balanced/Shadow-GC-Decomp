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
 * Status: written so far are fn_803FC04C .. fn_803FC468, fn_803FC970 .. fn_803FD104. */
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
