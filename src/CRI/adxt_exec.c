/* CRI ADX: the ADXT handle server and its stream callbacks, 0x803C2D44-0x803C3C54 (rodata
 * 0x80515838-0x80515950, bss 0x805AB578-0x805AB588): starting from a file or an AFS entry, the
 * per-handle server (adxt_ExecHndl) and its state machine (adxt_stat_decinfo), and the decode and
 * trap callbacks given to ADXSJD and ADXSTM (adxt_trap_entry). Cut from adxt.c in wave 46: these
 * functions reach their .bss through a base of their own at 0x805AB578 where adxt.c's functions
 * use 0x805AB520, and they call adxt.c's locked entry points (fn_803C1F40, fn_803C1780,
 * fn_803C1EE8, fn_803C156C, fn_803C165C) out of line where adxt.c expands the internal functions
 * behind them, so they are a second translation unit. Built with cflags_cri_sf like adxt.c; the
 * callbacks take their handle as an s32 and cast it, which gives retail's saved registers.
 * NonMatching (8/9): fn_803C3694 (2 rows: one header offset, ofs1 re-read after the second
 * header parse, is loaded into r4 where GC/2.7 uses r0; alloctrace shows that value's only
 * neighbours are r1, r3 and the parse result in r3, so GC/2.7's colourer takes the lowest free
 * register, r0, and none of ~25 shapes (temporaries, casts, operand and statement order, the
 * r1/r2 conditional as ?:, a shared length variable, shapesearch depth 2) adds a neighbour in r0).
 * adxt_ExecHndl matches since wave 47: the prepared state's check is the inline adxt_exec_prep
 * (its locals are coloured ahead of the function's), the limit is min(f48 * 2, 0x4000) through a
 * temporary, and adxt_ClearObuf declares its stream joint ahead of the counter. */
/* Wave 50 (S1, tools/schedtrace.py, probes/CRI_adxt_exec_W50s1.py): fn_803C3694 is not an order
 * residue: the block (lha ofs1, cmpwi, lha ofs2, add) is scheduled in retail's order; the re-read
 * ofs1 (v56) is coloured r0 as the lowest free register. A length variable shared between the
 * parse call's argument (r4) and the re-read, ofs1 added the other way round and n2 for the
 * length leave it at 2 rows. */
#include "CRI/c1.h"

extern void *memset(void *dst, int val, u32 n);
extern char *strcpy(char *dst, const char *src);
extern void fn_803BC1F0(void);
extern void fn_803BC1F4(void);
extern void fn_803BC1F8(void);
extern void fn_803BC218(void);
extern void fn_803BD09C(const char *msg);
extern void fn_803BD01C(const char *msg1, const char *msg2);
extern void fn_803CAEE4(SjChunk *src, s32 len, SjChunk *head, SjChunk *rest);
extern s32 fn_803BC334(u8 *hdr, s32 len, s16 *hdrlen);
extern s32 fn_803BC778(u8 *hdr, s32 len, s16 *hdrlen, s8 *type, s8 *nbits, s8 *blklen, s8 *nch,
                       s32 *sfreq, s32 *nsmpl, s32 *blksmpl);
