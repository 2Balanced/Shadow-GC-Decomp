/* CRI Sofdec SFD: the audio transfer module (ADX: it drives ADXT handles), error code group 0x0C
 * (0xFF000Cxx).
 *
 * 0x803ED5D8-0x803EEB60 (.rodata 0x80518560-0x805185C0: the module's 14-entry table, a zeroed
 * 0x12-byte record and the float constants of fn_803EEA04; .bss 0x805CA960-0x805CA988). The file
 * starts the SFD library: the MPV file before it ends with its constants at 0x80518558, and the
 * table at 0x80518560 lists fn_803EE974 (the init, last in the file) down to fn_803ED5D8. Built
 * with cflags_cri_sfdlib like the rest of the library (reverse definition order: the source starts
 * with the callbacks at the file's end). No hand-written assembly in it.
 *
 * What it does (wave 46): the handle keeps the module's work at +0x3448 (pointer at +0x2004): the
 * ADXT player, the SJ it feeds, a copy of the creation parameters set with fn_803EE9B0, the
 * current reader (+0x3C) and counters. The readers form a chain: fn_803EDED0 skips the zero
 * padding of the stream, fn_803EE000 finds the ADX header, fn_803EE174 skips the audio ahead of
 * the video start time, fn_803EE3F4 copies the rest into the SJ. fn_803EDD18 creates the player
 * and the SJ, fn_803ED928 frees them, fn_803EE504 is the per-frame server; fn_803EEA04 sets the
 * output volume from a 0..1000 scale (1000 = 0 dB).
 *
 * Status (wave 46, agent c5; Matching since wave 55): then 23/27 functions, .rodata in retail order (the table is
 * defined ahead of the zeroed record, which is declared extern at the top and defined at the end).
 * Levers found here: the header-frame info getter loads hn->frm and hn->work first (an inline
 * with both as locals); fn_803EEA04 needs '#pragma pool_data off' (retail reaches each constant
 * with its own lis) and the log result in a variable of its own; fn_803EE174's skip in the
 * negative branch is a variable declared last (it takes the freed register of the queue).
 * Open (registers only, shapes as retail): fn_803EDED0 (params coloured buf above out in retail),
 * fn_803EE000 (retail sets work/out/buf/hn aside before the loop locals), fn_803EE504 (retail
 * gives hn r31 above err and len) and fn_803EDD18 (work/player order and the SJ pointer kept out
 * of r3). .bss: lbl_805CA968 is 0x1C bytes (cleared as 7 words) where the split gives 0x20.
 * Wave 47 (agent c8, traced with tools/alloctrace.py): fn_803EDED0 walks a copy of the buffer
 * pointer (5 rows left: retail keeps len - 18 in the parameter's register, GC/2.7 makes the
 * difference a temporary of its own); fn_803EDD18 sets the work pointer through an inline
 * (SfdAdxWorkSet) and the player through SfdAdxSetup, which puts work in r30 and the player in r29
 * (11 rows left: the SJ pointer, which retail copies out of r3 with `mr.`).
 * Wave 52 (agent C4): fn_803EDED0 matches: the zero-padding loop is an inline (SfdAdxSkipPad)
 * whose counter is the caller's i reached through a pointer (colsim wanted the length parameter
 * numbered above the locals; the inline's own counter or a by-value length left 4-23 rows), and
 * the work pointer is read after `*out = 0` (retail's load waits for that store).
 * fn_803EE000 (28 -> 21 rows): the same work-after-store order, and the header search is an
 * inline (SfdAdxFindHdr) with its locals declared last-first, which gives retail's copied zeros
 * (`li r26,0; mr r25,r26; mr r24,r26`); left: hn, buf and the walking pointer's registers
 * (colsim: no single change; parameter orders of the inline change nothing).
 * probes/CRI_sfd_adx_W52C4*.py.
 * Wave 54 (agent C4): fn_803EE504 and fn_803EE000 match. fn_803EE504: the SJ reader's chunk is read
 * before the error test (retail loads it ahead of the branch); the handle needed one more
 * neighbour, which st2's call result through an identity inline gives (`(st2 = SfdAdxR(...)) != 0`,
 * which also keeps the store on st2's register); the status block is an inline of its own
 * (SfdAdxStat, locals work, adxt, st2, tst, st) so that its values are coloured before the other
 * expansions'. fn_803EE000: the header search writes its handle parameter (one more neighbour for
 * buf, now a second-pass node) and steps the caller's cursor through a pointer.
 * Wave 55 (agent C4): fn_803EDD18 matches and the file is Matching. Retail's `mr. r4,r3` was the
 * SJ passed as the second argument of fn_803C20F0 (adxt.c defines it as (adxt, sj); the local
 * prototype had one parameter), and the callback table is filled through a local pointer
 * (`cb = &hn->cbtab; hn->cb = cb; cb->...`: retail's r10 for the address, the stores still folded
 * onto hn). probes/CRI_sfd_adx_W55C4a..e.py.
 */
