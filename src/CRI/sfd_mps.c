/* CRI Sofdec SFD: the system-stream (MPS demultiplexer) transfer module, error code group 0x0D
 * (0xFF000Dxx).
 *
 * 0x803F1890-0x803F3564 (.rodata 0x80518688-0x805186D0: the module's 14-entry table and a
 * 4-entry table of fn_803F2900; .bss 0x805CADD0-0x805CB5E8). The table lists the init
 * (fn_803F344C), finish and server (fn_803F3428, fn_803F3408) at the file's top end, then
 * fn_803F1AF0 down to fn_803F1890; fn_803F34D8 (0xFF000171) follows the init. fn_803F202C also
 * reads the 4-byte .bss word 0x805DD690, which lies with the library's other small words after
 * every file's .bss (a common symbol, defined in CRI/sfd_hn.c). No hand-written assembly in it.
 *
 * The handle keeps the module's work at +0x2198 (pointer at +0x1F7C): the MPS demultiplexer, the
 * stream counts, the first time stamps, the stream selection and 68 output joints (one per MPEG
 * stream id 0xBC..0xFF, with a callback). The server reads packs from the input joint
 * (fn_803F2BB8 finds the next pack start, fn_803F2900 takes one packet and hands it to the
 * joint of its stream id or to the handler of its stream type in lbl_805186C0: audio, video,
 * the private stream that carries the SFH header, padding).
 *
 * Written in full (wave 46); every section's size and the .rodata/.bss match. 19 of 25 functions
 * match; open (register allocation and copy propagation, 87-99.8%): fn_803F1AF0 (retail starts
 * the clear loop's counter as a copy of the zero it stores, so it has no entry test),
 * fn_803F1CB0 and fn_803F2528 (the same: n8/n4/i start as copies of one zero), fn_803F21C4 (retail
 * keeps 16 more bytes of frame and a separate copy of the length the inline put gets),
 * fn_803F2BB8 and fn_803F322C.
 * Wave 47 (agent c8): fn_803F1AF0 matches with the stream-joint clear loop as an inline
 * (SfdMpsClearStm): the counter, a local of an expanded inline, starts as a copy of the zero.
 * Wave 51 (agent C4): fn_803F2528's switch has case 0 with the default (retail's tree tests 1
 * first, the default block last) and SfdMpsUpdNum returns the count it stores (retail reads it
 * back through the inline's work pointer); one row is left, a clrlwi retail puts on the fourth
 * byte before `== 0xB8` (u8/s32/u16 locals, casts, masks, a byte getter and a u8-parameter
 * inline all lose it: probes/CRI_sfd_mps_C4.py). fn_803F1CB0 (72 -> 26 rows) expands
 * SfdMpsUpdNum and SfdMpsRate (inline locals sit lowest in the frame, the loop's record above
 * the rate's), declares mps ahead of w and forms the input entry's address before the length
 * test (n then takes r4).
 * Wave 52 (agent C4): fn_803F1CB0 matches. Its tail (the frame information copy) is an inline
 * function of its own, SfdMpsSetInfo, with w read there as hn->work: colsim wanted the work
 * pointer numbered above info's getter result, which the inline's own locals give
 * (probes/CRI_sfd_mps_W52C4.py, i3).
 * Wave 53 (agent C5): fn_803F322C and fn_803F21C4 match.  fn_803F322C reads the input through
 * three inlines (SfdMpsGetIn with an early return, SfdMpsReadAll on a void * handle, SfdMpsAddNum);
 * fn_803F21C4 sends through one inline (SfdMpsSend) called on both paths.  fn_803F2BB8 is 197 ->
 * 139 rows, register colouring only: inlines SfdMpsInEnd, SfdMpsSkipHdr, SfdMpsAtEnd,
 * SfdMpsKeepHdr and SfdMpsAddSkip, and the 32-byte system information (SfdMpsSysInfo) that
 * fn_803D4970 fills.  Open: fn_803F2BB8 (colsim wants mps three numbers higher, no single
 * change gives it) and fn_803F2528 (1 row, the clrlwi before the 0xB8 compare).
 * probes/CRI_sfd_mps_W53C5*.py.
 * Wave 54 (agent C5): both match and the unit links.  fn_803F2528: the start-code byte as a u8
 * local compared through (u8) casts in SfdMpsIsSeqTop (s32/u16 locals with a cast on one
 * compare also give retail's clrlwi).  fn_803F2BB8 (139 -> 0 rows): err and w declared last
 * (lowest local indices, so both stay unpushed until the parameters go and take r31/r30);
 * sjin read through a getter inline with its own local (SfdMpsSjin: numbered above KeepHdr's
 * hdr, which then shares r21); the code == 0 branch is an inline of its own (SfdMpsFindPack,
 * the start pointer a by-value parameter, the counter its local, so the counter is pushed in
 * the first pass) with hn->x028 in a local declared ahead of the counter (AllZero's copy of
 * the pointer then takes r4).  probes/CRI_sfd_mps_W54C5*.py.
 */
#include <CRI/c6.h>