extern s32 fn_803BC868(u8 *buf, s32 len, s16 *ofs);
extern void fn_803BCB40(s32 patid, s32 fid, char *buf, s32 n);
extern void fn_803BBFE0(void *amp, s32 sfreq);
extern void fn_803BBFE8(void *amp);
extern void fn_803BBFF4(void *amp);
extern void fn_803BC1AC(void *amp);
/* ADXSJD (adxsjd.c) */
extern void fn_803B6464(void *sjd);
extern void fn_803B6488(void *sjd);
extern void *fn_803B64AC(void *sjd);
extern s32 fn_803B64B4(void *sjd, s32 ch);
extern s32 fn_803B6524(void *sjd);
extern s32 fn_803B6584(void *sjd);
extern s32 fn_803B65A8(void *sjd);
extern s32 fn_803B65CC(void *sjd);
extern s32 fn_803B6600(void *sjd);
extern s32 fn_803B6624(void *sjd);
extern s32 fn_803B6648(void *sjd);
extern s32 fn_803B666C(void *sjd);
extern s32 fn_803B6690(void *sjd);
extern s32 fn_803B66B4(void *sjd);
extern s32 fn_803B66D8(void *sjd);
extern s32 fn_803B66FC(void *sjd);
extern void fn_803B6720(void *sjd, s32 v);
extern void fn_803B6728(void *sjd, s32 v);
extern void fn_803B6730(void *sjd, s32 v);
extern void fn_803B6738(void *sjd, void (*fn)(s32 obj), s32 obj);
extern void fn_803B6744(void *sjd, s32 v);
extern void fn_803B674C(void *sjd, s32 v);
extern s32 fn_803B6754(void *sjd);
extern s32 fn_803B675C(void *sjd);
extern void fn_803B6764(void);
extern void fn_803B67C0(void *sjd);
extern void fn_803B736C(void *sjd);
extern void fn_803B73A4(void *sjd);
extern void fn_803B73EC(void *sjd);
extern void fn_803B7410(void *sjd, s32 n);
extern void fn_803B7438(void *sjd, SJ sj);
extern s32 fn_803B7460(void *sjd);
extern void fn_803B746C(void *sjd);
extern void *fn_803B74C8(SJ sji, s32 nch, SJ *sjo);
/* ADXSTM (adx_stmf.c) */
extern s32 fn_803BF924(void *stm, s32 a, s32 b);
extern void fn_803BFFF0(void *stm, s32 v);
extern void fn_803C000C(void *stm, void (*fn)(s32 obj), s32 obj);
extern void fn_803C00DC(void *stm);
extern void fn_803C01D4(void *stm);
extern s32 fn_803C0274(void *stm, s32 n);
extern s32 fn_803C0294(void *stm);
extern void fn_803C03E4(void *stm);
extern void fn_803C04E8(void *stm, const char *fname, s32 a, s32 b, s32 c);
extern void fn_803C0744(void *stm);
extern void *fn_803C09D8(SJ sj, s32 n);
/* the rendering (axrna.c) */
extern void fn_803C4828(void *rna, void *p);
extern void fn_803C484C(void *rna, s32 n);
extern s32 fn_803C4850(void *rna, s32 mode);
extern void fn_803C4870(void *rna, s32 n);
extern void fn_803C4890(void *rna, s32 bal);
extern void fn_803C4894(void *rna, s32 ch, s32 pan);
extern void fn_803C48B4(void *rna, s32 vol);
extern void fn_803C48D4(void *rna, s32 sfreq);
extern void fn_803C48F4(void *rna, s32 nch);
extern void fn_803C4914(void);
extern s32 fn_803C4934(void *rna);
extern s32 fn_803C4954(void *rna);
extern void fn_803C4974(void *rna, s32 sw);
extern void fn_803C4994(void *rna, s32 sw);
extern void fn_803C49B4(void *rna);
extern void *fn_803C49F8(SJ *sjo, s32 nch, void *work);
extern s32 fn_803C5588(s32 patid, s32 fid, char *fname, s32 *ofs, s32 *nsct, s32 *a);
/* the seamless loop (lsc.c) */
extern s32 fn_803C81E4(void *sjsl);
extern void fn_803C8294(void *sjsl);
extern void *LSC_Create(SJ sj);
extern void fn_803C86EC(void *sjsl, void *stm);
extern void fn_803C86F4(void *sjsl);
extern SJ fn_803CA96C(void *buf, s32 size, s32 f);

extern AdxtObj lbl_805A5868[16];
extern s32 lbl_805A585C;
extern s32 lbl_805A5864;