#include <CRI/c6.h>

/* The creation parameters (fn_803EE9B0 aligns the two buffers to 32 bytes). */
typedef struct SfdAdxCprm {
    s32 sjsize;         /* 0x00 */
    s32 x04;            /* 0x04 */
    void *sjbuf;        /* 0x08 */
    s32 nch;            /* 0x0C */
    s32 x10;            /* 0x10 */
    s32 worksize;       /* 0x14 */
    void *work;         /* 0x18 */
} SfdAdxCprm;

typedef struct SfdAdxHn SfdAdxHn;
typedef void (*SfdAdxReadFn)(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out);

typedef struct SfdAdxWork {
    void *adxt;         /* 0x00 */
    SfdSj *sj;          /* 0x04 */
    SfdAdxCprm cprm;    /* 0x08 */
    s32 time;           /* 0x24 */
    s32 unit;           /* 0x28 */
    s32 play;           /* 0x2C */
    s32 x30;            /* 0x30 */
    s32 start;          /* 0x34 */
    s32 skip;           /* 0x38 */
    SfdAdxReadFn read;  /* 0x3C */
    s32 x40;            /* 0x40 */
    s32 freq;           /* 0x44 */
    s32 total;          /* 0x48 */
    s32 x4c;            /* 0x4C */
} SfdAdxWork;

/* The audio info of the stream header (in the header frame at +0xD0C). */
typedef struct SfdAdxInfo {
    s32 valid;          /* 0x00 */
    s32 rate;           /* 0x04 */
    s32 x08;            /* 0x08 */
    s32 nch;            /* 0x0C */
    s32 sfreq;          /* 0x10 */
    s32 bits;           /* 0x14 */
} SfdAdxInfo;

typedef struct SfdAdxFrm {
    u8 pad0[0xD0C];
    SfdAdxInfo info;    /* 0xD0C */
} SfdAdxFrm;

typedef struct SfdAdxPair {
    s64 a;
    s64 b;
} SfdAdxPair;

typedef struct SfdAdxCb {
    void *x00;
    void *fn[5];
} SfdAdxCb;

typedef struct SfdAdxt {
    u8 pad0[0x0C];
    void *x0c;
} SfdAdxt;

struct SfdAdxHn {
    u8 pad0[0x48];
    s32 stat;           /* 0x48 */
    u8 pad1[0x50 - 0x4C];
    s32 x50;            /* 0x50 */
    u8 pad2[0x9B8 - 0x54];
    s64 x9b8;           /* 0x9B8 */
    s64 x9c0;           /* 0x9C0 */
    s64 total;          /* 0x9C8 */
    s64 x9d0;           /* 0x9D0 */
    s64 x9d8;           /* 0x9D8 */
    u8 pad3[0xD30 - 0x9E0];
    u8 que[0xF24 - 0xD30]; /* 0xD30 */
    s32 xf24;           /* 0xF24 */
    s32 xf28;           /* 0xF28 */
    u8 pad4[0x1020 - 0xF2C];
    u8 tst[0x2004 - 0x1020]; /* 0x1020 */
    SfdAdxWork *work;   /* 0x2004 */
    u8 pad5[0x200C - 0x2008];
    s32 x200c;          /* 0x200C */
    s32 x2010;          /* 0x2010 */
    u8 pad6[0x2114 - 0x2014];
    SfdAdxCb *cb;       /* 0x2114 */
    u8 pad7[0x3448 - 0x2118];
    SfdAdxWork adx;     /* 0x3448 */
    u8 pad8[0x34FC - 0x3498];
    SfdAdxCb cbtab;     /* 0x34FC */
    u8 pad9[0x3550 - 0x3514];
    SfdAdxFrm *frm;     /* 0x3550 */
};

typedef struct SfdAdxLib {
    u8 pad0[0x200];
    void *adxt;         /* 0x200 */
} SfdAdxLib;

