/* CRI Sofdec (SFD): the stream-type handler slots, 0x803FDCD0..0x803FE3D4 (wave 45, c7).
 * .text only (no data of its own).
 *
 * The handle has nine stream slots (SfdStm, +0x1F30, 0x44 bytes); each holds a pointer to a
 * handler table of fourteen functions (sfd_strm6.c and sfd_strm8.c are two of them).  This file
 * fills the slots from a list of table pointers (fn_803FE170, fn_803FDFA8, fn_803FDE28: which
 * slot feeds which, from the tables present), calls one entry of one slot (fn_803FDD44) or of
 * every slot (fn_803FDD98), reads and writes the slots' two state words, and runs entries 0 and 1
 * of every table of a list (fn_803FE2E0 at SFD's initialisation, fn_803FE264 at its end).
 * fn_803FDCD4/fn_803FDCD0 are the other initialise/finish pair SFD's init and finish call; they
 * sit at the start of the file.  Deferred inlining: definitions in reverse address order.
 * Built with cflags_cri_sfd.
 *
 * Status: fn_803FE2E0 and fn_803FE264 keep the loop counter in r31 copied from the result's zero
 * (`mr r31, r0`) where GC/2.7 loads it with its own `li`: one row each. */
#include "CRI/c7.h"

/* A list of fifteen handler-table pointers (fn_803FE2E0 copies one whole). */
typedef struct SfdHdlList {
    SfdHdlFn *tbl[15];
} SfdHdlList;

s32 fn_803FE2E0(SfdHdlList *dst, SfdHdlList *src) {
    s32 i;
    SfdHdlFn **p;
    s32 r;

    *dst = *src;
    r = 0;
    for (i = 0, p = src->tbl; i < 15; i++, p++) {
        if (*p == NULL) {
            break;
        }
        r = (*p)[0](0, 0, 0, 0);
        if (r != 0) {
            break;
        }
    }
    return r;
}

s32 fn_803FE264(SfdHdlList *list) {
    s32 i;
    SfdHdlFn **p;
    s32 r;

    r = 0;
    for (i = 0, p = list->tbl; i < 15; i++, p++) {
        if (*p == NULL) {
            break;
        }
        r = (*p)[1](0, 0, 0, 0);
        if (r != 0) {
            break;
        }
    }
    return r;
}

s32 fn_803FE170(SfdHn *hn, SfdStm *stm, SfdHdlFn ***tbls) {
    SfdHdlFn **tbl = *tbls;
    s32 i;

    for (i = 0; i < 9; i++) {
        stm[i].p08 = NULL;
        stm[i].hdl = tbl[i];
        stm[i].f_00 = 0;
        stm[i].f_04 = 0;
        stm[i].sj = 8;
        stm[i].f_14 = 8;
        stm[i].f_18 = 8;
        stm[i].f_1C = 8;
        stm[i].f_20 = -1;
    }
    if (fn_803FDFA8(hn, tbl) != 0) {
        return fn_803F1478(hn, 0xFF000302);
    }
    return 0;
}

s32 fn_803FDFA8(SfdHn *hn, SfdHdlFn **tbl) {
    if (tbl[1] != NULL) {
        hn->stm[0].f_14 = 0;
        hn->pts[0].f_34 = 0;
        fn_803FDE28(hn, tbl);
    } else if (tbl[2] != NULL) {
        hn->stm[0].f_14 = 1;
        hn->pts[1].f_34 = 0;
        hn->pts[1].f_38 = 2;
        hn->stm[2].sj = 1;
        hn->stm[2].f_14 = 3;
        hn->pts[3].f_34 = 2;
        if (tbl[4] != NULL) {
            hn->pts[3].f_38 = 4;
            hn->stm[4].sj = 3;
            hn->stm[4].f_14 = 5;
            hn->pts[5].f_34 = 4;
            hn->pts[5].f_38 = 6;
            hn->stm[6].sj = 5;
        } else {
            hn->pts[3].f_38 = 6;
            hn->stm[6].sj = 3;
        }
        fn_803FC178(hn, 6, 0);
        hn->flag2[6] = 0;
    } else if (tbl[3] != NULL) {
        hn->stm[0].f_14 = 2;
        hn->pts[2].f_34 = 0;
        hn->pts[2].f_38 = 3;
        hn->stm[3].sj = 2;
        hn->stm[3].f_14 = 4;
        hn->pts[4].f_34 = 3;
        if (tbl[5] != NULL) {
            hn->pts[4].f_38 = 5;
            hn->stm[5].sj = 4;
            hn->stm[5].f_14 = 6;
            hn->pts[6].f_34 = 5;
            hn->pts[6].f_38 = 7;
            hn->stm[7].sj = 6;
        } else {
            hn->pts[4].f_38 = 7;
            hn->stm[7].sj = 4;
        }
        fn_803FC178(hn, 5, 0);
        hn->flag2[5] = 0;
    } else if (tbl[8] != NULL) {
        hn->stm[0].f_14 = 7;
        hn->pts[7].f_34 = 0;
        hn->pts[7].f_38 = 8;
        hn->stm[8].sj = 7;
        fn_803FC178(hn, 6, 0);
        fn_803FC178(hn, 5, 0);
        hn->flag2[6] = 0;
        hn->flag2[5] = 0;
    } else {
        return -1;
    }
    return 0;
}