void adxt_GetTime(ADXT adxt, s32 *ntime, s32 *tunit);
void fn_803C1F40(ADXT adxt);
void adxt_Destroy(ADXT adxt);
ADXT adxt_Create(s32 nch, void *work, s32 worksize);
void adxt_ExecHndl(ADXT adxt);
void fn_803C3240(ADXT adxt);
void adxt_stat_decinfo(ADXT adxt);
void fn_803C3694(s32 obj);
void fn_803C3980(ADXT adxt);
void adxt_trap_entry(ADXT adxt);
void fn_803C3BAC(s32 obj);
void fn_803C0F30(ADXT adxt, s32 v);
void fn_803C156C(ADXT adxt, s32 vol);
void fn_803C165C(ADXT adxt, s32 ch, s32 pan);
void fn_803C116C(ADXT adxt, s32 *a, s32 *b);
void fn_803C1170(ADXT adxt, s32 a, s32 b);
s32 fn_803C1780(ADXT adxt);
s32 fn_803C1EE8(ADXT adxt);


void (*lbl_805AB578)(ADXT adxt, s32 sfreq, s32 nch, s32 nsmpl);
s32 lbl_805AB57C;
s32 lbl_805AB580;
s32 lbl_805AB584;

/* Never called, so the linker drops it; it gives the .bss objects retail's order (GC/2.7 lays them
 * out in the order the code first uses them). */
static void adxt_exec_order(void) {
    lbl_805AB578 = NULL;
    lbl_805AB57C = 0;
    lbl_805AB580 = 0;
    lbl_805AB584 = 0;
}

void fn_803C2300(ADXT adxt, const char *fname, s32 a, s32 b, s32 c);

void fn_803C2D44(ADXT adxt, const char *fname) {
    fn_803BC1F4();
    if (adxt == NULL || fname == NULL) {
        fn_803BD09C("E02080807 adxt_StartFnameRange: parameter error");
    } else {
        fn_803C1F40(adxt);
        strcpy(adxt->fac, fname);
        adxt->fb0 = adxt->fac;
        adxt->fb4 = 0;
        adxt->fb8 = 0;
        adxt->fbc = 0xFFFFF;
        adxt->stat = 1;
        adxt->fa8 = 1;
        adxt->f02 = 0;
        fn_803C0F30(adxt, 0);
    }
    fn_803BC1F0();
}

void fn_803C2DF0(ADXT adxt, s32 patid, s32 fid) {
    char buf[0x10];
    s32 ofs;
    s32 b;
    s32 a;

    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080811 adxt_StartAfs: parameter error");
    } else {
        fn_803C1F40(adxt);
        if (fn_803C5588(patid, fid, adxt->fac, &ofs, &a, &b) == 0) {
            if (adxt->f08 == NULL) {
                fn_803BCB40(patid, fid, buf, 0x10);
                fn_803BD01C("E8101202 adxt_StartAfs: can't open ", buf);
                adxt->errcode = -1;
                adxt->stat = 6;
            } else {
                adxt->fb0 = adxt->fac;
                adxt->fb4 = ofs;
                adxt->fb8 = a;
                adxt->fbc = b;
                adxt->stat = 1;
                adxt->fa8 = 1;
                adxt->f02 = 1;
                fn_803C0F30(adxt, 0);
            }
        }
    }
    fn_803BC1F0();
}

inline void adxt_ClearObuf(ADXT adxt) {
    SjChunk ck;
    s32 len;
    SJ sj;
    s32 i;
    s32 nch;

    nch = fn_803C1780(adxt);
    len = adxt->f48 * nch * 2;
    for (i = 0; i < nch; i++) {
        sj = adxt->sjo[i];
        sj->vtbl->f18(sj, 0, len, &ck);
        memset(ck.data, 0, ck.len);
        sj->vtbl->f20(sj, 1, &ck);
    }
}

inline s32 adxt_ObufEmpty(ADXT adxt) {
    s32 nch;
    s32 i;

    nch = fn_803B66B4(adxt->sjd);
    lbl_805AB584 = nch;
    for (i = 0; i < nch; i++) {
        lbl_805AB580 = adxt->sjo[i]->vtbl->f24(adxt->sjo[i], 1);
        if (lbl_805AB580 >= 0x40) {
            break;
        }
    }
    return i == nch;
}

/* The prepared state's start check (adxt_ExecHndl, stat 2). An inline function of its own: its
 * locals are coloured ahead of the function's, which gives retail's rna r28 / sjd r27; sjd is
 * declared first and rna loaded first. */