s32 fn_803FC0D8(void *hn, s32 id);
void fn_803FC178(void *hn, s32 id, s32 v);
s32 fn_803F0924(void *hn);
s32 fn_803F068C(void *hn, s32 a, s32 b);
s32 fn_803FD0C0(void *hn, s32 *t, s32 *unit);
void fn_803FCEE8(void *hn, void *fn, s32 i);
void fn_803FC9F8(void *hn, s32 *num, s32 *rate);
s32 fn_80402344(s32 a, s32 b, s32 c);
s32 fn_803FD4D0(void *que, s32 n);
s32 fn_803FD454(void *que, s32 n, s32 *last);
void fn_803FD448(void *que, s32 a, s32 n);
void fn_803FF678(void *tst);
void fn_803FF670(void *tst, s32 v);
void fn_803FF65C(void *tst, SfdAdxPair *p);
void fn_803FF648(void *tst, SfdAdxPair *p);
void fn_803FF634(void *tst, SfdAdxPair *p);
void fn_803FF620(void *tst, SfdAdxPair *p);
void fn_803FF610(void *tst, s32 v);
void fn_803FF608(void *tst, s32 v);
void fn_803FF600(void *tst, s32 v);
void fn_803FF580(void *tst, SfdAdxPair *p);
void fn_803FEB30(void *tst, SfdAdxPair *a, SfdAdxPair *b, SfdAdxPair *out);
s64 fn_80402558(void);
s64 fn_804024FC(void);
void fn_804025CC(s32 v);
void fn_8040259C(void);
void fn_804022CC(void *dst, s32 val, s32 nwords);
void fn_803D35D4(void *dst, const void *src, s32 n);
void fn_803CAEE4(SfdChunk *ck, s32 len, SfdChunk *a, SfdChunk *b);
SfdSj *fn_803CA96C(void *buf, s32 size, s32 f);
s32 fn_803A8DA8(const void *a, const void *b, u32 n);
s32 fn_803F9BE0(void);
s32 fn_803EF280(void *hn, s32 i);
void fn_803EF290(void *hn, s32 i, s32 v);
s32 fn_803EF2A0(void *hn, s32 i);
void fn_803EF2B0(void *hn, s32 i, s32 v);
s32 fn_803EF390(void *hn, s32 i, SfdSj **out);
s32 fn_803EF558(void *hn, s32 i, s32 n);
s32 fn_803EF8B8(void *hn, s32 i, SfdSjInfo *out);
void fn_803EF068(SfdSj *sj, s32 *a, s32 *b);
s64 fn_803EF03C(s64 t, u32 v);
void fn_803BD238(void *adxt, s32 nch, s32 sfreq, s32 bits);
void fn_803C0F84(void *adxt, s32 v);
void fn_803C1174(void *adxt, s32 v);
s32 fn_803C1EE8(void *adxt);
s32 fn_803C17F4(void *adxt);
s32 fn_803C0FC4(void *adxt, s32 v);
void fn_803C1F40(void *adxt);
void fn_803C2860(void *adxt);
void fn_803C1E90(void *adxt, s32 *a, s32 *b);
void *fn_803C2CE4(s32 nch, void *work, s32 size);
void fn_803C1438(void *adxt, s32 v);
void fn_803C47E4(void *adxt, s32 v);
void fn_803C20F0(void *adxt, SfdSj *sj);
s32 fn_803C0E40(u8 *buf, s32 len, s32 *pos);
s32 fn_803C0E10(u8 *buf, s32 len, s32 *pos);
s32 fn_803C0C78(void *adxt, s32 nch, s32 n);
s32 fn_803C132C(void *adxt);
void fn_803C1134(void *adxt);
s32 fn_803C1780(void *adxt);
s32 fn_803C1868(void *adxt);
void fn_803C1478(void *adxt, s32 v);
void fn_803C1170(void *adxt, s32 a, s32 b);
s32 fn_803C1518(void *adxt);
void fn_803C156C(void *adxt, s32 v);
s32 fn_803C15F4(void *adxt, s32 ch);
void fn_803C165C(void *adxt, s32 ch, s32 v);
void fn_803BD658(void);
void fn_803B61F0(void);
void fn_803B6288(void);
void fn_803BD670(void);
double log(double x);

void fn_803EEB38(SfdAdxHn *hn, s32 ch, s32 v);
s32 fn_803EEB10(SfdAdxHn *hn, s32 ch);
void fn_803EEAE8(SfdAdxHn *hn, s32 v);
s32 fn_803EEAC0(SfdAdxHn *hn);
void fn_803EEA04(SfdAdxHn *hn, s32 vol);
void fn_803EDED0(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out);
void fn_803EE000(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out);
void fn_803EE174(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out);
void fn_803EE3F4(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out);
s32 fn_803EE504(SfdAdxHn *hn);
s32 fn_803EDB08(SfdAdxHn *hn, SfdAdxWork *work);
s32 fn_803EDA0C(SfdAdxHn *hn, s32 *t, s32 *unit);

extern SfdAdxLib lbl_805CABA8;

SfdAdxCprm lbl_805CA968;
s32 lbl_805CA964;
s32 lbl_805CA960;

extern const u8 lbl_80518598[0x14];