void fn_803FDE28(SfdHn *hn, SfdHdlFn **tbl) {
    hn->pts[0].f_38 = 1;
    hn->stm[1].sj = 0;
    if (tbl[2] != NULL) {
        hn->stm[1].f_14 = 1;
        hn->pts[1].f_34 = 1;
        hn->pts[1].f_38 = 2;
        hn->stm[2].sj = 1;
        hn->stm[2].f_14 = 3;
        hn->pts[3].f_34 = 2;
        if (tbl[4] != NULL) {
            hn->pts[3].f_38 = 4;
            hn->stm[4].sj = 3;
            hn->stm[4].f_14 = 5;
            hn->pts[5].f_34 = 4;
            hn->pts[5].f_38 = 6;
            hn->stm[6].sj = 5;
        } else {
            hn->pts[3].f_38 = 6;
            hn->stm[6].sj = 3;
        }
    } else {
        fn_803FC178(hn, 5, 0);
        hn->flag2[5] = 0;
    }
    if (tbl[3] != NULL) {
        hn->stm[1].f_18 = 2;
        hn->pts[2].f_34 = 1;
        hn->pts[2].f_38 = 3;
        hn->stm[3].sj = 2;
        hn->stm[3].f_14 = 4;
        hn->pts[4].f_34 = 3;
        if (tbl[5] != NULL) {
            hn->pts[4].f_38 = 5;
            hn->stm[5].sj = 4;
            hn->stm[5].f_14 = 6;
            hn->pts[6].f_34 = 5;
            hn->pts[6].f_38 = 7;
            hn->stm[7].sj = 6;
        } else {
            hn->pts[4].f_38 = 7;
            hn->stm[7].sj = 4;
        }
    } else {
        fn_803FC178(hn, 6, 0);
        hn->flag2[6] = 0;
    }
    if (tbl[8] != NULL) {
        hn->stm[1].f_1C = 7;
        hn->pts[7].f_34 = 1;
        hn->pts[7].f_38 = 8;
        hn->stm[8].sj = 7;
    }
}

s32 fn_803FDD98(SfdHn *hn, s32 k) {
    s32 i;
    SfdStm *stm;
    s32 r;

    r = 0;
    for (i = 0, stm = hn->stm; i < 9; i++, stm++) {
        if (stm->hdl != NULL) {
            r = stm->hdl[k](hn, 0, 0, 0);
            if (r != 0) {
                break;
            }
        }
    }
    return r;
}

s32 fn_803FDD44(SfdHn *hn, s32 idx, s32 k, s32 a, s32 b) {
    SfdHdlFn *hdl = hn->stm[idx].hdl;

    if (hdl == NULL) {
        return 0;
    }
    return hdl[k](hn, a, b, 0);
}

void fn_803FDD34(SfdHn *hn, s32 idx, s32 v) {
    hn->stm[idx].f_00 = v;
}

s32 fn_803FDD24(SfdHn *hn, s32 idx) {
    return hn->stm[idx].f_00;
}

void fn_803FDD14(SfdHn *hn, s32 idx, s32 v) {
    hn->stm[idx].f_04 = v;
}

s32 fn_803FDD04(SfdHn *hn, s32 idx) {
    return hn->stm[idx].f_04;
}

s32 fn_803FDCE8(SfdHn *hn, s32 idx) {
    return hn->stm[idx].hdl != NULL;
}

void fn_803FDCD4(s32 *p, s32 v) {
    p[0] = 0;
    p[1] = 0;
    p[2] = v;
}

void fn_803FDCD0(void) {
}
