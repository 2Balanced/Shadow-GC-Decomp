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
 * Status (wave 46): fn_803FBB88 matches (its three slot tests are inline helpers: the first two
 * report through a pointer, the third is TimeInfoHas(...) != 0, which keeps retail's boolean
 * conversion).  fn_803FBE08 is 90%: retail keeps hn + 0x3554 and the stream-slot base in saved
 * registers across fn_803F0864 (a 0x20 frame with r29-r31) where every shape tried (inline
 * parameters, one-expression getters, a local assigned after fn_803FBB88, a pointer with a second
 * web, `#pragma opt_propagation off`: none keeps the pointer, wave 47) lets GC/2.7 fold them into
 * hn.  fn_803FB4C0 (wave 47): the address hn + idx * 0x74 is formed once, as retail does.
 * Wave 52 (agent C4): fn_803FB4C0 matches: colsim wanted the queue pointer numbered above the
 * inline search's counter; the pointer now comes from an inline (PtsQ) whose local holds it,
 * assigned to a declared local q after the first store (probes/CRI_sfd_pts_W52C4.py, q4; the
 * same assignment ahead of the store, or the getter without its local, leave 6-22 rows).
 * fn_803FBE08 is still open: an inline parameter written to keeps retail's stream base
 * (TimeInfoUpdate taking hn->stm as a parameter it assigns: 53 -> 28 rows, but in a saved
 * register where retail forms it late in r6), and nothing tried keeps hn + 0x3554
 * (probes/CRI_sfd_pts_W52C4b.py: getter inlines, parameter orders and writes, casts, array
 * views, scoped pragmas).
 * Wave 53 (agent C4): the stream-slot read is retail's (base hn + 0x1F30 formed late in its own
 * register, the index's + 0x20 added before an lwzx) through PtsStmF20, a nested inline that writes
 * its base parameter and indexes the slots as s32[17] rows; still 53 rows (99 of 102
 * instructions): hn + 0x3554 is still folded into its one use (cfg[1]), whatever the parameter's
 * type, write, index variable or increment (probes/CRI_sfd_pts_W53C4.py).
 * Wave 54 (agent C4): the fold happens before allocation even at optimization_level 1 and under
 * every optimizer pragma pair; u32 arithmetic, volatile, `(b += 0x3554)` on a parameter and named
 * locals all fold. Only a merge keeps the addi, and every merge tried costs a test
 * (probes/CRI_sfd_pts_W54C4..f.py).
 * Wave 55 (agent C4): small test files (build/t/fold) show the fold is done in every case where
 * the pointer is only dereferenced: local or inline copies, address-taken, struct or array
 * holders, volatile or const pointees, `register`, a constant index, a copied struct, dead
 * value uses and every optimizer pragma including global_optimizer off; only
 * optimization_level 0 keeps the addi. It stays only where the pointer is used as a value
 * (cast to an integer, compared, a loop's induction, a merge of two definitions, a volatile
 * pointer variable), and each of those costs code retail does not have.
 * Wave 56 (agent C4): matched.  A post-incremented walking pointer is such a value use at no cost
 * (`p = &hn->tinfo; ti = *p++;` keeps the addi), alloctrace/colsim then wanted ti and p numbered
 * above the other expansions' locals (they became TimeInfoUpdate's own locals) and v above the
 * stream read's temporaries (a conditional expression's result), and schedtrace showed the index
 * load must wait on the stream base in the first pass (read through it: stm->f_14)
 * (probes/CRI_sfd_pts_W56C4*.py). */
#include "CRI/c7.h"

extern s32 fn_80402344(s32 a, s32 b, s32 c);  /* a * c / b style rate (calls __div2i) */
extern void *memset(void *dst, int c, u32 n);
extern s32 fn_803F0924(SfdHn *hn);
extern s32 fn_803F0864(SfdHn *hn);
void fn_803FBB88(SfdHn *hn);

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

/* Whether stream slot stm is active with condition cond set; *on says so, the result is whether
 * its frame rate is still unknown (flag zero). */
static inline s32 TimeInfoWait(SfdHn *hn, s32 stm, s32 cond, s32 *flag, s32 *on) {
    if (fn_803FDCE8(hn, stm) != 0 && fn_803FC0D8(hn, cond) == 1) {
        *on = 1;
        if (*flag == 0) {
            return 1;
        }
        return 0;
    }
    *on = 0;
    return 0;
}

static inline s32 TimeInfoHas(SfdHn *hn, s32 stm) {
    return fn_803FDCE8(hn, stm) != 0;
}

/* Word 8 of the stream slot that the current stream's time-stamp queue names, read through a
 * written base (formed late, `addi 0x20` on the index and lwzx, as retail has it; wave 53).  The
 * current-stream index is read through the base too (wave 56): the load then waits on the addi in
 * the first scheduling pass, which gives retail's addi, li, lwz; the offset is folded back into
 * hn afterwards. */