/* Identity: the call result it wraps is a kept copy, one more interference neighbour for the
 * values live across it (fn_803EE504's handle, wave 54). */
static inline s32 SfdAdxR(s32 r) {
    return r;
}

static inline SfdAdxInfo *SfdAdxGetInfo(SfdAdxHn *hn) {
    SfdAdxFrm *frm = hn->frm;
    SfdAdxWork *work = hn->work;
    if (frm == NULL) {
        return NULL;
    }
    if (work->x40 > 0) {
        return NULL;
    }
    return &frm->info;
}

static inline void SfdAdxResume(SfdAdxHn *hn) {
    void *tst = hn->tst;
    SfdAdxWork *work = hn->work;
    void *adxt = work->adxt;
    if (work->play != 1) {
        fn_803C1174(adxt, 0);
        fn_803FF608(tst, 0);
    }
}

static inline void SfdAdxPlay(SfdAdxHn *hn) {
    SfdAdxWork *work = hn->work;
    void *adxt = work->adxt;
    work->play = 1;
    fn_803C1174(adxt, 1);
    fn_803FF608(hn->tst, 1);
}

static inline s32 SfdAdxReady(void *adxt) {
    s32 st = fn_803C1EE8(adxt);
    if (st == 0 || st == 1) {
        return 0;
    }
    return 1;
}

void fn_803EEB38(SfdAdxHn *hn, s32 ch, s32 v) {
    fn_803C165C(hn->work->adxt, ch, v);
}

s32 fn_803EEB10(SfdAdxHn *hn, s32 ch) {
    return fn_803C15F4(hn->work->adxt, ch);
}

void fn_803EEAE8(SfdAdxHn *hn, s32 v) {
    fn_803C156C(hn->work->adxt, v);
}

s32 fn_803EEAC0(SfdAdxHn *hn) {
    return fn_803C1518(hn->work->adxt);
}

#pragma pool_data off
void fn_803EEA04(SfdAdxHn *hn, s32 vol) {
    void *adxt = hn->work->adxt;
    float db;
    s32 a;
    s32 b;
    if (adxt == NULL) {
        return;
    }
    if (vol == 1000) {
        a = 0;
        b = 0;
    } else {
        db = (float)log((float)vol);
        db = 1731.234f * (db - 6.9077554f);
        a = (s32)(0.01f * db);
        b = (s32)db - a * 100;
    }
    fn_803C1170(adxt, a, b);
}
#pragma pool_data reset

void fn_803EE9B0(SfdAdxCprm *cprm) {
    lbl_805CA968.sjsize = cprm->sjsize;
    lbl_805CA968.x04 = cprm->x04;
    lbl_805CA968.sjbuf = (void *)(((u32)cprm->sjbuf + 31) & ~31);
    lbl_805CA968.nch = cprm->nch;
    lbl_805CA968.x10 = cprm->x10;
    lbl_805CA968.worksize = cprm->worksize;
    lbl_805CA968.work = (void *)(((u32)cprm->work + 31) & ~31);
}

s32 fn_803EE974(void) {
    fn_803B6288();
    fn_803BD670();
    fn_804022CC(&lbl_805CA968, 0, sizeof(SfdAdxCprm) / 4);
    return 0;
}

s32 fn_803EE94C(void) {
    fn_803BD658();
    fn_803B61F0();
    return 0;
}

s32 fn_803EE92C(SfdAdxHn *hn) {
    return fn_803EE504(hn);
}

static inline void SfdAdxCount(SfdAdxHn *hn) {
    SfdAdxWork *work = hn->work;
    SfdSj *sj;
    s32 a;
    s32 b;
    fn_803EF390(hn, hn->x200c, &sj);
    if (sj == NULL) {
        return;
    }
    fn_803EF068(sj, &a, &b);
    hn->x9b8 = fn_803EF03C(hn->x9b8, a);
    hn->x9c0 = fn_803EF03C(hn->x9c0, b);
    fn_803EF068(work->sj, &a, &b);
    hn->x9d0 = fn_803EF03C(hn->x9d0, a);
    hn->x9d8 = fn_803EF03C(hn->x9d8, b);
}

static inline s32 SfdAdxIsPlaying(SfdAdxHn *hn) {
    return fn_803C1EE8(hn->work->adxt) == 3;
}

static inline void SfdAdxCheckEnd(SfdAdxHn *hn) {
    s32 in;
    s32 out;
    out = hn->x2010;
    in = hn->x200c;
    if (fn_803EF2A0(hn, out) != 1 && fn_803EF2A0(hn, in) == 1 && SfdAdxIsPlaying(hn) != 0) {
        fn_803EF2B0(hn, out, 1);
    }
}

