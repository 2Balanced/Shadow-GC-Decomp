/* CRI ADX: the ADXT API, 0x803C0A90-0x803C2D44 (rodata 0x805150D8-0x80515838, data
 * 0x80568C58-0x80568C60, bss 0x805AB520-0x805AB578): mono output and the volume, pan and balance
 * setters, silence insertion, the header checks, pause, error codes, the server, the time base,
 * stop, start from a stream joint, destroy and create. The rest of what wave 45 cut as adxt.c,
 * from 0x803C2D44 to 0x803C3C54, is a second translation unit, adxt_exec.c (see there).
 *
 * Built with cflags_cri_sf (no automatic inlining, wave 46): retail calls even empty functions
 * out of line (adxt_stat_decinfo calls fn_803C116C), and what it expands are the internal
 * adxt_<Name> functions behind the locked entry points, written here as inline functions. Their
 * "E0208xxxx adxt_<Name>: parameter error" messages are placed in .rodata where they are first
 * expanded, so the entry points the game does not link are kept as stand-ins (adxt_standin_*,
 * never called; the linker drops them) that give the messages their places; .rodata, .data and
 * .bss come out identical to retail's. Functions whose own message names them carry that name
 * (adxt_GetTime, adxt_Destroy, adxt_Create); the entry points keep their fn_ symbols.
 * NonMatching (38/39): adxt_GetTime (0x803C1978) has retail's code with its two pooled bases in
 * each other's saved registers (rodata r31 and bss r30 in retail; GC/2.7 hands the .bss base the
 * higher register in every function shape tried, also in small test units). Wave 47 (c2) traced
 * it with tools/alloctrace.py: both bases have 90+ neighbours and are pushed in the same pass, so
 * they are coloured by index, and GC/2.7 always numbers the .rodata base below the .bss base
 * (measured in test units: whichever section reaches its third object first, which section is
 * used first in the unit, statics, zero-initialised or extern-then-defined objects, a struct of
 * the statics, a local pointer to them: the order never changes). Retail's opposite order shows
 * in three CRI functions (this one, MPV_Init in mpv_lib.c, fn_8040543C in mwsfcre.c) and
 * nowhere else in CRI; no GC/2.7 source shape found reproduces it. The tail of the stat-5 branch
 * is *ntime + (f9c + 1), which retail adds in that order. */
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

s32 lbl_80568C58 = 25;
u32 lbl_80568C5C = 1;

s32 lbl_805AB520;
s32 lbl_805AB524;
s32 lbl_805AB528;
s32 lbl_805AB52C;
void (*lbl_805AB530)(ADXT adxt);
void (*lbl_805AB534)(ADXT adxt);
s32 lbl_805AB538;
s32 lbl_805AB53C[10];
float lbl_805AB564;
s32 lbl_805AB568[4];

/* Never called, so the linker drops it. With small data off GC/2.7 lays out uninitialised globals
 * in the order the code first uses them; this gives retail's order. */
static void adxt_order(void) {
    lbl_805AB520 = 0;
    lbl_805AB524 = 0;
    lbl_805AB528 = 0;
    lbl_805AB52C = 0;
    lbl_805AB530 = NULL;
    lbl_805AB534 = NULL;
    lbl_805AB538 = 0;
    lbl_805AB53C[0] = 0;
    *(s32 *)&lbl_805AB564 = 0;
    lbl_805AB568[0] = 0;
}

/* The internal functions behind the ADXT_ entry points. Each one checks its handle and reports
 * "adxt_<Name>: parameter error"; they are expanded into the locked entry points below, and the
 * messages land in .rodata where they are first expanded. */

inline void adxt_SetKeyString(ADXT adxt, const char *str) {
    if (adxt == NULL) {
        fn_803BD09C("E02080860 adxt_SetKeyString: parameter error");
    }
}

/* Stand-in for the unlinked ADXT_SetKeyString: never called, the linker drops it; it gives the
 * message its place at the start of .rodata. */
void adxt_standin_SetKeyString(ADXT adxt, const char *str) {
    fn_803BC1F4();
    adxt_SetKeyString(adxt, str);
    fn_803BC1F0();
}

inline s32 adxt_GetOutPan(ADXT adxt, s32 ch) {
    if (adxt == NULL) {
        fn_803BD09C("E02080826 adxt_GetOutPan: parameter error");
        return 0;
    }
    return adxt->outpan[ch];
}

