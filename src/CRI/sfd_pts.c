/* CRI Sofdec (SFD): time-stamp queues and the frame-rate settings, 0x803FB488..0x803FC04C
 * (wave 45, c7).  .text only.
 *
 * The handle carries eight queues of 16-byte time-stamp records (SfdPts, +0x1328, 0x74 bytes
 * each): fn_803FB60C adds a record, fn_803FB4C0 takes the one covering a stream position,
 * fn_803FB488 says whether a queue is full, fn_803FB720 hands queue 1 its buffer.  The public
 * setters with handle checks 0x151..0x165 (fn_803FB7FC .. fn_803FBFD0) set the timing object at
 * +0x3550 and recompute its rate (an inline helper, expanded in each of them).  The file starts
 * after sfd_hn.c's initialisation (fn_803FB438, the last function of that file) and ends before
 * the 0x11x/0x12x API of sfd_time.c.  Deferred inlining: definitions in reverse address order.
 * Built with cflags_cri_sfd.
 *
 * Status: fn_803FBE08 and fn_803FBB88 are not written yet. */
#include "CRI/c7.h"

extern s32 fn_80402344(s32 a, s32 b, s32 c);  /* a * c / b style rate (calls __div2i) */
extern void *memset(void *dst, int c, u32 n);

/* Recomputes the timing object's rate from its settings, its stream values and its defaults. */
static inline void TimeInfoRecalc(SfdTimeInfo *ti) {
    s32 a;
    s32 b;
    s32 c;

    if (ti->f_DD0 > 0) {
        ti->f_DA8 = ti->f_DD0;
        return;
    }
    a = ti->f_DC4;
    b = ti->f_DC8;
    c = ti->f_DCC;
    if (a > 0 && b > 0) {
        ti->f_DA8 = fn_80402344(a, c, b);
        return;
    }
    if (ti->f_004 > 0) {
        ti->f_DA8 = ti->f_004;
        return;
    }
    if (a <= 0) {
        a = ti->f_DAC;
    }
    if (b <= 0) {
        b = ti->f_DB0;
        c = ti->f_DB4;
    }
    if (a > 0 && b > 0) {
        ti->f_DA8 = fn_80402344(a, c, b);
        return;
    }
    ti->f_DA8 = ti->f_004;
}

void fn_803FC02C(s32 *p) {
    p[0] = 0;
    p[1] = 0;
    p[2] = -3;
    p[3] = 1;
}

s32 fn_803FBFD0(SfdHn *hn, SfdTimeInfo *ti) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000151);
    }
    hn->tinfo = ti;
    return 0;
}

void fn_803FBFA0(SfdHn *hn, s32 a, s32 b) {
    SfdTimeInfo *ti = hn->tinfo;

    if (ti == NULL) {
        return;
    }
    if (ti->f_DB8 < 0) {
        ti->f_DB8 = a;
    }
    if (ti->f_DBC < 0) {
        ti->f_DBC = b;
    }
}

s32 fn_803FBA84(SfdHn *hn, s32 v) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000159);
    }
    if (hn->tinfo == NULL) {
        return 0;
    }
    hn->tinfo->f_DC4 = v;
    TimeInfoRecalc(hn->tinfo);
    return 0;
}

s32 fn_803FB970(SfdHn *hn, s32 b, s32 c) {
    SfdTimeInfo *ti;

    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF00015A);
    }
    ti = hn->tinfo;
    if (ti == NULL) {
        return 0;
    }
    ti->f_DC8 = b;
    ti->f_DCC = c;
    TimeInfoRecalc(hn->tinfo);
    return 0;
}

s32 fn_803FB86C(SfdHn *hn, s32 v) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF00015B);
    }
    if (hn->tinfo == NULL) {
        return 0;
    }
    hn->tinfo->f_DD0 = v;
    TimeInfoRecalc(hn->tinfo);
    return 0;
}

s32 fn_803FB7FC(SfdHn *hn, s32 v) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF00015C);
    }
    if (hn->tinfo == NULL) {
        return 0;
    }
    hn->tinfo->f_DD4 = v;
    return 0;
}