/* A transfer entry's output joint and its two callbacks (fn_803EFB70). */
typedef struct SfdMpsOut {
    SfdSj *sj;
    void (*fn1)(void *hn, s32 a);
    void (*fn2)(void *obj, s32 a);
    void *obj;
} SfdMpsOut;

typedef struct SfdMpsEnt {
    s32 type;           /* 0x00 (handle +0x1310) */
    s32 used;
    s32 fa;
    s32 fb;
    s32 x10;
    SfdSj *sj;          /* 0x14 */
    u8 *buf;            /* 0x18 */
    s32 size;           /* 0x1C */
    s32 x20;
    s32 x24;
    u8 pad[0x74 - 0x28];
} SfdMpsEnt;

/* The system and program stream headers kept with a frame. */
typedef struct SfdMpsHdr {
    u8 sys[0xB0];
    u8 psm[0xB0];
    s32 syslen;         /* 0x160 */
    s32 psmlen;         /* 0x164 */
} SfdMpsHdr;

/* The frame's copy of the stream state (frame +0x8A0). */
typedef struct SfdMpsInfo {
    s32 valid;
    s32 x04;
    s32 x08;
    s32 x0c;
    s32 x10;
    s32 x14;
    s64 x18;
    s64 x20;
    s32 x28;
    s32 x2c;
    SfdMpsHdr hdr;      /* 0x30 */
} SfdMpsInfo;

typedef struct SfdMpsFrm {
    u8 pad0[0x8A0];
    SfdMpsInfo info;    /* 0x8A0 */
} SfdMpsFrm;

typedef s32 (*SfdMpsCb)(void *obj, s32 id);

typedef struct SfdMpsWork {
    void *mps;          /* 0x00 */
    s32 x04;
    s32 x08;
    s32 x0c;
    s64 x10;
    s64 x18;
    s32 x20;
    s32 x24;
    s32 x28;
    s32 x2c;
    s32 x30;
    s32 x34;
    s32 x38;
    s32 x3c;
    SfdSj *stm[0x44];   /* 0x40: stream ids 0xBC..0xFF */
    SfdMpsCb fn;        /* 0x150 */
    void *obj;          /* 0x154 */
    s32 x158;
    u8 pad[0x168 - 0x15C];
} SfdMpsWork;

typedef struct SfdMpsHn {
    u8 pad0[0x08];
    s32 x008;
    u8 pad1[0x28 - 0x0C];
    s32 x028;
    u8 pad2[0x48 - 0x2C];
    s32 x048;
    u8 pad3[0x924 - 0x4C];
    s32 x924;
    s32 x928;
    s32 x92c;
    s32 x930;
    s32 x934;
    u8 pad4[0x988 - 0x938];
    s64 x988;
    s64 x990;
    s64 x998;
    u8 pad5[0xA64 - 0x9A0];
    s32 xa64;
    u8 pad6[0xE80 - 0xA68];
    s64 xe80;
    s64 xe88;
    u8 pad7[0x12E0 - 0xE90];
    u8 x12e0[0x30];
    SfdMpsEnt ent[3];   /* 0x1310 */
    u8 pad8[0x1F7C - 0x146C];
    SfdMpsWork *work;   /* 0x1F7C */
    s32 x1f80;
    s32 sjin;           /* 0x1F84 */
    s32 sjv;            /* 0x1F88 */
    s32 sja;            /* 0x1F8C */
    s32 sjp;            /* 0x1F90 */
    s32 x1f94;
    u8 pad9[0x2198 - 0x1F98];
    SfdMpsWork mpswork; /* 0x2198 */
    u8 pad10[0x3550 - 0x2300];
    SfdMpsFrm *frm;     /* 0x3550 */
} SfdMpsHn;

/* The packet record fn_803D48F0 returns. */
typedef struct SfdMpsPkt {
    s64 pts;
    s32 x08;
    s32 x0c;
    s32 id;             /* 0x10 */
    s32 type;           /* 0x14 */
    s32 sub;            /* 0x18 */
    s32 x1c;
    s32 x20;
    s32 len;            /* 0x24 */
    s32 x28;
    s32 x2c;
} SfdMpsPkt;

typedef struct SfdMpsStm {
    s32 x00;
    s32 x04;
    s32 x08;
    s32 x0c;
    s32 x10;
    s32 x14;
    s32 x18;
    s32 x1c;
} SfdMpsStm;

typedef struct SfdMpsSys {
    s32 x00;
    s32 x04;
    s32 x08;
    s32 x0c;
} SfdMpsSys;

/* The demultiplexer's stream information (fn_803D4970, 32 bytes). */
typedef struct SfdMpsSysInfo {
    s32 x00;
    s32 x04;
    s32 x08;
    s32 x0c;
    s32 x10[4];
} SfdMpsSysInfo;

typedef struct SfdMpsPts {
    s64 pts;
    u8 *data;
    s32 len;
} SfdMpsPts;

typedef struct SfdMpsPrv {
    s64 pts;
    s32 len;
    s32 x0c;
} SfdMpsPrv;

typedef s32 (*SfdMpsFn)(SfdMpsHn *hn, s32 a, u8 *buf, s32 len, s64 pts);

