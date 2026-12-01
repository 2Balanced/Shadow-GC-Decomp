/* CRI Sofdec (SFD): the time-sync status record and its debug dump, 0x803FEB30..0x803FF848
 * (wave 45, c7).  .text 0x803FEB30..0x803FF848, .rodata 0x805189F8..0x80518B98,
 * .bss 0x805DD6B8..0x805DD6D0.
 *
 * A 0x1C0-byte record (fn_803FF678 clears and initialises it; its column header "tst,
 * help_time_sec, ... adxt_stat" is a local character array, which is why that string comes
 * before fn_803FEB30's format string in .rodata although fn_803FF678 is the later function) with
 * small setters (fn_803FF600 .. fn_803FF670), a 64-bit time accumulator (fn_803FF580) and the
 * synchroniser fn_803FEB30, which adjusts the output time against the master time and appends a
 * line to an optional text log (sprintf with the "%p, %ld, ..." format).  The column names of
 * the header name the record's fields.  The file starts after the clock file's .bss word pair
 * and ends before the SFH header readers (sfh_info.c, no .rodata of their own) that precede the
 * "CRI SFH/GC Ver.1.19" banner.  Deferred inlining: definitions in reverse address order.  Built
 * with cflags_cri_sfd.
 *
 * Status (wave 47): Matching.  Shapes the binary forced, found with tools/alloctrace.py and
 * pprobe tables probes/CRI_sfd_tst*.py: both functions keep the log record's address in a saved
 * register from the prologue (a pointer local); fn_803FF678 needs `#pragma opt_propagation off`
 * or the first test of the log buffer is addressed from the constant; the column header is a
 * local array in a block at the end (an array declared at the top is copied at the top).  In
 * fn_803FEB30 (`#pragma opt_lifetimes off`) the absolute difference is a conditional expression
 * whose condition assigns the difference: written as if/else or as a plain ?: the compiler moves
 * it into the comparison behind the limit's __div2i call; the history shift is an inline helper
 * (it decides which volatile registers the loop takes), the second time stamp is taken after the
 * correction is computed, help_time_sec and help_time_msec are computed inside sprintf's argument
 * list, and the declaration order of the locals is the one tools/shapesearch.py found for retail's
 * register assignment. */
#include "CRI/c7.h"

extern void *memset(void *dst, int c, u32 n);
extern char *strcpy(char *dst, const char *src);
extern u32 strlen(const char *s);
extern int sprintf(char *dst, const char *fmt, ...);
s32 fn_80402344(s32 a, s32 b, s32 c);

/* A time and its rate (copied with lfd/stfd). */
typedef struct SfdTstPair {
    s64 a;
    s64 b;
} SfdTstPair;

typedef struct SfdTst {
    s32 f_000;              /* enabled */
    s32 f_004;              /* "pastat" */
    s32 f_008;              /* "adjmode" */
    s32 f_00C;
    s32 f_010;              /* history length */
    s32 f_014;              /* history write count */
    s32 hist[60];           /* +0x018 */
    SfdTstPair mt;          /* +0x108: "master_time" */
    SfdTstPair help;        /* +0x118: "help_time" */
    SfdTstPair ot;          /* +0x128: "out_time" */
    SfdTstPair p138;        /* limit of the moving average */
    SfdTstPair p148;        /* limit of one difference */
    SfdTstPair p158;
    SfdTstPair p168;
    s64 f_178;
    s64 f_180;
    s64 f_188;              /* "mt_max" */
    s32 f_190;              /* "adj_limit" */
    s32 f_194;              /* "adj_front" */
    s32 f_198;              /* "adj_rear" */
    s32 f_19C;              /* "resethist" */
    s32 f_1A0;              /* "excesserr" */
    s32 f_1A4;              /* "movave_1st" */
    s32 f_1A8;              /* "movave_2nd" */
    s32 f_1AC;              /* "diff_l_max" */
    s32 f_1B0;              /* "diff_l_min" */
    s32 f_1B4;              /* "diff_a_max" */
    s32 f_1B8;              /* "diff_a_min" */
    u8 pad_1BC[0x1C0 - 0x1BC];
} SfdTst;

/* The text log the synchroniser writes (nothing in the game sets its buffer). */
typedef struct SfdTstLog {
    s32 size;
    char *buf;
    char *start;            /* after the column header */
    char *cur;
    SfdTst *last;
    s32 f_14;
} SfdTstLog;

SfdTstLog lbl_805DD6B8;
extern s32 lbl_805CA960;    /* sfd_adx.c: the ADXT status */