static inline s32 PtsStmF20(SfdStm *stm, SfdHn *hn) {
    stm = (SfdStm *)stm;
    return ((s32 (*)[17])stm)[hn->pts[stm->f_14].f_38][8];
}

/* Fills in the rate defaults of the timing object from the streams once they are known.  The
 * timing object and the settings after it (hn + 0x3550: the object, then three words that
 * fn_803FC02C sets to 0, -3, 1) are walked with a pointer: the post-increment keeps retail's
 * `addi r30,hn,0x3554` (a pointer only dereferenced is otherwise folded into hn, wave 55), and
 * ti and p as this inline's locals are numbered above Recalc's and the stream read's, so they are
 * coloured after hn (r29/r30 as retail).  v as the conditional's result is a late temporary, as
 * colsim wanted (wave 56). */
static inline void TimeInfoUpdate(SfdHn *hn) {
    s32 chg;
    s32 base;
    SfdTimeInfo *ti;
    SfdTimeInfo **p;
    s32 v;
    s32 t;

    p = &hn->tinfo;
    ti = *p++;
    if (fn_803F0864(hn) != 0) {
        return;
    }
    chg = 0;
    if (ti->f_DAC <= 0) {
        if (((s32 *)p)[1] == -3) {
            base = 0;
        } else {
            base = ti->f_DD4;
        }
        if (base >= 0) {
            t = PtsStmF20(hn->stm, hn);
            v = t >= 0 ? t : -1;
            if (v != -1) {
                ti->f_DAC = base + v;
                chg = 1;
            }
        }
    }
    if (ti->f_DB0 <= 0 && hn->f_0DE8 > 0) {
        ti->f_DB0 = hn->f_0DE8;
        chg = 1;
        ti->f_DB4 = hn->f_0DEC;
    }
    if (chg) {
        TimeInfoRecalc(hn->tinfo);
    }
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

void fn_803FBE08(SfdHn *hn) {
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    TimeInfoUpdate(hn);
}

void fn_803FBB88(SfdHn *hn) {
    SfdTimeInfo *ti = hn->tinfo;
    s32 on3;
    s32 on2;
    s32 x;
    s32 y;
    s32 a;
    s32 b;

    if (ti->f_000 != 0) {
        return;
    }
    if (TimeInfoWait(hn, 3, 6, &ti->f_D0C, &on3)) {
        return;
    }
    if (TimeInfoWait(hn, 2, 5, &ti->f_AD0, &on2)) {
        return;
    }
    if (TimeInfoHas(hn, 1) != 0) {
        ti->f_8A0 = 1;
        if (ti->f_00C != 0 && ti->f_018 > 0) {
            a = ti->f_DC4;
            b = ti->f_040;
            if (a > 0 && b > 0) {
                x = fn_80402344(a, 1000, b);
            } else {
                x = ti->f_018;
            }
        } else if (ti->f_00C != 0 && fn_803F0924(hn) < 108) {
            x = (ti->f_8A4 << 11) / 2018;
        } else {
            x = ti->f_8A4;
        }
        y = ti->f_8A8;
    } else if (on2) {
        x = ti->f_AD4;
        y = ti->f_AD8;
    } else if (on3) {
        x = ti->f_D10;
        y = ti->f_D14;
    } else {
        return;
    }
    ti->f_004 = x;
    ti->f_008 = y;
    ti->f_000 = 1;
    TimeInfoRecalc(hn->tinfo);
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

/* One time-stamp queue: retail forms hn + idx * 0x74 once and reaches the queue's fields at
 * their offsets in the handle (an element pointer &hn->pts[idx] folds 0x1328 into it). The
 * pointer is an inline's local, returned into a declared local of the caller. */
static inline SfdHn *PtsQ(SfdHn *hn, s32 idx) {
    SfdHn *q = (SfdHn *)((u8 *)hn + idx * sizeof(SfdPts));
    return q;
}

s32 fn_803FB4C0(SfdHn *hn, s32 idx, u32 pos, SfdPtsRec *out) {
    u32 end;
    SfdPtsRec *recs;
    s32 rd;
    s32 k;
    s32 found;
    s32 cap;
    u32 base;
    u32 size;
    SfdHn *q;

    out->t = -1;
    q = PtsQ(hn, idx);
    recs = q->pts[0].buf;
    base = q->pts[0].f_00;
    size = q->pts[0].f_04;
    if (recs == NULL) {
        return 0;
    }
    end = base + size;
    if (pos >= end) {
        pos -= size;
    }
    if (q->pts[0].f_28 != 0) {
        rd = q->pts[0].f_30;
        cap = q->pts[0].f_24;
        found = PtsFind(recs, rd, q->pts[0].f_28, cap, pos, base, size, end);
        if (found != -1) {
            k = (rd + found < cap) ? rd + found : rd + found - cap;
            q->pts[0].f_28 -= found;
            q->pts[0].f_30 = k;
            *out = q->pts[0].buf[k];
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