s32 fn_803F1378(void *hn);
s32 fn_803FC0D8(void *hn, s32 id);
void fn_803FC178(void *hn, s32 id, s32 val);
s32 fn_803FDD24(void *hn, s32 id);
void fn_803D35D4(void *dst, const void *src, s32 n);
void fn_803F0FB4(SfdMpsHn *hn);
s32 fn_803F11A4(SfdMpsHn *hn, s32 type, u8 *buf, s32 len, s32 *out);
s32 fn_803F0864(void *hn);
s32 fn_803F080C(void *hn);
s32 fn_803EF2A0(SfdMpsHn *hn, s32 i);
void fn_803EF2B0(SfdMpsHn *hn, s32 i, s32 v);
s32 fn_803EF280(SfdMpsHn *hn, s32 i);
void fn_803EF290(SfdMpsHn *hn, s32 i, s32 v);
s32 fn_803EF3E4(SfdMpsHn *hn, s32 i);
s32 fn_803EF478(SfdMpsHn *hn, s32 i);
s32 fn_803EF558(SfdMpsHn *hn, s32 i, s32 n);
s32 fn_803EF790(SfdMpsHn *hn, s32 i, s32 n, s32 x);
s32 fn_803EF8B8(SfdMpsHn *hn, s32 i, SfdSjInfo *out);
s32 fn_803EFA14(SfdMpsHn *hn, s32 i, SfdSjInfo *out);
void fn_803EFB70(SfdMpsHn *hn, s32 i, s32 j, SfdMpsOut *out);
void fn_803EF068(SfdSj *sj, s32 *a, s32 *b);
s64 fn_803EF03C(s64 t, u32 v);
s32 fn_803FB488(SfdMpsHn *hn, s32 idx);
s32 fn_803FB60C(SfdMpsHn *hn, s32 idx, SfdMpsPts *rec, s32 *full);
s32 fn_803D46EC(void *mps, u8 *buf, s32 len, s32 *used, s32 *flags);
void fn_803D4770(void *mps, s32 a, s32 b);
void fn_803D47C4(void *mps, s32 a, s32 b);
void fn_803D4818(void *mps, s32 a, s32 b);
u32 fn_803D4874(u8 *buf);
s32 fn_803D48F0(void *mps, SfdMpsPkt *pkt);
void fn_803D4970(void *mps, SfdMpsSysInfo *sys);
void fn_803D4A08(void *mps, SfdMpsStm *stm, s32 i);
void fn_803D4AB4(void *mps, SfdMpsSys *sys);
s32 fn_803D4B24(void *mps);
void *fn_803D4BBC(void);
s32 fn_803D4D6C(void *mps, void (*fn)(void *obj, s32 code), void *obj);
void fn_803D4EAC(void);
s32 fn_803D4F90(s32 n, void *work);

extern s32 (*lbl_805DD690)(void *obj, SfdMpsPrv *rec);

u8 lbl_805CADD4[0x814];
s32 lbl_805CADD0;

s32 fn_803F34D8(SfdMpsHn *hn, s32 id, SfdSj *sj, SfdMpsCb fn, void *obj) {
    SfdMpsWork *w;
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000171);
    }
    if (id < 0xBC || id > 0xFF) {
        return 0;
    }
    w = hn->work;
    w->fn = fn;
    w->obj = obj;
    w->stm[id - 0xBC] = sj;
    return 0;
}

/* The work size check is kept as retail has it: the size is read from a variable, so the compare
 * of two constants stays in the code. */
s32 fn_803F344C(void) {
    s32 err;
    s32 size = sizeof(SfdMpsWork);
    if (size > 0x200) {
        err = fn_803F1478(NULL, 0xFF000D0C);
    } else {
        err = 0;
    }
    if (err != 0) {
        for (;;) {
        }
    }
    if (fn_803D4F90(8, lbl_805CADD4) != 0) {
        return fn_803F1478(NULL, 0xFF000D01);
    }
    lbl_805CADD0 = 0;
    return 0;
}

s32 fn_803F3428(void) {
    fn_803D4EAC();
    return 0;
}

static inline s32 SfdMpsUpdNum(SfdMpsHn *hn) {
    SfdMpsWork *w = hn->work;
    void *mps = w->mps;
    SfdMpsStm stm;
    s32 n8 = 0;
    s32 n4 = 0;
    s32 i;
    for (i = 0; i < 3; i++) {
        fn_803D4A08(mps, &stm, i);
        n8 = (n8 > stm.x08) ? n8 : stm.x08;
        n4 = (n4 > stm.x0c) ? n4 : stm.x0c;
    }
    w->x08 = n8;
    w->x04 = n4;
    return w->x04;
}

static inline SfdMpsInfo *SfdMpsFrmInfo(SfdMpsHn *hn) {
    if (hn->frm == NULL) {
        return NULL;
    }
    if (hn->work->x20 > 0) {
        return NULL;
    }
    return &hn->frm->info;
}

static inline void SfdMpsSetAll(SfdMpsHn *hn) {
    fn_803EF290(hn, hn->sja, 1);
    fn_803EF290(hn, hn->sjv, 1);
    fn_803EF290(hn, hn->sjp, 1);
}