static inline void SfdTstResetHist(SfdTst *tst) {
    memset(tst->hist, 0, sizeof(tst->hist));
    tst->f_014 = 0;
    tst->f_19C++;
}

static inline void SfdTstShift(SfdTst *tst, s32 v) {
    s32 i;

    for (i = 0; i < tst->f_010; i++) {
        tst->hist[i] -= v;
    }
}

static inline s32 SfdTstAverage(SfdTst *tst) {
    s32 i;
    s32 sum = 0;

    for (i = 0; i < tst->f_010; i++) {
        sum += tst->hist[i];
    }
    return sum / tst->f_010;
}

static inline s64 SfdTstNow(SfdTst *tst, SfdTstPair *t, SfdTstPair *ref) {
    if (tst->f_178 == -1) {
        return 0;
    }
    return (ref->a - tst->f_178) * t->b / ref->b + tst->f_180;
}

/* Retail tests the log buffer through the pointer, not through the constant address. */
#pragma opt_propagation off
void fn_803FF678(SfdTst *tst) {
    SfdTstLog *log = &lbl_805DD6B8;

    memset(tst, 0, sizeof(SfdTst));
    tst->f_000 = 1;
    tst->f_004 = 0;
    tst->f_008 = 0;
    tst->f_00C = 1;
    tst->f_010 = 10;
    SfdTstResetHist(tst);
    tst->mt.a = 0;
    tst->mt.b = 1;
    tst->help.a = 0;
    tst->help.b = 1;
    tst->ot.a = 0;
    tst->ot.b = 1;
    tst->p138.a = 16683;
    tst->p138.b = 1000000;
    tst->p148.a = 200000;
    tst->p148.b = 1000000;
    tst->p158.a = -16683;
    tst->p158.b = 1000000;
    tst->p168.a = -16683;
    tst->p168.b = 1000000;
    tst->f_178 = -1;
    tst->f_180 = 0;
    tst->f_188 = 0;
    tst->f_190 = 0;
    tst->f_194 = 0;
    tst->f_198 = 0;
    tst->f_19C = 0;
    tst->f_1A0 = 0;
    tst->f_1A4 = 0;
    tst->f_1A8 = 0;
    tst->f_1AC = 0;
    tst->f_1B0 = 0;
    tst->f_1B4 = 0;
    tst->f_1B8 = 0;
    {
        char hdr[] = "tst, help_time_sec, help_time_msec, help_time_64, help_time, mt_max, master_time, "
                     "out_time,  mt_ot, mtmax_ot,  diff_l_max, diff_l_min, diff_a_max, tst->diff_a_min, "
                     "pastat, adjmode, resethist, excesserr, adj_limit, adj_front, adj_rear,  "
                     "movave_1st, movave_2nd,  adxt_stat \n\n";

        if (log->buf != NULL) {
            memset(log->buf, 0, log->size);
            log->cur = log->buf;
            strcpy(log->cur, hdr);
            log->cur += strlen(hdr);
            log->start = log->cur;
        }
    }
}
#pragma opt_propagation reset

void fn_803FF670(SfdTst *tst, s32 v) {
    tst->f_000 = v;
}

void fn_803FF65C(SfdTst *tst, SfdTstPair *p) {
    tst->p138 = *p;
}

void fn_803FF648(SfdTst *tst, SfdTstPair *p) {
    tst->p148 = *p;
}

void fn_803FF634(SfdTst *tst, SfdTstPair *p) {
    tst->p158 = *p;
}

void fn_803FF620(SfdTst *tst, SfdTstPair *p) {
    tst->p168 = *p;
}

void fn_803FF610(SfdTst *tst, s32 v) {
    if (v > 0) {
        tst->f_010 = v;
    }
}

void fn_803FF608(SfdTst *tst, s32 v) {
    tst->f_004 = v;
}

void fn_803FF600(SfdTst *tst, s32 v) {
    tst->f_00C = v;
}

void fn_803FF580(SfdTst *tst, SfdTstPair *p) {
    if (tst->f_00C == 0) {
        tst->ot.a += tst->ot.b * p->a / p->b;
    }
}

