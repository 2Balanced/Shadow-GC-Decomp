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
 * file (0x805DD690, fn_803F202C) and fn_803F9808: defined here in that order.  Deferred inlining:
 * definitions in reverse address order.  Built with cflags_cri_sfd.
 *
 * Status (wave 46): written are the small functions and fn_803F90A8 .. fn_803F9D5C except
 * fn_803F9808 (handle re-creation, 246 instructions); fn_803F9FC4 (creation), fn_803FA2C4,
 * fn_803FA444, fn_803FA700, fn_803FACE0, fn_803FB090 (the server and its switch), fn_803FB2F0 and
 * fn_803FB344 are not.  fn_803F917C is retail's out-of-line copy of an inline that fn_803F92FC
 * also expands (SfdHnSetPause): a non-static C `inline` is not emitted by GC/2.7, so the public
 * function wraps the static inline.  Its pause helper's "return 0" keeps its own zero (`li r0,0`,
 * `mr r3,r0`) in retail and no switch shape tried reproduces it (fn_803F917C, fn_803F92FC);
 * fn_803F9BF0 and fn_803F9D5C are a few rows off in the stop/restart inlines.  Scoped optimizer
 * pragmas do nothing in this flag set (deferred code generation takes the state at the end of
 * the file). */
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

SfdFrmFn lbl_805DD688;
s32 lbl_805DD68C;
s32 lbl_805DD690;
s32 lbl_805DD694;

/* Pause or resume the streams (fn_803F917C's three cases). */
static inline s32 SfdHnPause(SfdHn *hn, s32 k) {
    s32 r;

    if (hn->f_004C != 3 && hn->f_004C != 4) {
        return 0;
    }
    fn_803FCA38(hn, k);
    r = fn_803FDD44(hn, 7, 8, k, 0);
    if (r != 0) {
        return r;
    }
    return 0;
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

static inline s32 SfdHnRestart(SfdHn *hn) {
    s32 r;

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

static inline s32 SfdHnStop(SfdHn *hn) {
    s32 r;

    if (hn->f_0048 == 1) {
        return 0;
    }
    r = SfdHnHalt(hn);
    if (r != 0) {
        return r;
    }
    return SfdHnRestart(hn);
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

void fn_803F9D5C(SfdHn *hn) {
    s32 i;

    if (fn_803F1378(hn) != 0) {
        fn_803F1478(NULL, 0xFF000131);
        return;
    }
    SfdHnStop(hn);
    fn_803F12BC(hn->f_0078);
    fn_803EFD90(hn);
    hn->f_0048 = 0;
    hn->f_004C = 0;
    fn_803FDD98(hn, 4);
    for (i = 0; i < 8; i++) {
        if (lbl_805CABA8.hn[i] == hn) {
            lbl_805CABA8.hn[i] = NULL;
        }
    }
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
    return SfdHnSetPause(hn, mode);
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