static inline void SfdMpsChkEnd(SfdMpsHn *hn, s32 *out) {
    s32 r;
    if (fn_803EF280(hn, hn->sjin) == 1) {
        SfdMpsSetAll(hn);
        r = 1;
    } else {
        r = 0;
    }
    if (out != NULL) {
        *out = r;
    }
}

void fn_803F1CB0(SfdMpsHn *hn);
static inline void SfdMpsAddSkip(SfdMpsHn *hn, SfdMpsWork *w, s32 *used, s32 *skip) {
    s32 n;
    *used = *skip;
    n = *skip;
    if (n > 0 && w->x158 >= 0) {
        if (w->x158 >= hn->x028) {
            w->x158 += n;
        } else if (w->x158 + n > hn->x028) {
            *skip = n - (hn->x028 - w->x158);
            w->x158 = hn->x028 + *skip;
        } else {
            w->x158 += n;
            *skip = 0;
        }
    }
}

s32 fn_803F2BB8(SfdMpsHn *hn, u8 *buf, s32 len, s32 *used, s32 *skip, s32 rest);
s32 fn_803F2900(SfdMpsHn *hn, u8 *buf, s32 len, s32 *used, s32 *res);
s32 fn_803F202C(SfdMpsHn *hn, s32 sj, u8 *buf, s32 len, s64 pts);

s32 fn_803F322C(SfdMpsHn *hn);
void fn_803F1AD0(void *obj, s32 code);

s32 fn_803F3408(SfdMpsHn *hn) {
    return fn_803F322C(hn);
}

static inline s32 SfdMpsGetIn(SfdMpsHn *hn, u8 **buf, s32 *len, s32 *rest) {
    SfdSjInfo si;
    s32 e;
    e = fn_803EF8B8(hn, hn->sjin, &si);
    if (e != 0) {
        return e;
    }
    *len = si.c1.len;
    *rest = *len + si.c2.len;
    *buf = si.c1.data;
    return 0;
}

static inline s32 SfdMpsReadAll(void *obj, s32 *ptused, s32 *ptskip) {
    s32 len;
    s32 err;
    u8 *buf;
    s32 tused;
    s32 rest;
    s32 tskip;
    s32 lim;
    SfdMpsHn *hn = obj;
    s32 used;
    s32 skip;
    s32 e;
    err = 0;
    tskip = 0;
    tused = 0;
    lim = 0x7FFFFFFF;
    while (tused < lim) {
        err = SfdMpsGetIn(hn, &buf, &len, &rest);
        if (err != 0) {
            break;
        }
        err = fn_803F2BB8(hn, buf, len, &used, &skip, rest);
        if (err != 0) {
            break;
        }
        if (used == 0) {
            break;
        }
        e = fn_803EF558(hn, hn->sjin, used);
        err = 0;
        if (e != 0) {
            err = e;
        }
        if (err != 0) {
            break;
        }
        tskip += skip;
        tused += used;
    }
    *ptused = tused;
    *ptskip = tskip;
    return err;
}

static inline void SfdMpsAddNum(SfdMpsHn *hn, s32 tused, s32 tskip) {
    s32 a;
    s32 b;
    if (hn->ent[0].sj != NULL) {
        fn_803EF068(hn->ent[0].sj, &a, &b);
        hn->x988 = fn_803EF03C(hn->x988, a);
        hn->x990 += tused;
        hn->x998 += tskip;
    }
}

s32 fn_803F322C(SfdMpsHn *hn) {
    s32 err;
    s32 tskip;
    s32 tused;
    void *mps;
    s32 fa;
    s32 fv;
    s32 fp;
    fa = fn_803EF280(hn, hn->sja);
    fv = fn_803EF280(hn, hn->sjv);
    fp = fn_803EF280(hn, hn->sjp);
    if ((fa & fv & fp) == 1) {
        return 0;
    }
    mps = hn->work->mps;
    fn_803D4818(mps, fn_803FC0D8(hn, 0x55), fn_803FC0D8(hn, 0x56));
    err = SfdMpsReadAll(hn, &tused, &tskip);
    SfdMpsAddNum(hn, tused, tskip);
    if (hn->x048 == 2) {
        fn_803F1CB0(hn);
    }
    return err;
}

static inline s32 SfdMpsInEnd(SfdMpsHn *hn) {
    s32 end;
    SfdMpsChkEnd(hn, &end);
    return end;
}

static inline s32 SfdMpsIsEnd(SfdMpsHn *hn, s32 code) {
    if (code != 0x80000) {
        return 0;
    }
    if (fn_803F0864(hn) != 0 || fn_803F080C(hn) != 0) {
        return 0;
    }
    return 1;
}

static inline s32 SfdMpsCanRead(SfdMpsHn *hn, s32 code, s32 len, s32 rest) {
    if (SfdMpsIsEnd(hn, code) != 0) {
        SfdMpsSetAll(hn);
        return 0;
    }
    if (rest < 4 && SfdMpsInEnd(hn) != 0) {
        return 0;
    }
    if (len < 0x40) {
        if (code == 0x10000 || code == 0x40000) {
            SfdMpsChkEnd(hn, NULL);
            return 0;
        }
        return 1;
    }
    return 1;
}