inline void adxt_exec_prep(ADXT adxt) {
    void *sjd;
    void *rna;
    s32 n;
    s32 m;
    s32 lim;
    s32 len;

    rna = adxt->rna;
    sjd = adxt->sjd;
    n = fn_803C4954(rna);
    m = fn_803C4934(rna);
    len = adxt->f48 * 2;
    lim = (len < 0x4000) ? len : 0x4000;
    if (n >= lim || m <= fn_803B666C(sjd) || fn_803B7460(adxt->sjd) == 3) {
        if (adxt->f70 == 0) {
            if (adxt->f72 == 0) {
                fn_803C4974(rna, 1);
                adxt->f9c = 0;
                adxt->fa0 = lbl_805A5864;
            }
            adxt->stat = 3;
        }
        adxt->f71 = 1;
    }
}

void adxt_ExecHndl(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080842 adxt_ExecHndl: parameter error");
        return;
    }
    if (adxt->stat == 3) {
        if (adxt->f6c == 0 && fn_803B675C(adxt->sjd) >= adxt->fc0) {
            fn_803B6730(adxt->sjd, -1);
        }
        if (fn_803B7460(adxt->sjd) == 3) {
            if (adxt_ObufEmpty(adxt)) {
                fn_803C4994(adxt->rna, 0);
                adxt->stat = 4;
            }
        }
    } else if (adxt->stat == 1) {
        adxt_stat_decinfo(adxt);
    } else if (adxt->stat == 2) {
        adxt_exec_prep(adxt);
        if (fn_803B7460(adxt->sjd) == 3) {
            adxt_ClearObuf(adxt);
        }
    } else if (adxt->stat == 4) {
        lbl_805AB57C = fn_803C4954(adxt->rna);
        if (fn_803C4954(adxt->rna) <= 0) {
            fn_803C4974(adxt->rna, 0);
            adxt->stat = 5;
        }
    }
    if (adxt->f08 != NULL && fn_803C1EE8(adxt) != 0) {
        switch (adxt->f02) {
        case 0:
        case 1:
            if (fn_803C0294(adxt->f08) == 3) {
                fn_803B73EC(adxt->sjd);
            }
            break;
        case 2:
            fn_803B73EC(adxt->sjd);
            break;
        case 3:
            break;
        }
    }
    if (adxt->f08 != NULL && fn_803C0294(adxt->f08) == 4) {
        adxt->errcode = -1;
        adxt->stat = 6;
    }
    if (adxt->sjsl != NULL && fn_803C81E4(adxt->sjsl) == 3) {
        adxt->errcode = -1;
        adxt->stat = 6;
    }
}

void fn_803C3240(ADXT adxt) {
    fn_803BC1F4();
    adxt_ExecHndl(adxt);
    fn_803BC1F0();
}