inline void adxt_SetOutPan(ADXT adxt, s32 ch, s32 pan) {
    s32 dpan;
    s32 p;

    if (adxt == NULL) {
        fn_803BD09C("E02080825 adxt_SetOutPan: parameter error");
        return;
    }
    if (adxt->fa9 == 1) {
        dpan = (s16)fn_803B64B4(adxt->sjd, ch);
        if (dpan == -0x80) {
            dpan = 0;
        }
    } else {
        dpan = 0;
    }
    if (lbl_805A585C == 0) {
        if (pan == -0x80) {
            if (fn_803B66B4(adxt->sjd) == 2) {
                p = 15;
                if (ch == 0) {
                    p = -15;
                }
            } else {
                p = 0;
            }
            p += dpan;
        } else {
            p = pan + dpan;
        }
    } else {
        p = 0;
    }
    adxt->outpan[ch] = pan;
    if (ch < adxt->nch) {
        fn_803C4894(adxt->rna, ch, p);
    } else {
        fn_803BD09C("E8101208 adxt_SetOutPan: parameter error");
    }
}

inline s32 adxt_GetOutBalance(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080871 adxt_GetOutBalance: parameter error");
        return 0;
    }
    return adxt->outbal;
}

inline void adxt_SetOutBalance(ADXT adxt, s32 bal) {
    if (adxt == NULL) {
        fn_803BD09C("E02080870 adxt_SetOutBalance: parameter error");
        return;
    }
    if (bal < -15) {
        adxt->outbal = -15;
    } else if (bal > 15) {
        adxt->outbal = 15;
    } else {
        adxt->outbal = bal;
    }
    if (lbl_805A585C == 0) {
        fn_803C4890(adxt->rna, adxt->outbal);
    } else {
        fn_803C4890(adxt->rna, -0x80);
    }
}

void fn_803C0A90(s32 mono) {
    ADXT adxt;
    s32 i;
    s32 ch;

    lbl_805A585C = mono;
    for (i = 0; i < 16; i++) {
        adxt = &lbl_805A5868[i];
        if (adxt->used == 1) {
            for (ch = 0; ch < adxt->nch; ch++) {
                adxt_SetOutPan(adxt, ch, adxt_GetOutPan(adxt, ch));
            }
            adxt_SetOutBalance(adxt, adxt_GetOutBalance(adxt));
        }
    }
}

/* Pads the input with silent blocks of 18 bytes per channel (32 samples each). */
inline s32 adxt_InsertSilence(ADXT adxt, s32 nch, s32 nsmpl) {
    SjChunk ck;
    s32 len;
    SjChunk rest;
    SJ sj;
    s32 n2;
    s32 n1;
    s32 blk;

    sj = adxt->sji;
    if (sj == NULL) {
        return 0;
    }
    blk = nch * 18;
    len = nsmpl / 32 * blk;
    sj->vtbl->f18(sj, 0, len, &ck);
    n1 = blk * (ck.len / blk);
    memset(ck.data, 0, n1);
    fn_803CAEE4(&ck, n1, &ck, &rest);
    sj->vtbl->f20(sj, 1, &ck);
    sj->vtbl->f1c(sj, 0, &rest);
    len -= n1;
    sj->vtbl->f18(sj, 0, len, &ck);
    n2 = blk * (ck.len / blk);
    memset(ck.data, 0, n2);
    fn_803CAEE4(&ck, n2, &ck, &rest);
    sj->vtbl->f20(sj, 1, &ck);
    sj->vtbl->f1c(sj, 0, &rest);
    return (n1 + n2) / blk * 32;
}

s32 fn_803C0C78(ADXT adxt, s32 nch, s32 nsmpl) {
    s32 ret;

    fn_803BC1F4();
    ret = adxt_InsertSilence(adxt, nch, nsmpl);
    fn_803BC1F0();
    return ret;
}

s32 fn_803C0E10(u8 *hdr, s32 len, s32 *hdrlen) {
    if (len < 2) {
        return 0;
    }
    if (*(u16 *)hdr != 0x8001) {
        return 0;
    }
    *hdrlen = len;
    return 1;
}