static inline void SfdMpsSkipHdr(SfdMpsHn *hn, s32 len, s32 *hlen, s32 *used, s32 *skip) {
    s32 end;
    SfdMpsChkEnd(hn, &end);
    if (end == 0 && len > hn->x028) {
        if (*hlen > 0) {
            *used = *hlen;
            *skip = *hlen;
        } else {
            *used = 1;
            *skip = 1;
        }
    }
}

static inline s32 SfdMpsAllZero(u8 *p, s32 n) {
    s32 i;
    for (i = 0; i < n; i++) {
        if ((s8)*p++ != 0) {
            return 0;
        }
    }
    return 1;
}

static inline s32 SfdMpsAtEnd(SfdMpsHn *hn, u8 *p) {
    SfdMpsHn *e = (SfdMpsHn *)((u8 *)hn + hn->sjin * sizeof(SfdMpsEnt));
    if (e->ent[0].x10 == 0 && (e->ent[0].x20 != 0 || e->ent[0].x24 != 0)) {
        return 0;
    }
    if (p == e->ent[0].buf + e->ent[0].size) {
        return 1;
    }
    return 0;
}

static inline void SfdMpsKeepHdr(SfdMpsHn *hn, void *mps, u8 *buf, s32 len) {
    SfdMpsSysInfo sys;
    SfdMpsInfo *info;
    SfdMpsHdr *hdr;
    s32 n;
    info = SfdMpsFrmInfo(hn);
    if (info == NULL || info->valid != 0) {
        return;
    }
    hdr = &info->hdr;
    fn_803D4970(mps, &sys);
    n = (len < 0xB0) ? len : 0xB0;
    if (sys.x0c > 0) {
        hdr->syslen = n;
    } else if (sys.x08 > 0) {
        hdr->psmlen = n;
        hdr = (SfdMpsHdr *)hdr->psm;
    } else {
        return;
    }
    fn_803D35D4(hdr, buf, n);
}


static inline s32 SfdMpsSjin(SfdMpsHn *hn) {
    s32 s;
    s = hn->sjin;
    return s;
}

static inline void SfdMpsFindPack(SfdMpsHn *hn, u8 *p, s32 len, s32 *skip) {
    s32 n;
    s32 cnt;
    *skip = 0;
    n = hn->x028;
    if (len >= n + 3 && SfdMpsAllZero(p, n) != 0) {
        *skip = n;
        return;
    }
    for (cnt = 0; len >= 4; cnt++, p++, len--) {
        if (fn_803D4874(p) & 0xD0000) {
            *skip = cnt;
            return;
        }
    }
    if (len > 0 && len < 4 && SfdMpsAtEnd(hn, p + len) != 0) {
        cnt += len;
    }
    *skip = cnt;
}

s32 fn_803F2BB8(SfdMpsHn *hn, u8 *buf, s32 len, s32 *used, s32 *skip, s32 rest) {
    s32 code;
    s32 sjin;
    void *mps;
    s32 err;
    SfdMpsWork *w;
    u32 flags;
    s32 hlen;
    s32 n;
    s32 pused;
    s32 res;
    err = 0;
    *skip = *used = code = 0;
    w = hn->work;
    sjin = SfdMpsSjin(hn);
    mps = w->mps;
    if (len >= 4) {
        code = fn_803D4874(buf);
        if (code == 0x80000) {
            if (hn->x1f94 < 0) {
                hn->x1f94 = fn_803EF478(hn, sjin) + 4;
            }
            w->x3c = 1;
        } else if (code != 0) {
            w->x3c = 0;
        }
    }
    if (SfdMpsCanRead(hn, code, len, rest) == 0) {
        return 0;
    }
    if (len >= 4) {
        code = fn_803D4874(buf);
    } else {
        code = 0;
    }
    fn_803D47C4(mps, fn_803FC0D8(hn, 0x57), fn_803FC0D8(hn, 0x58));
    fn_803D4770(mps, fn_803FC0D8(hn, 0x5B), fn_803FC0D8(hn, 0x5C));
    if (fn_803D46EC(mps, buf, len, &hlen, (s32 *)&flags) != 0) {
        err = fn_803F1478(hn, 0xFF000D03);
    }
    if (flags & 0x20000) {
        SfdMpsKeepHdr(hn, mps, buf, len);
    }
    if (flags == 0x80000 && fn_803F0864(hn) != 0) {
        hn->work->x20++;
        *used = 4;
        w->x158 = 4;
    } else if (flags == 0x80000 && fn_803F080C(hn) != 0) {
        *used = 4;
        w->x158 = 4;
    } else if (code == 0) {
        SfdMpsFindPack(hn, buf, len, skip);
        SfdMpsAddSkip(hn, w, used, skip);
    } else if ((flags & 0x40000) == 0) {
        SfdMpsSkipHdr(hn, len, &hlen, used, skip);
    } else {
        buf += hlen;
        len -= hlen;
        err = fn_803F2900(hn, buf, len, &pused, &res);
        if (res == 1) {
            *used = hlen + pused;
        }
        w->x158 = -1;
    }
    return err;
}