static inline void SfdAdxSetInfo(SfdAdxHn *hn) {
    SfdAdxInfo *ai = SfdAdxGetInfo(hn);
    void *adxt;
    if (ai == NULL || ai->valid != 0) {
        return;
    }
    adxt = hn->work->adxt;
    if (SfdAdxReady(adxt)) {
        ai->sfreq = fn_803C17F4(adxt);
        ai->bits = fn_803C1868(adxt);
        ai->nch = fn_803C1780(adxt);
        ai->rate = ai->sfreq * ai->nch * 9 / 16;
        ai->x08 = 1;
        ai->valid = 1;
    }
}

static inline void SfdAdxSetFreq(SfdAdxHn *hn) {
    SfdAdxWork *work = hn->work;
    void *adxt = work->adxt;
    s32 v = fn_803FC0D8(hn, 0x1B);
    if (work->freq != v) {
        work->freq = v;
        fn_803C1478(adxt, v);
    }
}

static inline void SfdAdxPutTime(SfdAdxHn *hn) {
    void *adxt = hn->work->adxt;
    s32 a;
    s32 b;
    if (hn->xf24 == hn->xf28) {
        a = fn_803C1868(adxt);
        b = fn_803C17F4(adxt);
        if (a > 0 && b > 0) {
            fn_803F068C(hn, a, b);
        }
    }
}

static inline s32 SfdAdxSupply(SfdAdxHn *hn, s32 *len) {
    SfdAdxWork *work = hn->work;
    SfdSjInfo info;
    s32 n;
    s32 err;
    s32 ret;
    u8 *data;
    s32 l;
    err = fn_803EF8B8(hn, hn->x200c, &info);
    data = info.c1.data;
    l = info.c1.len;
    if (err != 0) {
        return err;
    }
    *len = l;
    work->read(hn, data, l, &n);
    ret = fn_803EF558(hn, hn->x200c, n);
    err = 0;
    if (ret != 0) {
        err = ret;
    }
    if (err != 0) {
        return err;
    }
    SfdAdxCount(hn);
    return err;
}

/* fn_803EE504's status block: the player state, its error code and the end tests.  An inline of its
 * own so that its locals are numbered above the earlier expansions' (retail colours them first;
 * declared in this order, wave 54). */
static inline void SfdAdxStat(SfdAdxHn *hn, s32 len) {
    SfdAdxWork *work;
    void *adxt;
    s32 st2;
    void *tst;
    s32 st;
    work = hn->work;
    tst = hn->tst;
    adxt = work->adxt;
    st = fn_803C1EE8(adxt);
    if ((st2 = SfdAdxR(fn_803C132C(adxt))) != 0) {
        lbl_805CA964 = st2;
    }
    if (fn_803FC0D8(hn, 0x1A) == 0) {
        st2 = 0;
    }
    switch (st2) {
    case 0:
        break;
    case -1:
        fn_803F1478(hn, 0xFF000C08);
        break;
    case -2:
        fn_803F1478(hn, 0xFF000C09);
        break;
    default:
        fn_803F1478(hn, 0xFF000C07);
        break;
    }
    if (st == 4 || st == 5) {
        fn_803FF600(tst, 0);
    }
    if (st == 5 || st2 != 0) {
        fn_803EF290(hn, hn->x2010, 1);
    }
    if (fn_803EF280(hn, hn->x200c) == 1 && len == 0) {
        fn_803C1134(adxt);
        if (work->total == 0) {
            fn_803EF290(hn, hn->x2010, 1);
        }
    }
}

s32 fn_803EE504(SfdAdxHn *hn) {
    s32 err;
    s32 len;
    if (fn_803FC0D8(hn, 6) == 0) {
        return 0;
    }
    if (fn_803EF280(hn, hn->x2010) == 1) {
        return 0;
    }
    len = 0;
    err = SfdAdxSupply(hn, &len);
    SfdAdxCheckEnd(hn);
    SfdAdxStat(hn, len);
    SfdAdxSetInfo(hn);
    SfdAdxSetFreq(hn);
    SfdAdxPutTime(hn);
    return err;
}

void fn_803EE3F4(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out) {
    SfdAdxWork *work = hn->work;
    SfdSj *sj = work->sj;
    SfdChunk ck;
    SfdChunk rest;
    s32 n;
    u8 *dst;
    sj->vt->getchunk(sj, 0, work->cprm.sjsize, &ck);
    dst = ck.data;
    n = (len < ck.len) ? len : ck.len;
    n = (n < 0x19000) ? n : 0x19000;
    fn_803D35D4(dst, buf, n);
    if (n == 0) {
        sj->vt->ungetchunk(sj, 0, &ck);
    } else {
        fn_803CAEE4(&ck, n, &ck, &rest);
        sj->vt->putchunk(sj, 1, &ck);
        sj->vt->ungetchunk(sj, 0, &rest);
    }
    work->total += n;
    *out = n;
}