s32 fn_803C0E40(u8 *hdr, s32 len, s32 *hdrlen) {
    s32 sfreq;
    s32 nsmpl;
    s32 blksmpl;
    s16 hlen;
    s8 type;
    s8 nbits;
    s8 blklen;
    s8 nch;

    if (len < 2) {
        return 0;
    }
    if (*(u16 *)hdr != 0x8000) {
        return 0;
    }
    if (fn_803BC778(hdr, len, &hlen, &type, &nbits, &blklen, &nch, &sfreq, &nsmpl, &blksmpl) < 0) {
        return 0;
    }
    *hdrlen = hlen;
    return 1;
}

/* Stand-ins for two unlinked entry points (never called; they give their messages their place). */
void adxt_standin_SetCbDec(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E04041902 ADXT_SetCbDec: parameter error");
    }
}

s32 adxt_standin_GetDecDtLen(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E04041901 adxt_GetDecDtLen: parameter error");
        return -1;
    }
    return 0;
}

s32 fn_803C0ED4(ADXT adxt) {
    s32 n;

    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080818 adxt_GetDecNumSmpl: parameter error");
        n = -1;
    } else {
        n = fn_803B6754(adxt->sjd);
    }
    fn_803BC1F0();
    return n;
}

void fn_803C0F30(ADXT adxt, s32 v) {
    fn_803BC1F4();
    adxt->f98 = v;
    if (adxt->sjd != NULL) {
        fn_803B6744(adxt->sjd, v);
    }
    fn_803BC1F0();
}

void fn_803C0F84(ADXT adxt, s32 v) {
    fn_803BC1F4();
    adxt->f88 = v;
    fn_803BC1F0();
}

/* The server loop over the handles, a helper of its own: written in place, GC/2.7 swaps the
 * counter's and the table pointer's saved registers. */
inline void adxt_ExecAll(void) {
    s32 i;

    for (i = 0; i < 16; i++) {
        if (lbl_805A5868[i].used == 1) {
            fn_803C3240(&lbl_805A5868[i]);
        }
    }
}

inline void adxt_ExecServer(void) {
    fn_803BC1F4();
    fn_803BC218();
    if (lbl_805AB524 != 0) {
        fn_803BC1F8();
    } else {
        lbl_805AB524 = 1;
        fn_803BC1F8();
        fn_803B6764();
        lbl_805AB524 = 2;
        adxt_ExecAll();
        lbl_805AB524 = 3;
        fn_803C4914();
        lbl_805AB524 = 0;
    }
    fn_803BC1F0();
}

/* Re-reads the playback time and keeps it as a sample count at the server frequency. */
inline void adxt_SyncTime(ADXT adxt) {
    s32 ntime;
    s32 tunit;
    s32 save;

    save = lbl_805AB520;
    lbl_805AB520 = 0;
    adxt_GetTime(adxt, &ntime, &tunit);
    lbl_805AB520 = save;
    adxt->f9c = (float)lbl_805AB568[0] * ((float)ntime / (float)tunit);
}

s32 fn_803C0FC4(ADXT adxt, s32 mode) {
    s32 ret;

    fn_803BC1F4();
    if (adxt->f72 == 0) {
        ret = 0;
    } else {
        ret = fn_803C4850(adxt->rna, mode);
        adxt_ExecServer();
        adxt_SyncTime(adxt);
        adxt->fa0 = lbl_805A5864;
    }
    fn_803BC1F0();
    return ret;
}

/* Stand-in for the unlinked adxt_GetStatPause entry point. */
s32 adxt_standin_GetStatPause(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080847 adxt_GetStatPause: parameter error");
        return 0;
    }
    return adxt->f72;
}

void fn_803C1134(ADXT adxt) {
    fn_803BC1F4();
    fn_803B73EC(adxt->sjd);
    fn_803BC1F0();
}

void fn_803C116C(ADXT adxt, s32 *a, s32 *b) {
}

void fn_803C1170(ADXT adxt, s32 a, s32 b) {
}

void fn_803C1174(ADXT adxt, s32 sw) {
    s32 stat;

    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080846 adxt_Pause: parameter error");
    } else {
        stat = adxt->stat;
        if (sw != adxt->f72) {
            fn_803BC218();
            adxt->f72 = sw;
            if (stat == 3 || stat == 4) {
                if (sw == 1) {
                    fn_803C4974(adxt->rna, 0);
                } else {
                    fn_803C4974(adxt->rna, 1);
                    adxt->fa0 = lbl_805A5864;
                }
                adxt_SyncTime(adxt);
            }
            fn_803BC1F8();
        }
    }
    fn_803BC1F0();
}