static inline s32 SfdMpsPut(SfdSj *sj, u8 *src, s32 n) {
    SfdChunk ck2;
    SfdChunk ck1;
    if (sj->vt->getnum(sj, 0) < n) {
        return 0;
    }
    sj->vt->getchunk(sj, 0, n, &ck1);
    fn_803D35D4(ck1.data, src, ck1.len);
    sj->vt->putchunk(sj, 1, &ck1);
    if (ck1.len == 0) {
        return 0;
    }
    n -= ck1.len;
    src += ck1.len;
    if (n > 0) {
        sj->vt->getchunk(sj, 0, n, &ck2);
        fn_803D35D4(ck2.data, src, ck2.len);
        sj->vt->putchunk(sj, 1, &ck2);
        if (ck2.len != n) {
            lbl_805CADD0++;
        }
    }
    return 1;
}

extern const SfdMpsFn lbl_805186C0[4];

s32 fn_803F2900(SfdMpsHn *hn, u8 *buf, s32 len, s32 *used, s32 *res) {
    s32 sub;
    SfdMpsWork *w;
    void *obj;
    s32 ok;
    s32 err;
    s32 id;
    s32 n;
    s32 type;
    SfdSj *sj;
    SfdMpsPkt pkt;
    s64 pts;
    SfdMpsCb fn;
    err = 0;
    *used = 0;
    *res = 0;
    w = hn->work;
    if (fn_803D48F0(w->mps, &pkt) != 0) {
        err = fn_803F1478(hn, 0xFF000D06);
    }
    n = pkt.len;
    id = pkt.id;
    type = pkt.type;
    sub = pkt.sub;
    pts = pkt.pts;
    if (n < 0) {
        return fn_803F1478(hn, 0xFF000D0E);
    }
    if (n == 0) {
        *used = 0;
        *res = 1;
        return 0;
    }
    if (len < n) {
        if (fn_803EF280(hn, hn->sjin) == 1) {
            SfdMpsSetAll(hn);
        }
        return 0;
    }
    sj = w->stm[id - 0xBC];
    if (sj != NULL) {
        obj = w->obj;
        fn = w->fn;
        ok = SfdMpsPut(sj, buf, n);
        if (ok == 1 && fn != NULL) {
            fn(obj, id);
        }
        *res = ok;
    } else {
        *res = lbl_805186C0[type](hn, sub, buf, n, pts);
    }
    switch (*res) {
    case 1:
        *used = n;
        break;
    case 0:
        break;
    default:
        err = *res;
        break;
    }
    return err;
}

s32 fn_803F276C(SfdMpsHn *hn, s32 a, u8 *buf, s32 len, s64 pts) {
    SfdMpsWork *w;
    s32 id;
    s32 c;
    if (fn_803FC0D8(hn, 6) == 0) {
        return 1;
    }
    w = hn->work;
    if (w->x38 == -1) {
        w->x38 = a;
    }
    if (w->x30 == -1) {
        w->x30 = a;
    }
    id = fn_803FC0D8(hn, 0x1E);
    if (id != -1) {
        if (fn_803FC0D8(hn, 0x37) != 0) {
            c = w->x28 > a;
        } else {
            c = a == w->x30;
        }
        if (c != 0) {
            w->x38 = id;
        }
    }
    w->x28 = a;
    if (w->x38 != a) {
        return 1;
    }
    if (pts >= 0) {
        w->x10 = (pts < w->x10) ? pts : w->x10;
        w->x18 = (pts < w->x18) ? pts : w->x18;
    }
    return fn_803F202C(hn, hn->sja, buf, len, pts);
}

static inline s32 SfdMpsIsSeqTop(u8 *p, s32 n) {
    u8 c;
    if (n < 4) {
        return 0;
    }
    if (p[0] != 0) {
        return 0;
    }
    if (p[1] != 0) {
        return 0;
    }
    if (p[2] != 1) {
        return 0;
    }
    c = p[3];
    if ((u8)c == 0xB3) {
        return 1;
    }
    return (u8)c == 0xB8;
}

s32 fn_803F2528(SfdMpsHn *hn, s32 a, u8 *buf, s32 len, s64 pts) {
    SfdMpsWork *w;
    s32 id;
    s32 c;
    s32 v;
    if (fn_803FC0D8(hn, 5) == 0) {
        return 1;
    }
    w = hn->work;
    if (w->x34 == -1) {
        switch (fn_803FC0D8(hn, 0x3B)) {
        case 1:
            v = a;
            break;
        case 2:
            if (SfdMpsUpdNum(hn) >= 2) {
                v = 2;
            } else {
                v = a;
            }
            break;
        case 0:
        default:
            v = a;
            break;
        }
        w->x34 = v;
    }
    if (w->x2c == -1) {
        w->x2c = a;
    }
    id = fn_803FC0D8(hn, 0x1D);
    if (id != -1) {
        if (fn_803FC0D8(hn, 0x37) != 0) {
            c = w->x24 > a;
        } else {
            c = a == w->x2c;
        }
        if (c != 0 && w->x34 != id && SfdMpsIsSeqTop(buf, len) != 0) {
            w->x34 = id;
        }
    }
    w->x24 = a;
    if (w->x34 != a) {
        return 1;
    }
    return fn_803F202C(hn, hn->sjv, buf, len, pts);
}