void fn_803EE174(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out) {
    s32 n;
    SfdAdxWork *work;
    s32 i;
    u8 *p;
    s32 a;
    s32 lim;
    s32 b;
    s32 sfreq;
    s32 rest;
    s32 pos2;
    s32 err;
    s32 nch;
    s32 blk;
    s32 last;
    s32 pos;
    s32 d;
    s32 found;
    SfdAdxInfo *ai;
    void *que = hn->que;
    s32 skip;
    *out = 0;
    work = hn->work;
    ai = SfdAdxGetInfo(hn);
    if (ai == NULL) {
        err = -1;
    } else {
        nch = ai->nch;
        err = 0;
        sfreq = ai->sfreq;
    }
    if (err != 0) {
        work->read = fn_803EE3F4;
        return;
    }
    a = fn_803FD4D0(que, sfreq);
    if (a < 0) {
        return;
    }
    if (fn_803FC0D8(hn, 5) == 0) {
        fn_803FD448(que, a, sfreq);
        work->read = fn_803EE3F4;
        return;
    }
    b = fn_803FD454(que, sfreq, &last);
    if (b < 0) {
        return;
    }
    fn_803FD448(que, b, sfreq);
    n = 0;
    d = (b - a) - work->skip;
    if (d >= 0) {
        found = 0;
        rest = d / 32 * nch * 18;
        if (rest > 0) {
            blk = nch * 18;
            lim = rest;
            if (len / blk * nch * 18 < rest) {
                lim = len / blk * nch * 18;
            }
            p = buf;
            found = 0;
            for (i = 0; i < lim; i += 18) {
                if (fn_803C0E10(p, 18, &pos) != 0) {
                    found = 1;
                    break;
                }
                p += 18;
            }
            work->skip += i / blk * 32;
            n = i;
            rest -= lim;
        }
        if (rest <= 0 && last != 0) {
            work->read = fn_803EE3F4;
            found = fn_803C0E10(buf, len, &pos2);
        }
        if (found != 0) {
            fn_803FC178(hn, 6, 0);
        }
    } else if (last != 0) {
        skip = -d / 32 * 32;
        if (skip > 0) {
            i = fn_803C0C78(hn->work->adxt, nch, skip);
            work->skip -= i;
            skip -= i;
        }
        if (skip <= 0) {
            work->read = fn_803EE3F4;
        }
    }
    *out = n;
    hn->total += n;
}

/* Finds the ADX header: steps the start (*pp, the caller's cursor) by 2 over the first 0x24 bytes and
 * walks 18-byte frames from it; *pp ends on the start whose frame decoded furthest.  The written
 * handle parameter adds the neighbour that makes buf a second-pass node (r29 as retail); the cursor
 * is the caller's local so that it is numbered below the expansion's locals (wave 54). */
static inline void SfdAdxFindHdr(SfdAdxHn *hn, u8 *buf, s32 len, u8 **pp) {
    s32 pos2;
    u8 *q;
    u8 *end;
    u8 *bestp;
    u8 *best;
    s32 found;
    hn = (SfdAdxHn *)hn;
    found = 0;
    best = NULL;
    end = buf + len;
    bestp = NULL;
    for (*pp = buf; *pp < buf + 0x24; *pp += 2) {
        found = 0;
        for (q = *pp; q < end; q += 18) {
            if ((s8)*q < 0) {
                found = 1;
                if (fn_803C0E10(q, 18, &pos2) != 0 && best < q) {
                    best = q;
                    bestp = *pp;
                }
                break;
            }
        }
        if (found == 0) {
            break;
        }
    }
    if (found != 0) {
        if (bestp == NULL) {
            fn_803F1478(hn, 0xFF000C0A);
            *pp = buf;
        } else {
            *pp = bestp;
        }
    }
}

void fn_803EE000(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out) {
    s32 n;
    s32 pos;
    SfdAdxWork *work;
    u8 *p;
    *out = 0;
    work = hn->work;
    if (len < 0x120) {
        return;
    }
    if (fn_803C0E40(buf, len, &pos) != 0) {
        n = pos;
    } else if (fn_803F0924(hn) >= 108) {
        n = 0;
    } else {
        SfdAdxFindHdr(hn, buf, len, &p);
        n = p - buf;
    }
    work->read = fn_803EE174;
    *out = n;
    hn->total += n;
}