void adxt_stat_decinfo(ADXT adxt) {
    void *sjd = adxt->sjd;
    s32 a = 0;
    s32 b = 0;
    char buf[0x20];
    s32 bps;
    void *p;
    s32 sfreq;
    s32 hdr;
    s32 m;
    s32 x;
    s32 nch;
    s32 nsmpl;

    if ((adxt->f02 == 0 || adxt->f02 == 1) && adxt->fa8 == 1) {
        if (fn_803C0294(adxt->f08) == 2) {
            return;
        }
        if ((SJ)adxt->f10 != NULL) {
            ((SJ)adxt->f10)->vtbl->f14((SJ)adxt->f10);
        }
        fn_803C2300(adxt, adxt->fb0, adxt->fb4, adxt->fb8, adxt->fbc);
        adxt->fa8 = 0;
    }
    x = fn_803B7460(sjd);
    if (x == 2) {
        nch = fn_803B66B4(sjd);
        if (nch > adxt->nch) {
            fn_803BCB40(nch, adxt->nch, buf, 0x10);
            fn_803BD01C("E9081001 adxt_stat_decinfo: can't play this number of channels", buf);
            fn_803C1F40(adxt);
            return;
        }
        sfreq = fn_803B66D8(sjd);
        hdr = fn_803B6624(sjd);
        if (hdr > 0) {
            adxt->f48 = sfreq / adxt->svrfreq * 3;
        } else {
            adxt->f48 = sfreq / adxt->svrfreq * 3 / 2;
        }
        m = fn_803B666C(sjd) * 2;
        adxt->f48 = (adxt->f48 + m) / m * m;
        fn_803B7410(sjd, adxt->f48);
        if (hdr > 0) {
            if (adxt->f02 == 2) {
                adxt->f50 = 0;
            } else {
                x = fn_803B6584(sjd);
                adxt->f50 = 0x800 - x % 0x800;
                m = (x + 0x7FF) / 0x800;
                adxt->f50 = adxt->f50 % 0x800;
                adxt->f8c = m;
                fn_803BFFF0(adxt->f08, m);
                fn_803C000C(adxt->f08, (void (*)(s32))fn_803C3980, (s32)adxt);
            }
            fn_803B65A8(sjd);
            adxt->f90 = fn_803B6600(sjd);
            fn_803B6730(sjd, adxt->f90);
            fn_803B6720(sjd, 0);
            fn_803B6728(sjd, 0);
            fn_803B6738(sjd, fn_803C3BAC, (s32)adxt);
        } else {
            if (adxt->f08 != NULL) {
                fn_803BFFF0(adxt->f08, 0x7FFFFFFF);
            }
            fn_803B6730(sjd, fn_803B6648(sjd));
            fn_803B6720(sjd, 0);
            fn_803B6728(sjd, 0);
            fn_803B6738(sjd, fn_803C3694, (s32)adxt);
        }
        sfreq = fn_803B66D8(sjd);
        nch = fn_803B66B4(sjd);
        nsmpl = fn_803B6648(sjd);
        bps = fn_803B6690(sjd);
        fn_803C4870(adxt->rna, bps);
        fn_803C48D4(adxt->rna, sfreq);
        fn_803C48F4(adxt->rna, nch);
        fn_803C484C(adxt->rna, nsmpl);
        fn_803C156C(adxt, adxt->outvol);
        fn_803C116C(adxt, &a, &b);
        if (a != 0 || b != 0) {
            fn_803C1170(adxt, a, b);
        }
        if (fn_803B66B4(adxt->sjd) == 1) {
            fn_803C165C(adxt, 0, adxt->outpan[0]);
        } else {
            fn_803C165C(adxt, 0, adxt->outpan[0]);
            fn_803C165C(adxt, 1, adxt->outpan[1]);
        }
        if (adxt->f74 != NULL) {
            fn_803BBFE0(adxt->f74, sfreq);
        }
        if (fn_803B66FC(sjd) == 2) {
            p = fn_803B64AC(sjd);
            fn_803C4828(adxt->rna, p);
        }
        fn_803C4994(adxt->rna, 1);
        if (lbl_805AB578 != NULL) {
            lbl_805AB578(adxt, sfreq, nch, nsmpl);
        }
        adxt->stat = 2;
    } else if (x == 4) {
        adxt->stat = 6;
    }
}

