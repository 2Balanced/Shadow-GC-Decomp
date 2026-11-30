/* CRI Sofdec (SFD), the handler file of stream slot 6: 0x803FE688..0x803FE8A8 (wave 45, c7).
 * .text 0x803FE688..0x803FE8A8, .rodata 0x805189C0..0x805189F8 (the handler table).
 *
 * The table at 0x805189C0 (fourteen functions) is entry 6 of the stream-type lists at 0x80519400,
 * 0x80519424, 0x80519448 and 0x805199A4, and the functions work on the handle's stream slot 6
 * (stm[6].sj at +0x20D8).  Its errors are 0xFF000701.  Deferred inlining puts the functions in
 * reverse definition order, so the table lists them in descending addresses: the source defines
 * them in table order.  Built with cflags_cri_sfd. */
#include "CRI/c7.h"

extern s32 fn_803EF280(SfdHn *hn, s32 sj);
extern s32 fn_803EF2A0(SfdHn *hn, s32 sj);
extern s32 fn_803EF2C0(SfdHn *hn, s32 sj, s32 a, s32 b);
extern s32 fn_803EF324(SfdHn *hn, s32 sj, s32 *out, s32 c);

s32 fn_803FE8A0(void) {
    return 0;
}

s32 fn_803FE898(void) {
    return 0;
}

/* True when the stream may be marked ready (the same test is written out in other files). */
static inline s32 Stm6CanFlag(SfdHn *hn) {
    if (fn_803FC0D8(hn, 15) == 0) {
        return 1;
    }
    if (fn_803FC468(hn) == 0) {
        return 0;
    }
    return 1;
}

s32 fn_803FE7A4(SfdHn *hn) {
    if (fn_803FC0D8(hn, 5) == 0) {
        return 0;
    }
    if (fn_803FDD04(hn, 6) != 1 && fn_803EF280(hn, hn->stm[6].sj) == 1) {
        if (Stm6CanFlag(hn)) {
            fn_803FDD14(hn, 6, 1);
        }
    }
    if (fn_803FDD24(hn, 6) != 1 && fn_803EF2A0(hn, hn->stm[6].sj) == 1) {
        fn_803FDD34(hn, 6, 1);
    }
    return 0;
}

s32 fn_803FE79C(void) {
    return 0;
}

s32 fn_803FE794(void) {
    return 0;
}

s32 fn_803FE78C(void) {
    return 0;
}

s32 fn_803FE784(void) {
    return 0;
}

s32 fn_803FE77C(void) {
    return 0;
}

s32 fn_803FE774(void) {
    return 0;
}

s32 fn_803FE74C(SfdHn *hn) {
    return fn_803F1478(hn, 0xFF000701);
}

s32 fn_803FE724(SfdHn *hn) {
    return fn_803F1478(hn, 0xFF000701);
}

s32 fn_803FE6C0(SfdHn *hn, s32 *out, s32 c) {
    s32 n;
    s32 ret;

    if ((u32)(hn->f_0048 - 3) > 1) {
        *out = 0;
        return 0;
    }
    n = fn_803EF324(hn, hn->stm[6].sj, out, c);
    ret = 0;
    if (n != 0) {
        ret = n;
    }
    return ret;
}

s32 fn_803FE690(SfdHn *hn, s32 a, s32 b) {
    return fn_803EF2C0(hn, hn->stm[6].sj, a, b);
}

s32 fn_803FE688(void) {
    return 0;
}

const SfdHdlFn lbl_805189C0[14] = {
    fn_803FE8A0, fn_803FE898, fn_803FE7A4, fn_803FE79C, fn_803FE794, fn_803FE78C, fn_803FE784,
    fn_803FE77C, fn_803FE774, fn_803FE74C, fn_803FE724, fn_803FE6C0, fn_803FE690, fn_803FE688,
};