static inline void SfdAdxSkipPad(SfdAdxWork *work, u8 *p, s32 len, s32 *pi) {
    len -= 18;
    for (*pi = 0; *pi < len; *pi += 18) {
        if (fn_803A8DA8(p, lbl_80518598, 18) != 0) {
            work->read = fn_803EE000;
            break;
        }
        p += 18;
    }
}

void fn_803EDED0(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out) {
    SfdAdxWork *work;
    SfdAdxInfo *ai;
    s32 i;
    s32 nch;
    s32 err;
    u8 *p = buf;
    *out = 0;
    work = hn->work;
    if (fn_803F0924(hn) >= 108) {
        work->read = fn_803EE000;
        return;
    }
    SfdAdxSkipPad(work, p, len, &i);
    *out = i;
    hn->total += i;
    ai = SfdAdxGetInfo(hn);
    if (ai == NULL) {
        err = -1;
    } else {
        nch = ai->nch;
        err = 0;
    }
    if (err == 0) {
        work->skip += i / (nch * 18) * 32;
    }
}

static inline void *SfdAdxSetup(void *adxt) {
    if (adxt == NULL) {
        return NULL;
    }
    fn_803C1438(adxt, 0);
    fn_803C47E4(adxt, 1);
    return adxt;
}

static inline SfdAdxWork *SfdAdxWorkSet(SfdAdxHn *hn) {
    SfdAdxWork *w = &hn->adx;
    hn->work = w;
    return w;
}

s32 fn_803EDD18(SfdAdxHn *hn) {
    SfdAdxWork *work;
    void *adxt;
    SfdSj *sj;
    s32 err;
    SfdAdxCb *cb;
    if (fn_803FC0D8(hn, 6) == 0) {
        return 0;
    }
    work = SfdAdxWorkSet(hn);
    err = fn_803EDB08(hn, work);
    if (err != 0) {
        return err;
    }
    if (fn_803F9BE0() != 1) {
        adxt = fn_803C2CE4(work->cprm.nch, work->cprm.work, work->cprm.worksize);
    } else {
        adxt = lbl_805CABA8.adxt;
    }
    adxt = SfdAdxSetup(adxt);
    if (adxt == NULL) {
        return fn_803F1478(NULL, 0xFF000C04);
    }
    sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);
    if (sj == NULL) {
        return fn_803F1478(NULL, 0xFF000C05);
    }
    work->adxt = adxt;
    work->sj = sj;
    cb = &hn->cbtab;
    hn->cb = cb;
    cb->x00 = ((SfdAdxt *)adxt)->x0c;
    cb->fn[0] = fn_803EEB38;
    cb->fn[1] = fn_803EEB10;
    cb->fn[2] = fn_803EEAE8;
    cb->fn[3] = fn_803EEAC0;
    cb->fn[4] = fn_803EEA04;
    fn_803C20F0(adxt, sj);
    SfdAdxPlay(hn);
    fn_803FCEE8(hn, fn_803EDA0C, 2);
    fn_803FC178(hn, 15, 2);
    return 0;
}

s32 fn_803EDB08(SfdAdxHn *hn, SfdAdxWork *work) {
    void *tst;
    SfdAdxPair p0;
    SfdAdxPair p1;
    SfdAdxPair p2;
    SfdAdxPair p3;
    if (lbl_805CA968.sjbuf == NULL || lbl_805CA968.work == NULL) {
        return fn_803F1478(NULL, 0xFF000C06);
    }
    tst = hn->tst;
    work->cprm = lbl_805CA968;
    work->adxt = NULL;
    work->sj = NULL;
    work->time = -1;
    work->unit = 1;
    work->play = 0;
    work->x30 = 0;
    work->start = 0;
    work->skip = 0;
    work->read = fn_803EE3F4;
    work->x40 = 0;
    work->freq = -1;
    work->total = 0;
    work->x4c = 0;
    p0.a = fn_803FC0D8(hn, 0x3F);
    p0.b = 1000000;
    p1.a = fn_803FC0D8(hn, 0x40);
    p1.b = 1000000;
    p2.a = fn_803FC0D8(hn, 0x41);
    p2.b = 1000000;
    p3.a = fn_803FC0D8(hn, 0x42);
    p3.b = 1000000;
    fn_803FF678(tst);
    fn_803FF670(tst, fn_803FC0D8(hn, 0x48));
    fn_803FF65C(tst, &p0);
    fn_803FF648(tst, &p1);
    fn_803FF634(tst, &p2);
    fn_803FF620(tst, &p3);
    fn_803FF610(tst, fn_803FC0D8(hn, 0x3E));
    fn_804025CC(fn_803FC0D8(hn, 0x3D));
    return 0;
}

