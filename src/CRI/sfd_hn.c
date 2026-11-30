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
 * Status: written so far are the small functions; fn_803F9808 (handle creation), fn_803F9FC4,
 * fn_803FA444, fn_803FA700, fn_803FACE0, fn_803FB090 (the server and its switch) and the public
 * functions between them are not. */
#include "CRI/c7.h"

extern s32 fn_803FD660(SfdHn *hn);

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

s32 lbl_805DD688;
s32 lbl_805DD68C;
s32 lbl_805DD690;
s32 lbl_805DD694;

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

s32 fn_803F9118(SfdHn *hn) {
    hn->f_004C = 3;
    return 0;
}