/* Stand-ins for five unlinked entry points. */
s32 adxt_standin_IsReadyPlayStart(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080831 adxt_IsReadyPlayStart: parameter error");
        return 0;
    }
    return adxt->stat == 3;
}

void adxt_standin_SetWaitPlayStart(ADXT adxt, s32 sw) {
    if (adxt == NULL) {
        fn_803BD09C("E02080830 adxt_SetWaitPlayStart: parameter error");
        return;
    }
    adxt->f6c = sw;
}

SJ adxt_standin_GetInputSj(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080833 adxt_GetInputSj: parameter error");
        return NULL;
    }
    return adxt->sji;
}

void adxt_standin_SetLpFlg(ADXT adxt, s32 sw) {
    if (adxt == NULL) {
        fn_803BD09C("E02080828 adxt_SetLpFlg: parameter error");
        return;
    }
    adxt->f70 = sw;
}

s32 adxt_standin_GetLpCnt(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080829 adxt_GetLpCnt: parameter error");
        return -1;
    }
    return adxt->f4c;
}

void fn_803C12D0(ADXT adxt) {
    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080844 adxt_ClearErrCode: parameter error");
    } else {
        adxt->errcode = 0;
        adxt->f64 = 0;
        adxt->f68 = 0;
        adxt->f6a = 0;
    }
    fn_803BC1F0();
}

s32 fn_803C132C(ADXT adxt) {
    s32 code;

    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080843 adxt_GetErrCode: parameter error");
        code = -1;
    } else {
        code = adxt->errcode;
    }
    fn_803BC1F0();
    return code;
}

inline s32 adxt_GetStat(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080814 adxt_GetStat: parameter error");
        return -1;
    }
    return adxt->stat;
}

inline s32 adxt_GetNumChan(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080820 adxt_GetNumChan: parameter error");
        return -1;
    }
    if (adxt->stat >= 2) {
        return fn_803B66B4(adxt->sjd);
    }
    return 0;
}

inline s32 adxt_GetSfreq(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080819 adxt_GetSfreq: parameter error");
        return -1;
    }
    if (adxt->stat >= 2) {
        return fn_803B66D8(adxt->sjd);
    }
    return 0;
}

inline s32 adxt_GetNumSmplObuf(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080837 adxt_GetNumSmplObuf: parameter error");
        return -1;
    }
    if (adxt->sjo[0] != NULL) {
        return adxt->sjo[0]->vtbl->f24(adxt->sjo[0], 1) / 2;
    }
    return 0;
}

/* Stand-ins for the unlinked entry points between here and adxt_SetSvrFreq; besides their own
 * messages they expand the four internal functions above, which places those messages too. */
s32 adxt_standin_IsCompleted(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080802 adxt_IsCompleted: parameter error");
        return 0;
    }
    return adxt->stat == 5;
}

s32 adxt_standin_IsIbufSafety(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080836 ADXT_IsIbufSafety: parameter error");
        return 0;
    }
    return (float)adxt->f4c > 0.0f;
}

float adxt_standin_GetIbufRemainTime(ADXT adxt) {
    s32 n;

    if (adxt == NULL) {
        fn_803BD09C("E02080835 adxt_GetIbufRemainTime: parameter error");
        return -1.0f;
    }
    n = adxt_GetStat(adxt);
    n += adxt_GetNumChan(adxt);
    n += adxt_GetSfreq(adxt);
    n += adxt_GetNumSmplObuf(adxt);
    return n;
}

s32 adxt_standin_GetNumSctIbuf(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080834 adxt_GetNumSctIbuf: parameter error");
        return -1;
    }
    return adxt->f48;
}

void adxt_standin_SetReloadSct(ADXT adxt, s32 n) {
    if (adxt == NULL) {
        fn_803BD09C("E02080839 adxt_SetReloadSct: parameter error");
        return;
    }
    adxt->f3e = n;
}

void adxt_standin_ResetReloadTime(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E03111501 adxt_ResetReloadTime: parameter error");
        return;
    }
    adxt->f3e = adxt->f3c * 0.85f;
}

void adxt_standin_SetReloadTime(ADXT adxt, s32 n) {
    if (adxt == NULL) {
        fn_803BD09C("E02080838 adxt_SetReloadTime: parameter error");
        return;
    }
    adxt->f3e = n;
}

void fn_803C1380(void) {
    adxt_ExecServer();
}