s32 fn_803EDA0C(SfdAdxHn *hn, s32 *t, s32 *unit) {
    SfdAdxWork *work;
    void *adxt;
    void *tst;
    s32 y;
    s32 x;
    SfdAdxPair p2;
    SfdAdxPair p1;
    SfdAdxPair p0;
    s32 t0;
    s32 t1;
    tst = hn->tst;
    work = hn->work;
    adxt = work->adxt;
    if (fn_803FD0C0(hn, t, unit) == 0) {
        return 0;
    }
    if (hn->stat == 4) {
        lbl_805CA960 = fn_803C1EE8(adxt);
        fn_803C1E90(adxt, &x, &y);
        p0.a = x;
        p0.b = y;
        p1.a = fn_80402558();
        p1.b = fn_804024FC();
        fn_803FEB30(tst, &p0, &p1, &p2);
        t0 = p2.a;
        t1 = p2.b;
        if (work->time < t0) {
            work->time = t0;
            work->unit = t1;
        }
    }
    *t = work->time;
    *unit = work->unit;
    return 0;
}

s32 fn_803ED928(SfdAdxHn *hn) {
    s32 ret;
    SfdAdxWork *work = hn->work;
    void *adxt = work->adxt;
    SfdSj *sj = work->sj;
    if (adxt == NULL) {
        return 0;
    }
    lbl_805CA968 = work->cprm;
    if (fn_803F9BE0() != 1) {
        fn_803C2860(adxt);
        ret = 0;
    } else {
        fn_803C1F40(hn->work->adxt);
        lbl_805CABA8.adxt = adxt;
        ret = 0;
    }
    sj->vt->destroy(sj);
    fn_8040259C();
    return ret;
}

s32 fn_803ED920(void) {
    return 0;
}

s32 fn_803ED8C0(SfdAdxHn *hn) {
    void *tst = hn->tst;
    void *adxt;
    SfdAdxWork *work;
    work = hn->work;
    adxt = work->adxt;
    work->play = 0;
    if (hn->x50 != 1) {
        fn_803C1174(adxt, 0);
        fn_803FF608(tst, 0);
    }
    return 0;
}

s32 fn_803ED894(SfdAdxHn *hn) {
    fn_803C1F40(hn->work->adxt);
    return 0;
}

s32 fn_803ED748(SfdAdxHn *hn, s32 mode) {
    SfdAdxWork *work = hn->work;
    void *adxt = work->adxt;
    s32 sfreq;
    s32 rate;
    s32 num;
    s32 t;
    s32 x;
    SfdAdxPair p;
    switch (mode) {
    case 0:
        work->x30 = 0;
        SfdAdxResume(hn);
        break;
    case 1:
        fn_803C1174(adxt, 1);
        fn_803FF608(hn->tst, 1);
        break;
    case 2:
        if (SfdAdxReady(adxt)) {
            sfreq = fn_803C17F4(adxt);
            fn_803FC9F8(hn, &num, &rate);
            t = fn_80402344(sfreq, num, rate);
            x = t + work->x30;
            work->x30 = x - fn_803C0FC4(adxt, x);
            p.a = t;
            p.b = sfreq;
            fn_803FF580(hn->tst, &p);
        }
        break;
    }
    return 0;
}

s32 fn_803ED720(SfdAdxHn *hn) {
    return fn_803F1478(hn, 0xFF000C03);
}

s32 fn_803ED6F8(SfdAdxHn *hn) {
    return fn_803F1478(hn, 0xFF000C03);
}

s32 fn_803ED6D0(SfdAdxHn *hn) {
    return fn_803F1478(hn, 0xFF000C03);
}

s32 fn_803ED6A8(SfdAdxHn *hn) {
    return fn_803F1478(hn, 0xFF000C03);
}

s32 fn_803ED5D8(SfdAdxHn *hn) {
    SfdAdxWork *work = hn->work;
    SfdAdxInfo *ai = SfdAdxGetInfo(hn);
    void *adxt;
    if (ai == NULL) {
        return 0;
    }
    adxt = work->adxt;
    if (work->start != 0) {
        return 0;
    }
    if (ai->valid == 0) {
        return 0;
    }
    fn_803BD238(adxt, ai->nch, ai->sfreq, ai->bits);
    fn_803C0F84(adxt, 0);
    work->start = 1;
    work->read = fn_803EDED0;
    return 0;
}

const SfdTrnIf lbl_80518560 = {
    {
        fn_803EE974, fn_803EE94C, fn_803EE92C, fn_803EDD18, fn_803ED928, fn_803ED920, fn_803ED8C0,
        fn_803ED894, fn_803ED748, fn_803ED720, fn_803ED6F8, fn_803ED6D0, fn_803ED6A8, fn_803ED5D8,
    },
};

const u8 lbl_80518598[0x14] = {0};