static inline s32 SfdMpsSend(SfdMpsHn *hn, s32 a, u8 *buf, s32 len) {
    SfdMpsOut o;
    SfdSj *sj;
    void (*fn1)(void *hn, s32 a);
    void (*fn2)(void *obj, s32 a);
    void *obj;
    s32 ok;
    if (hn->sjp == 8) {
        return 1;
    }
    fn_803EFB70(hn, hn->sjp, a, &o);
    sj = o.sj;
    fn1 = o.fn1;
    fn2 = o.fn2;
    obj = o.obj;
    if (sj == NULL) {
        return 1;
    }
    ok = SfdMpsPut(sj, buf, len);
    if (ok == 1) {
        if (fn1 != NULL) {
            fn1(hn, a);
        }
        if (fn2 != NULL) {
            fn2(obj, a);
        }
    }
    return ok;
}

s32 fn_803F21C4(SfdMpsHn *hn, s32 a, u8 *buf, s32 len, s64 pts) {
    s32 out;
    if (fn_803F11A4(hn, a, buf, len, &out) != 0) {
        if (out != 0) {
            buf -= 0x12;
            len += 0x12;
            SfdMpsSend(hn, 0, buf, len);
        }
        return 1;
    }
    return SfdMpsSend(hn, a, buf, len);
}

s32 fn_803F21BC(SfdMpsHn *hn, s32 a, u8 *buf, s32 len, s64 pts) {
    return 1;
}

s32 fn_803F202C(SfdMpsHn *hn, s32 sj, u8 *buf, s32 len, s64 pts) {
    s32 err;
    SfdSjInfo si;
    u8 *d1;
    s32 l1;
    u8 *d2;
    s32 x14;
    SfdMpsPts rec;
    SfdMpsPrv prv;
    s32 full;
    if ((err = fn_803EFA14(hn, sj, &si)) != 0) {
        return err;
    }
    l1 = si.c1.len;
    d1 = si.c1.data;
    d2 = si.c2.data;
    x14 = si.x14;
    if (len > l1 + si.c2.len) {
        return 0;
    }
    if (sj == 1) {
        if (pts >= 0) {
            if (fn_803FB488(hn, sj) != 0) {
                return 0;
            }
            rec.pts = pts;
            rec.data = d1;
            rec.len = len;
            if ((err = fn_803FB60C(hn, sj, &rec, &full)) != 0) {
                return err;
            }
        }
    } else if (sj == 2 && lbl_805DD690 != NULL) {
        prv.pts = pts;
        prv.len = len;
        if (lbl_805DD690(hn->x12e0, &prv) == -1) {
            return 0;
        }
    }
    if (len <= l1) {
        fn_803D35D4(d1, buf, len);
    } else {
        fn_803D35D4(d1, buf, l1);
        fn_803D35D4(d2, buf + l1, len - l1);
    }
    if ((err = fn_803EF790(hn, sj, len, x14)) != 0) {
        return err;
    }
    return 1;
}

static inline void SfdMpsRate(SfdMpsHn *hn, void *mps) {
    SfdMpsStm stm;
    fn_803D4A08(mps, &stm, 1);
    if (stm.x10 != -1) {
        hn->x928 = stm.x10;
    }
}

static inline void SfdMpsSetInfo(SfdMpsHn *hn) {
    SfdMpsWork *w;
    SfdMpsInfo *info;
    info = SfdMpsFrmInfo(hn);
    if (info != NULL) {
        w = hn->work;
        if (w->x18 != 0x7FFFFFFFFFFFFFFFLL) {
            hn->xe88 = w->x18 - info->x20;
            if (info->valid == 0) {
                info->x04 = hn->x924 * 50;
                info->x08 = hn->x928;
                info->x0c = w->x04;
                info->x10 = w->x08;
                info->x18 = hn->xe80;
                info->x20 = w->x10;
                info->x28 = w->x2c;
                info->x2c = w->x30;
            }
        }
    }
}

void fn_803F1CB0(SfdMpsHn *hn) {
    s32 a;
    s32 b;
    s32 c;
    s32 lim;
    SfdMpsHn *e;
    s32 n;
    void *mps;
    SfdMpsWork *w;
    SfdMpsSys sys;
    SfdMpsInfo *info;
    SfdMpsUpdNum(hn);
    a = fn_803EF2A0(hn, hn->sja);
    b = fn_803EF2A0(hn, hn->sjv);
    c = fn_803EF2A0(hn, hn->sjp);
    if ((a | b | c) != 1 && fn_803EF2A0(hn, hn->sjin) == 1) {
        e = (SfdMpsHn *)((u8 *)hn + hn->sjin * sizeof(SfdMpsEnt));
        n = hn->x008;
        lim = hn->xa64;
        if (n <= 0) {
            n = e->ent[0].size;
        }
        if (n <= 0) {
            n = lim;
        }
        if (n < lim) {
            lim = n;
        }
        if (fn_803EF3E4(hn, 0) >= lim) {
            fn_803EF2B0(hn, hn->sja, 1);
            fn_803EF2B0(hn, hn->sjv, 1);
            fn_803EF2B0(hn, hn->sjp, 1);
        }
    }
    w = hn->work;
    mps = w->mps;
    fn_803D4AB4(mps, &sys);
    if (sys.x0c != -1 && sys.x0c > 0) {
        hn->x924 = sys.x0c;
    }
    SfdMpsRate(hn, mps);
    if (hn->x930 == -1) {
        hn->x930 = w->x08;
    }
    if (hn->x934 == -1) {
        hn->x934 = w->x04;
    }
    w = hn->work;
    if (fn_803FC0D8(hn, 6) != 0 && fn_803FC0D8(hn, 0x50) != 0 && fn_803EF3E4(hn, 2) == 0 &&
        w->x08 == 0 && fn_803FDD24(hn, 6) != 0) {
        fn_803FC178(hn, 6, 0);
    }
    if (fn_803FC0D8(hn, 5) != 0 && fn_803FC0D8(hn, 0x4F) != 0 && fn_803EF3E4(hn, 1) == 0 &&
        w->x04 == 0 && fn_803FDD24(hn, 7) != 0) {
        fn_803FC178(hn, 5, 0);
    }
    SfdMpsSetInfo(hn);
}