void fn_803FB7E0(s32 *p) {
    p[0] = 0;
    p[1] = 0;
    p[2] = 0;
    p[3] = 0;
    p[4] = 0;
}

s32 fn_803FB720(SfdHn *hn, void *buf, s32 size) {
    SfdPtsRec *rec;

    if (buf == NULL || size <= 0) {
        return 0;
    }
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000165);
    }
    rec = (SfdPtsRec *)(((u32)buf + 7) & ~7);
    size -= (u8 *)rec - (u8 *)buf;
    memset(rec, 0, size);
    hn->pts[1].buf = rec;
    hn->pts[1].f_24 = size / 16;
    hn->pts[1].f_28 = 0;
    hn->pts[1].f_2C = 0;
    hn->pts[1].f_30 = 0;
    return 0;
}

s32 fn_803FB60C(SfdHn *hn, s32 idx, SfdPtsRec *rec, s32 *full) {
    s32 err;
    s32 wr;
    SfdPtsRec *buf;

    *full = 0;
    if (rec->t < 0) {
        return 0;
    }
    buf = hn->pts[idx].buf;
    if (buf == NULL) {
        return 0;
    }
    if (hn->pts[idx].f_28 == hn->pts[idx].f_24) {
        *full = 1;
        err = -1;
    } else {
        wr = hn->pts[idx].f_2C;
        buf[wr] = *rec;
        wr = (wr + 1 < hn->pts[idx].f_24) ? wr + 1 : wr + 1 - hn->pts[idx].f_24;
        hn->pts[idx].f_28++;
        hn->pts[idx].f_2C = wr;
        if (hn->pts[idx].f_28 >= hn->pts[idx].f_24) {
            *full = 1;
        } else {
            *full = 0;
        }
        err = 0;
    }
    if (err == -1) {
        return fn_803F1478(hn, 0xFF000421);
    }
    return 0;
}

/* Finds the record that covers a position of the ring buffer [base, base + size), starting at
 * record k of n; returns its distance from k, or -1. */
static inline s32 PtsFind(SfdPtsRec *recs, s32 k, s32 n, s32 cap, u32 pos, u32 base, u32 size,
                          u32 end) {
    s32 i;

    for (i = 0; i < n; i++) {
        u32 s = recs[k].pos;
        u32 e = s + recs[k].len;

        if (e <= end) {
            if (s <= pos && pos < e) {
                return i;
            }
        } else if ((s <= pos && pos < end) || (base <= pos && pos < e - size)) {
            return i;
        }
        k = (k + 1 < cap) ? k + 1 : k + 1 - cap;
    }
    return -1;
}

s32 fn_803FB4C0(SfdHn *hn, s32 idx, u32 pos, SfdPtsRec *out) {
    SfdPtsRec *recs;
    u32 base;
    u32 size;
    u32 end;
    s32 rd;
    s32 cap;
    s32 k;
    s32 found;

    out->t = -1;
    recs = hn->pts[idx].buf;
    base = hn->pts[idx].f_00;
    size = hn->pts[idx].f_04;
    if (recs == NULL) {
        return 0;
    }
    end = base + size;
    if (pos >= end) {
        pos -= size;
    }
    if (hn->pts[idx].f_28 != 0) {
        rd = hn->pts[idx].f_30;
        cap = hn->pts[idx].f_24;
        found = PtsFind(recs, rd, hn->pts[idx].f_28, cap, pos, base, size, end);
        if (found != -1) {
            k = (rd + found < cap) ? rd + found : rd + found - cap;
            hn->pts[idx].f_28 -= found;
            hn->pts[idx].f_30 = k;
            *out = hn->pts[idx].buf[k];
        }
    }
    return 0;
}

s32 fn_803FB488(SfdHn *hn, s32 idx) {
    if (hn->pts[idx].buf == NULL) {
        return 0;
    }
    return hn->pts[idx].f_28 >= hn->pts[idx].f_24;
}