#pragma opt_lifetimes off
void fn_803FEB30(SfdTst *tst, SfdTstPair *t, SfdTstPair *ref, SfdTstPair *out) {
    char line[256];
    s64 ot;
    s64 ave;
    s32 d;
    s32 i;
    s64 adiff;
    s64 mt;
    s64 diff;
    s32 n;
    s64 mtmax;
    s64 help;
    s64 half;
    s64 now;
    s64 adj;
    s64 lim;
    SfdTstLog *log = &lbl_805DD6B8;

    if (ref->b == 1 || tst->f_000 == 0) {
        *out = *t;
        return;
    }
    t->a = (tst->f_188 > t->a) ? tst->f_188 : t->a;
    if (tst->f_004 == 1) {
        tst->f_008 = 0;
    } else if (tst->f_008 == 0) {
        if (t->a > tst->f_188) {
            tst->f_008 = 1;
            if (tst->f_178 == -1) {
                adj = t->b * tst->p158.a / tst->p158.b;
            } else {
                adj = t->b * tst->p168.a / tst->p168.b;
            }
            tst->f_178 = ref->a;
            tst->f_180 = t->a + adj;
            SfdTstResetHist(tst);
        } else if (tst->f_00C == 0) {
            tst->f_008 = 1;
        }
    }
    tst->f_188 = (tst->f_188 > t->a) ? tst->f_188 : t->a;
    now = SfdTstNow(tst, t, ref);
    if (tst->f_008 == 0) {
        if (now > tst->f_188) {
            if (tst->f_00C != 0) {
                tst->f_178 = ref->a;
                tst->f_180 = tst->f_188;
            } else {
                tst->f_178 = ref->a;
                tst->f_180 = tst->ot.a;
            }
            tst->f_190++;
        }
    } else if (tst->f_00C == 1) {
        adiff = ((diff = t->a - now) < 0) ? -diff : diff;
        if (adiff > t->b * tst->p148.a / tst->p148.b) {
            tst->f_178 = ref->a;
            tst->f_180 = t->a;
            SfdTstResetHist(tst);
            tst->f_1A0++;
        } else {
            tst->hist[tst->f_014++ % tst->f_010] = diff;
            ave = SfdTstAverage(tst);
            tst->f_1A4 = ave;
            tst->f_1A8 = ave;
            lim = t->b * tst->p138.a / tst->p138.b;
            if (((ave < 0) ? -ave : ave) > lim) {
                if (ave > lim) {
                    adj = ave * 2 / lim - 1;
                    tst->f_194 += (s32)adj;
                } else {
                    adj = ave * 2 / lim + 1;
                    tst->f_198 += (s32)-adj;
                }
                half = adj * lim / 2;
                tst->f_178 = ref->a;
                tst->f_180 = now + half;
                SfdTstShift(tst, half);
                tst->f_1A8 = SfdTstAverage(tst);
            }
        }
    }
    out->a = SfdTstNow(tst, t, ref);
    out->b = t->b;
    if (out->a < tst->ot.a) {
        *out = tst->ot;
    }
    tst->mt = *t;
    tst->help = *ref;
    tst->ot = *out;
    d = t->a - out->a;
    if (tst->f_008 == 0) {
        tst->f_1AC = (tst->f_1AC > d) ? tst->f_1AC : d;
        tst->f_1B0 = (tst->f_1B0 < d) ? tst->f_1B0 : d;
    } else {
        tst->f_1B4 = (tst->f_1B4 > d) ? tst->f_1B4 : d;
        tst->f_1B8 = (tst->f_1B8 < d) ? tst->f_1B8 : d;
    }
    log->last = tst;
    if (log->buf != NULL) {
        ot = tst->ot.a;
        mt = tst->mt.a;
        mtmax = tst->f_188;
        help = tst->help.a;
        n = sprintf(line,
                    "%p, %ld, %ld, %08lX%08lX, %ld, %ld, %ld, %ld,   %ld, %ld,   %ld, %ld, %ld, %ld,   "
                    "%ld, %ld,   %ld, %ld, %ld, %ld, %ld,   %ld, %ld,   %ld \n",
                    tst, (s32)(tst->help.a / tst->help.b), fn_80402344(1000, help, tst->help.b), (s32)(help >> 32), (s32)help, (s32)(help & 0x7FFFFFFF),
                    (s32)mtmax, (s32)mt, (s32)ot, (s32)(mt - ot), (s32)(mtmax - ot), tst->f_1AC,
                    tst->f_1B0, tst->f_1B4, tst->f_1B8, tst->f_004, tst->f_008, tst->f_19C,
                    tst->f_1A0, tst->f_190, tst->f_194, tst->f_198, tst->f_1A4, tst->f_1A8,
                    lbl_805CA960);
        strcpy(log->cur, line);
        log->cur += n;
        if (log->cur >= log->buf + log->size - 0x400) {
            log->cur = log->start;
        }
    }
}
#pragma opt_lifetimes reset