void fn_803C1438(ADXT adxt, u8 v) {
    fn_803BC1F4();
    adxt->f6d = v;
    fn_803BC1F0();
}

void fn_803C1478(ADXT adxt, s32 freq) {
    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080840 adxt_SetSvrFreq: parameter error");
    } else {
        adxt->svrfreq = freq;
        lbl_805AB52C = freq;
    }
    fn_803BC1F0();
}

void fn_803C14D8(s32 freq) {
    fn_803BC1F4();
    lbl_805AB528 = freq;
    lbl_805AB52C = freq;
    fn_803BC1F0();
}

s32 fn_803C1518(ADXT adxt) {
    s32 vol;

    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080824 adxt_GetOutVol: parameter error");
        vol = 0;
    } else {
        vol = adxt->outvol;
    }
    fn_803BC1F0();
    return vol;
}

void fn_803C156C(ADXT adxt, s32 vol) {
    s32 dvol;

    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080823 adxt_SetOutVol: parameter error");
    } else {
        adxt->outvol = vol;
        if (adxt->fa9 == 1) {
            dvol = (s16)fn_803B6524(adxt->sjd);
        } else {
            dvol = 0;
        }
        fn_803C48B4(adxt->rna, adxt->outvol + dvol);
    }
    fn_803BC1F0();
}

s32 fn_803C15F4(ADXT adxt, s32 ch) {
    s32 pan;

    fn_803BC1F4();
    pan = adxt_GetOutPan(adxt, ch);
    fn_803BC1F0();
    return pan;
}

void fn_803C165C(ADXT adxt, s32 ch, s32 pan) {
    fn_803BC1F4();
    adxt_SetOutPan(adxt, ch, pan);
    fn_803BC1F0();
}

/* Stand-ins for two unlinked entry points. */
s32 adxt_standin_GetFmtBps(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080821 adxt_GetFmtBps: parameter error");
        return -1;
    }
    return fn_803B6690(adxt->sjd);
}

s32 adxt_standin_GetHdrLen(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080822 adxt_GetHdrLen: parameter error");
        return -1;
    }
    return fn_803B6624(adxt->sjd);
}

s32 fn_803C1780(ADXT adxt) {
    s32 n;

    fn_803BC1F4();
    n = adxt_GetNumChan(adxt);
    fn_803BC1F0();
    return n;
}

s32 fn_803C17F4(ADXT adxt) {
    s32 n;

    fn_803BC1F4();
    n = adxt_GetSfreq(adxt);
    fn_803BC1F0();
    return n;
}

s32 fn_803C1868(ADXT adxt) {
    s32 n;

    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080817 adxt_GetNumSmpl: parameter error");
        n = -1;
    } else if (adxt->stat >= 2) {
        n = fn_803B6648(adxt->sjd);
    } else {
        n = 0;
    }
    fn_803BC1F0();
    return n;
}

s32 fn_803C18DC(ADXT adxt) {
    s32 tunit;
    s32 ntime;
    s32 t;

    fn_803BC1F4();
    adxt_GetTime(adxt, &ntime, &tunit);
    t = 100.0f * ((float)ntime / (float)tunit);
    fn_803BC1F0();
    return t;
}

/* The playback time of the decoded samples, before the time-base correction. */
inline void adxt_GetTimeRaw(ADXT adxt, s32 *ntime, s32 *tunit) {
    s32 n;

    if (adxt->stat == 3 || adxt->stat == 4) {
        *tunit = fn_803B66D8(adxt->sjd);
        n = fn_803B6754(adxt->sjd);
        *ntime = adxt->fa4 + (n - (fn_803C4954(adxt->rna) + adxt_GetNumSmplObuf(adxt)));
    } else if (adxt->stat == 5) {
        *ntime = fn_803B6648(adxt->sjd);
        *tunit = fn_803B66D8(adxt->sjd);
        *ntime = *ntime * (16 / fn_803B6690(adxt->sjd));
        *ntime = *ntime + adxt->fa4;
    } else {
        *ntime = 0;
        *tunit = 1;
    }
    *ntime = *ntime + adxt->f88;
    if (*ntime < 0) {
        *ntime = 0;
    }
}

