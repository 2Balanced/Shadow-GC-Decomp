/* CRI Sofdec (SFD): 64-bit statistics and the playback clock, 0x803FE8A8..0x803FEB30 (wave 45, c7).
 * .text 0x803FE8A8..0x803FEB30, .bss 0x805DD6B0..0x805DD6B8.
 *
 * fn_803FE93C/fn_803FE8A8 reset and update a sum/min/max/count record (used by the video handler
 * file and by sfd_hn.c's timing).  fn_803FE96C and fn_803FEA5C read the clock: the SFH timer
 * (fn_80402510, fn_804024FC and fn_80402558, next to the "TMR_CH" string) when it runs, else the
 * application's time callback of the current handle, else the library's frame counters.  The
 * file boundary at 0x803FE8A8 is the end of the slot-6 handler file; the 64-bit pair at
 * 0x805DD6B0 is this file's .bss.  Deferred inlining: definitions in reverse address order.
 * Built with cflags_cri_sfd. */
#include "CRI/c7.h"

extern s32 fn_80402510(void);
extern s64 fn_804024FC(void);
extern s64 fn_80402558(void);

s64 lbl_805DD6B0;

/* fn_803F1378's test, written out. */
#define HN_LIVE(hn) ((hn) != NULL && (hn)->f_0048 != 0)

s64 fn_803FEA5C(void) {
    SfdHn *hn;

    if (fn_80402510() == 0) {
        lbl_805DD6B0 = fn_804024FC();
        return fn_80402558();
    }
    hn = lbl_805CABA0;
    if (HN_LIVE(hn) && hn->time_fn != NULL) {
        s32 t;
        s32 u;

        hn->time_fn(hn->time_arg, &t, &u);
        lbl_805DD6B0 = u;
        return t;
    }
    lbl_805DD6B0 = lbl_805CABA8.f_190[10];
    return lbl_805CABA8.f_190[8] * 1000;
}

s64 fn_803FE96C(void) {
    SfdHn *hn;

    if (lbl_805DD6B0 == 0) {
        if (fn_80402510() == 0) {
            lbl_805DD6B0 = fn_804024FC();
            fn_80402558();
        } else {
            hn = lbl_805CABA0;
            if (HN_LIVE(hn) && hn->time_fn != NULL) {
                s32 u;
                s32 t;

                hn->time_fn(hn->time_arg, &t, &u);
                lbl_805DD6B0 = u;
            } else {
                lbl_805DD6B0 = lbl_805CABA8.f_190[10];
            }
        }
    }
    return lbl_805DD6B0;
}

void fn_803FE93C(SfdStat64 *st) {
    st->sum = 0;
    st->min = 0x7FFFFFFFFFFFFFFFLL;
    st->max = 0;
    st->count = 0;
}

void fn_803FE8A8(SfdStat64 *st, s64 v) {
    st->sum += v;
    st->min = (v < st->min) ? v : st->min;
    st->max = (v > st->max) ? v : st->max;
    st->count++;
}
