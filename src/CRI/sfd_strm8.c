/* CRI Sofdec (SFD), the handler file of stream slot 8: 0x803FE3D4..0x803FE688 (wave 45, c7).
 * .text 0x803FE3D4..0x803FE688, .rodata 0x80518988..0x805189C0 (the handler table).
 *
 * The table at 0x80518988 (fourteen functions) is entry 8 of the stream-type lists at 0x80519400,
 * 0x80519448 and 0x805199A4; the functions work on the handle's stream slot 8 (stm[8] at +0x2150)
 * and its list of three entries at +0x3518.  Its errors are 0xFF0006xx; the one public function
 * above the table's (fn_803FE5C4, called from 0x804035D8 and 0x80403870) reports 0xFF000191 for a
 * bad handle, the 0x19x code of the handle checks.  Functions in table order (deferred inlining
 * emits them in reverse).  Built with cflags_cri_sfd.  fn_803FE4A4's entry loop is an inline
 * (SfdEntInit): only an expanded loop starts its counter as a copy of the stored zero (wave 46). */
#include "CRI/c7.h"

extern s32 fn_803EF280(SfdHn *hn, s32 sj);
extern s32 fn_803EF2A0(SfdHn *hn, s32 sj);
extern void fn_803EFBA4(SfdHn *hn, s32 sj, s32 idx, SfdEnt *ent);

s32 fn_803FE5C4(SfdHn *hn, s32 idx, s32 a, s32 b) {
    s32 sj;
    SfdEntList *list;

    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000191);
    }
    sj = hn->stm[8].sj;
    list = hn->stm[8].p08;
    if (sj == 8) {
        return fn_803F1478(hn, 0xFF000602);
    }
    list->e[idx].a = a;
    list->e[idx].b = b;
    list->e[idx].c = 0;
    list->e[idx].d = 0;
    fn_803EFBA4(hn, sj, idx, &list->e[idx]);
    return 0;
}

s32 fn_803FE5BC(void) {
    return 0;
}

s32 fn_803FE5B4(void) {
    return 0;
}

s32 fn_803FE51C(SfdHn *hn) {
    if (fn_803FDD04(hn, 8) != 1 && fn_803EF280(hn, hn->stm[8].sj) == 1) {
        fn_803FDD14(hn, 8, 1);
    }
    if (fn_803FDD24(hn, 8) != 1 && fn_803EF2A0(hn, hn->stm[8].sj) == 1) {
        fn_803FDD34(hn, 8, 1);
    }
    return 0;
}

static inline void SfdEntInit(SfdHn *hn, SfdEntList *list, s32 sj) {
    s32 i;

    for (i = 0; i < 3; i++) {
        SfdEnt *e = &list->e[i];

        e->a = 0;
        e->b = 0;
        e->c = 0;
        e->d = 0;
        fn_803EFBA4(hn, sj, i, e);
    }
}

s32 fn_803FE4A4(SfdHn *hn) {
    SfdEntList *list;
    s32 sj;

    list = &hn->el8;
    hn->stm[8].p08 = &hn->el8;
    sj = hn->stm[8].sj;
    hn->el8.n = 0;
    SfdEntInit(hn, list, sj);
    return 0;
}

s32 fn_803FE49C(void) {
    return 0;
}

s32 fn_803FE494(void) {
    return 0;
}

s32 fn_803FE48C(void) {
    return 0;
}

s32 fn_803FE484(void) {
    return 0;
}

s32 fn_803FE47C(void) {
    return 0;
}

s32 fn_803FE454(SfdHn *hn) {
    return fn_803F1478(hn, 0xFF000601);
}

s32 fn_803FE42C(SfdHn *hn) {
    return fn_803F1478(hn, 0xFF000601);
}

s32 fn_803FE404(SfdHn *hn) {
    return fn_803F1478(hn, 0xFF000601);
}

s32 fn_803FE3DC(SfdHn *hn) {
    return fn_803F1478(hn, 0xFF000601);
}

s32 fn_803FE3D4(void) {
    return 0;
}

const SfdHdlFn lbl_80518988[14] = {
    fn_803FE5BC, fn_803FE5B4, fn_803FE51C, fn_803FE4A4, fn_803FE49C, fn_803FE494, fn_803FE48C,
    fn_803FE484, fn_803FE47C, fn_803FE454, fn_803FE42C, fn_803FE404, fn_803FE3DC, fn_803FE3D4,
};