void adxt_GetTime(ADXT adxt, s32 *ntime, s32 *tunit) {
    s32 t;
    s32 u;
    s32 save;

    if (adxt == NULL || ntime == NULL || tunit == NULL) {
        fn_803BD09C("E02080815 adxt_GetTime: parameter error");
        return;
    }
    if (lbl_805AB520 == 0) {
        adxt_GetTimeRaw(adxt, ntime, tunit);
        return;
    }
    lbl_805AB564 = 0.0f;
    if (adxt->stat == 3 || adxt->stat == 4) {
        if (adxt->f72 == 0) {
            *ntime = adxt->f9c + (lbl_805A5864 - adxt->fa0) * 100;
        } else {
            *ntime = adxt->f9c;
        }
        adxt_GetTimeRaw(adxt, &t, &u);
        lbl_805AB564 = 1000.0f * ((float)t / (float)u - (float)*ntime / (float)lbl_805AB568[0]);
        if (lbl_805AB564 > 60.0f || lbl_805AB564 < -60.0f) {
            if (lbl_80568C5C == 1) {
                save = lbl_805AB520;
                lbl_805AB520 = 0;
                adxt_GetTime(adxt, &t, &u);
                lbl_805AB520 = save;
                lbl_805AB538++;
            }
            adxt->f9c = (float)lbl_805AB568[0] * ((float)t / (float)u);
            adxt->fa0 = lbl_805A5864;
        }
    } else if (adxt->stat == 5) {
        t = fn_803B6648(adxt->sjd);
        u = fn_803B66D8(adxt->sjd);
        t = t * (16 / fn_803B6690(adxt->sjd));
        *ntime = (float)lbl_805AB568[0] * ((float)t / (float)u);
        *ntime = *ntime + (adxt->f9c + 1);
    } else {
        *ntime = 0;
    }
    *ntime = *ntime + adxt->f88;
    *tunit = lbl_805AB568[0];
}

void fn_803C1E90(ADXT adxt, s32 *ntime, s32 *tunit) {
    fn_803BC1F4();
    adxt_GetTime(adxt, ntime, tunit);
    fn_803BC1F0();
}

s32 fn_803C1EE8(ADXT adxt) {
    s32 stat;

    fn_803BC1F4();
    stat = adxt_GetStat(adxt);
    fn_803BC1F0();
    return stat;
}

inline void adxt_StopNoLsc(ADXT adxt) {
    SJ sj;

    fn_803BC218();
    fn_803C4994(adxt->rna, 0);
    fn_803C4974(adxt->rna, 0);
    fn_803B736C(adxt->sjd);
    if (adxt->f02 == 2 && adxt->sji != NULL) {
        sj = adxt->sji;
        adxt->sji = NULL;
        sj->vtbl->f0c(sj);
    }
    if (adxt->f74 != NULL) {
        fn_803BBFE8(adxt->f74);
    }
    adxt->sji = NULL;
    adxt->stat = 0;
    adxt->fa8 = 0;
    fn_803BC1F8();
}

inline void adxt_Stop(ADXT adxt) {
    if (adxt == NULL) {
        fn_803BD09C("E02080813 adxt_Stop: parameter error");
        return;
    }
    if (adxt->f08 != NULL) {
        fn_803C03E4(adxt->f08);
    }
    fn_803BC218();
    if (adxt->f02 == 4) {
        fn_803C8294(adxt->sjsl);
        if (adxt->sji != NULL) {
            adxt->sji->vtbl->f14(adxt->sji);
        }
    }
    adxt_StopNoLsc(adxt);
    fn_803BC1F8();
}

void fn_803C1F40(ADXT adxt) {
    fn_803BC1F4();
    adxt_Stop(adxt);
    fn_803BC1F0();
}

void fn_803C2048(ADXT adxt) {
    fn_803BC1F4();
    adxt_StopNoLsc(adxt);
    fn_803BC1F0();
}

/* The common part of starting from a stream joint. */
inline void adxt_StartSjSub(ADXT adxt, SJ sj) {
    s32 i;

    for (i = 0; i < adxt->nch; i++) {
        adxt->sjo[i]->vtbl->f14(adxt->sjo[i]);
    }
    fn_803B7438(adxt->sjd, sj);
    adxt->sji = sj;
    fn_803B73A4(adxt->sjd);
    adxt->stat = 1;
    adxt->f4c = 0;
    adxt->f71 = 0;
    adxt->f8c = 0x7FFFFFFF;
    adxt->f90 = -1;
    adxt->f9c = 0;
    adxt->fa4 = 0;
    adxt->fa0 = lbl_805A5864;
    adxt->fc0 = 0;
    if (adxt->f74 != NULL) {
        fn_803BBFF4(adxt->f74);
    }
}