void fn_803C3694(s32 obj) {
    ADXT adxt = (ADXT)obj;
    void *sjd = adxt->sjd;
    SJ sj = adxt->sji;
    SjChunk ck1;
    SjChunk ck3;
    SjChunk ck2;
    SjChunk ck4;
    s16 ofs1;
    s16 ofs2;
    s32 ofs;
    s32 r1;
    s32 r2;
    s32 n2;

    if (adxt->f98 == 0) {
        return;
    }
    ofs2 = 0;
    sj->vtbl->f18(sj, 1, 0x7FFFFFFF, &ck1);
    sj->vtbl->f18(sj, 1, 0x7FFFFFFF, &ck2);
    if (fn_803BC334(ck1.data, ck1.len, &ofs1) != 0) {
        fn_803C0F30(adxt, 0);
        sj->vtbl->f1c(sj, 1, &ck2);
        sj->vtbl->f1c(sj, 1, &ck1);
        return;
    }
    ofs = ofs1;
    r1 = fn_803BC868(ck1.data + ofs, ck1.len - ofs, &ofs1);
    if (r1 == 0) {
        r2 = -1;
    } else {
        r2 = fn_803BC868(ck2.data, ck2.len, &ofs2);
    }
    ofs += ofs1;
    n2 = ofs2;
    if (r1 != 0 && r2 != 0) {
        sj->vtbl->f1c(sj, 1, &ck2);
        sj->vtbl->f1c(sj, 1, &ck1);
        fn_803C0F30(adxt, 0);
        return;
    }
    if (r1 == 0) {
        sj->vtbl->f1c(sj, 1, &ck2);
        fn_803CAEE4(&ck1, ofs, &ck1, &ck3);
        sj->vtbl->f20(sj, 0, &ck1);
        sj->vtbl->f1c(sj, 1, &ck3);
    } else {
        sj->vtbl->f20(sj, 0, &ck1);
        fn_803CAEE4(&ck2, n2, &ck2, &ck4);
        sj->vtbl->f20(sj, 0, &ck2);
        sj->vtbl->f1c(sj, 1, &ck4);
    }
    adxt->fa4 += fn_803B6754(sjd);
    fn_803B736C(sjd);
    fn_803B73A4(sjd);
    fn_803B67C0(sjd);
    if (fn_803B7460(sjd) != 2) {
        fn_803C0F30(adxt, 0);
        return;
    }
    fn_803B7410(sjd, adxt->f48);
    fn_803B6730(sjd, fn_803B6648(sjd));
    fn_803B6720(sjd, 0);
    fn_803B6728(sjd, 0);
}

void fn_803C3980(ADXT adxt) {
    void *stm = adxt->f08;
    void *sjd = adxt->sjd;
    s32 n;

    if (stm == NULL || sjd == NULL) {
        return;
    }
    n = fn_803B65CC(sjd);
    if (adxt->f6c == 0) {
        if (fn_803B675C(adxt->sjd) >= adxt->fc0) {
            fn_803B6730(adxt->sjd, -1);
        }
        fn_803BFFF0(adxt->f08, 0x7FFFFFFF);
    } else {
        fn_803C0274(stm, n / 0x800);
    }
}

void adxt_trap_entry(ADXT adxt) {
    void *sjd = adxt->sjd;
    SJ sj = adxt->sji;
    SjChunk ck;
    s32 a;
    s32 b;
    s32 c;

    a = fn_803B6600(sjd);
    b = fn_803B65CC(sjd);
    c = fn_803B65A8(sjd);
    if ((adxt->f02 == 2 || adxt->f02 == 3) && adxt->f6c == 0) {
        fn_803B6730(adxt->sjd, -1);
        return;
    }
    sj->vtbl->f18(sj, 1, adxt->f50, &ck);
    if (ck.len < adxt->f50) {
        fn_803BD09C("E8101201 adxt_trap_entry: not enough data");
    }
    sj->vtbl->f20(sj, 0, &ck);
    fn_803B6728(sjd, 0);
    fn_803B6730(sjd, adxt->f90 = c - a);
    fn_803B6720(sjd, b);
    fn_803B674C(sjd, a);
    if (adxt->f02 == 2) {
        sj->vtbl->f14(sj);
        sj->vtbl->f18(sj, 1, b, &ck);
        sj->vtbl->f20(sj, 0, &ck);
    }
    fn_803B6464(sjd);
    adxt->f4c++;
}

void fn_803C3BAC(s32 obj) {
    ADXT adxt = (ADXT)obj;
    void *sjd = adxt->sjd;
    s32 a;
    s32 b;
    s32 c;

    a = fn_803B6600(sjd);
    b = fn_803B65CC(sjd);
    c = fn_803B65A8(sjd);
    fn_803B6488(sjd);
    fn_803B6728(sjd, 0);
    fn_803B6730(sjd, adxt->f90 = c - a);
    fn_803B6720(sjd, b);
    fn_803B674C(sjd, a);
    fn_803B6738(sjd, (void (*)(s32))adxt_trap_entry, (s32)adxt);
}