static inline void SfdMpsClearStm(SfdMpsWork *w, s32 n) {
    s32 i;
    for (i = 0; i < n; i++) {
        w->stm[i] = NULL;
    }
}

s32 fn_803F1AF0(SfdMpsHn *hn) {
    SfdMpsWork *w;
    void *mps;
    w = &hn->mpswork;
    hn->work = w;
    w->mps = NULL;
    w->x04 = 0;
    w->x08 = 0;
    w->x10 = 0x7FFFFFFFFFFFFFFFLL;
    w->x18 = 0x7FFFFFFFFFFFFFFFLL;
    w->x20 = 0;
    w->x24 = 0x7FFFFFFF;
    w->x28 = 0x7FFFFFFF;
    w->x2c = -1;
    w->x30 = -1;
    w->x34 = -1;
    w->x38 = -1;
    w->x3c = 0;
    SfdMpsClearStm(w, 0x44);
    w->fn = NULL;
    w->obj = NULL;
    w->x158 = -1;
    mps = fn_803D4BBC();
    if (mps == NULL) {
        return fn_803F1478(NULL, 0xFF000D08);
    }
    if (fn_803D4D6C(mps, fn_803F1AD0, hn) != 0) {
        fn_803D4B24(mps);
        return fn_803F1478(NULL, 0xFF000D09);
    }
    w->mps = mps;
    return 0;
}

void fn_803F1AD0(void *obj, s32 code) {
    fn_803F1478(obj, code);
}

s32 fn_803F1A7C(SfdMpsHn *hn) {
    if (fn_803D4B24(hn->work->mps) != 0) {
        return fn_803F1478(hn, 0xFF000D0A);
    }
    return 0;
}

s32 fn_803F1A74(void) {
    return 0;
}

s32 fn_803F1A6C(void) {
    return 0;
}

s32 fn_803F1A64(void) {
    return 0;
}

s32 fn_803F1A5C(void) {
    return 0;
}

s32 fn_803F1A34(SfdMpsHn *hn) {
    return fn_803F1478(hn, 0xFF000D0B);
}

s32 fn_803F1A0C(SfdMpsHn *hn) {
    return fn_803F1478(hn, 0xFF000D0B);
}

s32 fn_803F19E4(SfdMpsHn *hn) {
    return fn_803F1478(hn, 0xFF000D0B);
}

s32 fn_803F19BC(SfdMpsHn *hn) {
    return fn_803F1478(hn, 0xFF000D0B);
}

s32 fn_803F1890(SfdMpsHn *hn) {
    SfdMpsInfo *info;
    SfdMpsHdr *hdr;
    void *mps;
    SfdMpsWork *w;
    s32 e1;
    s32 e2;
    s32 used;
    s32 flags;
    s32 err;
    info = SfdMpsFrmInfo(hn);
    if (info == NULL) {
        return 0;
    }
    if (info->valid == 0) {
        return 0;
    }
    w = hn->work;
    fn_803F0FB4(hn);
    hdr = &info->hdr;
    mps = w->mps;
    e1 = fn_803D46EC(mps, hdr->sys, hdr->syslen, &used, &flags);
    e2 = fn_803D46EC(mps, hdr->psm, hdr->psmlen, &used, &flags);
    if (e1 != 0 || e2 != 0) {
        err = fn_803F1478(hn, 0xFF000D0D);
    } else {
        err = 0;
    }
    if (err != 0) {
        return err;
    }
    w->x2c = info->x28;
    w->x30 = info->x2c;
    hn->xe80 = info->x18;
    w->x10 = info->x20;
    return 0;
}

const SfdTrnIf lbl_80518688 = {
    {
        fn_803F344C, fn_803F3428, fn_803F3408, fn_803F1AF0, fn_803F1A7C, fn_803F1A74, fn_803F1A6C,
        fn_803F1A64, fn_803F1A5C, fn_803F1A34, fn_803F1A0C, fn_803F19E4, fn_803F19BC, fn_803F1890,
    },
};

const SfdMpsFn lbl_805186C0[4] = {
    fn_803F276C, fn_803F2528, fn_803F21C4, fn_803F21BC,
};