void fn_803C20F0(ADXT adxt, SJ sj) {
    fn_803BC1F4();
    if (adxt == NULL || sj == NULL) {
        fn_803BD09C("E02080812 adxt_StartSj: parameter error");
    } else {
        adxt_Stop(adxt);
        fn_803BC218();
        adxt_StartSjSub(adxt, sj);
        adxt->f02 = 3;
        adxt->f98 = 1;
        if (adxt->sjd != NULL) {
            fn_803B6744(adxt->sjd, 1);
        }
        fn_803BC1F8();
    }
    fn_803BC1F0();
}

void fn_803C2300(ADXT adxt, const char *fname, s32 a, s32 b, s32 c) {
    fn_803BF924(adxt->f08, adxt->f3e << 11, adxt->f3c << 11);
    fn_803BFFF0(adxt->f08, lbl_80568C58);
    fn_803C000C(adxt->f08, NULL, 0);
    fn_803C0274(adxt->f08, 0);
    fn_803C00DC(adxt->f08);
    fn_803C03E4(adxt->f08);
    fn_803C04E8(adxt->f08, fname, a, b, c);
    fn_803C01D4(adxt->f08);
    adxt_StartSjSub(adxt, (SJ)adxt->f10);
}

void fn_803C2454(ADXT adxt, SJ sj) {
    s32 i;

    for (i = 0; i < adxt->nch; i++) {
        adxt->sjo[i]->vtbl->f14(adxt->sjo[i]);
    }
    fn_803B7438(adxt->sjd, sj);
    adxt->sji = sj;
    fn_803B73A4(adxt->sjd);
    adxt->stat = 1;
    adxt->f4c = 0;
    adxt->f71 = 0;
    adxt->f8c = 0x7FFFFFFF;
    adxt->f90 = -1;
    adxt->f9c = 0;
    adxt->fa4 = 0;
    adxt->fa0 = lbl_805A5864;
    adxt->fc0 = 0;
    if (adxt->f74 != NULL) {
        fn_803BBFF4(adxt->f74);
    }
}

inline void adxt_DestroyAll(void) {
    s32 i;

    for (i = 0; i < 16; i++) {
        if (lbl_805A5868[i].used == 1) {
            adxt_Destroy(&lbl_805A5868[i]);
        }
    }
}

void fn_803C2538(void) {
    fn_803BC1F4();
    adxt_DestroyAll();
    fn_803BC1F0();
}

void adxt_Destroy(ADXT adxt) {
    void *p;
    SJ sj;
    s32 i;

    if (adxt == NULL) {
        fn_803BD09C("E02080805 adxt_Destroy: parameter error");
        return;
    }
    if (lbl_805AB530 != NULL) {
        lbl_805AB530(adxt);
    }
    if (lbl_805AB534 != NULL) {
        lbl_805AB534(adxt);
    }
    if (adxt->used == 1) {
        adxt_Stop(adxt);
    }
    if (adxt->rna != NULL) {
        p = adxt->rna;
        adxt->rna = NULL;
        fn_803C49B4(p);
    }
    if (adxt->sjd != NULL) {
        p = adxt->sjd;
        adxt->sjd = NULL;
        fn_803B746C(p);
    }
    if (adxt->f08 != NULL) {
        p = adxt->f08;
        adxt->f08 = NULL;
        fn_803C000C(p, NULL, 0);
        fn_803C0744(p);
    }
    if (adxt->sjsl != NULL) {
        p = adxt->sjsl;
        adxt->sjsl = NULL;
        fn_803C86F4(p);
    }
    fn_803BC218();
    if ((SJ)adxt->f10 != NULL) {
        sj = (SJ)adxt->f10;
        adxt->f10 = 0;
        sj->vtbl->f0c(sj);
    }
    for (i = 0; i < adxt->nch; i++) {
        if (adxt->sjo[i] != NULL) {
            sj = adxt->sjo[i];
            adxt->sjo[i] = NULL;
            sj->vtbl->f0c(sj);
        }
        if (adxt->f78[i] != NULL) {
            sj = adxt->f78[i];
            adxt->f78[i] = NULL;
            sj->vtbl->f0c(sj);
        }
        if (adxt->f80[i] != NULL) {
            sj = adxt->f80[i];
            adxt->f80[i] = NULL;
            sj->vtbl->f0c(sj);
        }
    }
    if (adxt->f74 != NULL) {
        p = adxt->f74;
        adxt->f74 = NULL;
        fn_803BC1AC(p);
    }
    memset(adxt, 0, sizeof(AdxtObj));
    adxt->used = 0;
    fn_803BC1F8();
}

void fn_803C2860(ADXT adxt) {
    fn_803BC1F4();
    adxt_Destroy(adxt);
    fn_803BC1F0();
}

ADXT adxt_Create(s32 nch, void *work, s32 worksize) {
    ADXT adxt;
    u8 *buf;
    s32 size;
    s32 i;

    buf = (u8 *)(((u32)work + 0x3F) & ~0x3F);
    size = worksize - (buf - (u8 *)work);
    if (nch < 0 || work == NULL || worksize < 0) {
        fn_803BD09C("E02080804 adxt_Create: parameter error");
        return NULL;
    }
    for (i = 0; i < 16; i++) {
        if (lbl_805A5868[i].used == 0) {
            break;
        }
    }
    if (i == 16) {
        fn_803BD09C("E03100801 adxt_Create: Too many handles.\n");
        return NULL;
    }
    adxt = &lbl_805A5868[i];
    memset(adxt, 0, sizeof(AdxtObj));
    adxt->nch = nch;
    adxt->f20 = (s32)(buf + (nch * 0x3060 << 1));
    adxt->f24 = (size - (nch * 0x3060 << 1) - 0x124) / 0x800 * 0x800;
    adxt->f28 = 0x24;
    adxt->fac = (char *)(adxt->f20 + (adxt->f24 + adxt->f28));
    adxt->f2c = buf;
    adxt->f30 = 0x2000;
    adxt->f34 = 0x2060;
    adxt->sji = NULL;
    adxt->f10 = (s32)fn_803CA96C((void *)adxt->f20, adxt->f24, adxt->f28);
    if ((SJ)adxt->f10 == NULL) {
        adxt_Destroy(adxt);
        return NULL;
    }
    if ((adxt->f08 = fn_803C09D8((SJ)adxt->f10, 0)) == NULL) {
        adxt_Destroy(adxt);
        return NULL;
    }
    for (i = 0; i < nch; i++) {
        adxt->sjo[i] = fn_803CA96C((s16 *)adxt->f2c + adxt->f34 * i, adxt->f30 * 2, (adxt->f34 - adxt->f30) * 2);
        if (adxt->sjo[i] == NULL) {
            adxt_Destroy(adxt);
            return NULL;
        }
    }
    if ((adxt->sjd = fn_803B74C8((SJ)adxt->f10, nch, adxt->sjo)) == NULL) {
        adxt_Destroy(adxt);
        return NULL;
    }
    if ((adxt->rna = fn_803C49F8(adxt->sjo, nch, buf + nch * 0x40C0)) == NULL) {
        adxt_Destroy(adxt);
        return NULL;
    }
    if ((adxt->sjsl = LSC_Create((SJ)adxt->f10)) == NULL) {
        adxt_Destroy(adxt);
        return NULL;
    }
    fn_803C86EC(adxt->sjsl, adxt->f08);
    fn_803BC218();
    adxt->svrfreq = lbl_805AB528;
    adxt->f3c = adxt->f24 / 0x800;
    adxt->f3e = 0.85f * adxt->f3c;
    adxt->outvol = 0;
    for (i = 0; i < nch; i++) {
        adxt->outpan[i] = -0x80;
    }
    adxt->outbal = 0;
    adxt->f6c = 1;
    adxt->f54 = 0;
    adxt->f58 = 0;
    adxt->f5c = 0;
    adxt->errcode = 0;
    adxt->f64 = 0;
    adxt->f68 = 0;
    adxt->f6a = 0;
    adxt->f6d = 1;
    adxt->f72 = 0;
    adxt->f88 = 0;
    adxt->f98 = 0;
    if (adxt->sjd != NULL) {
        fn_803B6744(adxt->sjd, 0);
    }
    adxt->fa9 = 1;
    adxt->used = 1;
    fn_803BC1F8();
    return adxt;
}

ADXT fn_803C2CE4(s32 nch, void *work, s32 worksize) {
    ADXT adxt;

    fn_803BC1F4();
    adxt = adxt_Create(nch, work, worksize);
    fn_803BC1F0();
    return adxt;
}
