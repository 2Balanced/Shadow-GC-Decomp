/* CRI MWSFD, 0x80403EC4..0x80406894: handle creation and destruction (MWSFCRE in its messages:
 * MWSFCRE_DestroySfd, MWSFCRE_ResetSfdHn, MWSFCRE_SetSupplySj, mwsfcre_AttachPicUsrBuf;
 * mwPlyCreateSofdec, mwPlyCalcWorkCprmSfd, MwsfdCrePrm, MWSFD_Malloc).
 *
 * File boundaries: its .rodata starts on an 8-byte boundary with three stream-module tables
 * (0x80519400, 0x80519424, 0x80519448; pointers into SFD's .rodata) and the string pool that
 * runs to the MWSFD banner at 0x80519950; .data: the 0x110-byte creation table at 0x80569D20 (8-byte
 * aligned, after the frame file's jump table); .bss: 0x805DD808..0x805DD878 (the work-area
 * sizes). The last user of the pool is fn_804066B8; the main file starts at fn_80406894.
 * The pool keeps the messages of functions retail does not link (MWSFD_Malloc, which the code has
 * expanded everywhere, mwPlyGetHdrInf, mwPlyAttachPicUsrBuf); they stand here as uncalled
 * stand-ins that the linker drops.
 *
 * Status (wave 46): NonMatching, 5/9 written functions match (MWSFCRE_DestroySfd,
 * MWSFCRE_ResetSfdHn, MWSFCRE_SetSupplySj, mwPlyCalcWorkCprmSfd; names from their messages).
 * Left: fn_80404038 (69 rows, register colouring only: retail colours the handle first, ahead of
 * the pool base; wave 47 trace: both are set aside, the handle is pushed in the second pass at 25
 * neighbours and the base after it at 20, so the base is coloured first; retail needs the handle
 * still at 29 or more there, four more coalesced copies (a kept malloc result adds two)), fn_8040629C (12 rows: the width/height registers and the struct copy of the
 * user's picture buffers), fn_804066B8 (shape not yet found: retail keeps the work-size sum
 * unfolded, 0x20 + 0x840 + 0x4800 added one by one, and loads every field up front). Not written:
 * mwPlyCreateSofdec (0x804042FC, 4148 bytes; MWSFCRE_DestroySfd is expanded six times in it) and
 * fn_8040543C (3680 bytes); their messages and the two pool constants (0.5f, the int-to-float
 * double) stand here in stand-ins so the pool keeps retail's layout (it does, byte for byte).
 * C, built with cflags_cri_sf. */
#include "CRI/c8.h"

struct SfdTrnIf;
extern const struct SfdTrnIf lbl_80518560;
extern const struct SfdTrnIf lbl_805185C0;
extern const struct SfdTrnIf lbl_80518650;
extern const struct SfdTrnIf lbl_80518688;
extern const struct SfdTrnIf lbl_805186D0;
extern const struct SfdTrnIf lbl_80518988;
extern const struct SfdTrnIf lbl_805189C0;

/* A pair of picture buffers. */
typedef struct MwsfcrePics {
    void *a;
    void *b;
} MwsfcrePics;

/* The work-area sizes worked out at creation. */
typedef struct MwsfcreWk {
    Sint32 n;                                   /* 0x00: picture buffers the user set */
    Sint32 size;                                /* 0x04 */
    MwsfcrePics pics[8];                        /* 0x08 */
    Sint32 f48;
    Sint32 f4C;
    Sint32 f50;
    Sint32 f54;
    Sint32 f58;
    Sint32 f5C;
    Sint32 f60;
    Sint32 f64;
    Sint32 f68[2];
} MwsfcreWk;

/* A user-data buffer (the pointer at MwPly +0x178). */
typedef struct MwsfcreUsrBuf {
    char *buf;
    Sint32 total;
    Sint32 size;
} MwsfcreUsrBuf;

void fn_804030F8(const char *format, ...);
Sint32 fn_80406A78(Sint32 err);
MwsfdWork *fn_80406EB0(void);
Sint32 fn_80406B80(void);
void fn_8040707C(MwPly *ply);
void fn_804038DC(MwPly *ply);
Sint32 fn_80403E04(void *sfx);
void fn_803C86F4(void *sj);
void fn_8040346C(void *adxt);
Sint32 fn_803F9D5C(void *sfd);
void fn_80408048(MwStm *stm);
Sint32 fn_80403E44(Sint32 w, Sint32 h);
Sint32 fn_804039A0(MwsfdCrePrm *cprm);
Sint32 fn_803F9BF0(void *sfd);
Sint32 fn_803F13AC(void *sfd, void (*func)(void *obj, Sint32 err), void *obj);
void fn_803F83FC(void *sfd, void *buf, Sint32 n, Sint32 size);
Sint32 fn_803F9528(void *sfd, void *sj);
void fn_80406894(void *obj, Sint32 err);
Sint32 fn_804066B8(MwsfdCrePrm *cprm);

static const struct SfdTrnIf *const mwsfcre_trn_all[9] = {
    &lbl_80518650, &lbl_80518688, &lbl_805186D0, &lbl_80518560,
    &lbl_805189C0, &lbl_805185C0, &lbl_80518988,
};
static const struct SfdTrnIf *const mwsfcre_trn_vid[9] = {
    &lbl_80518650, &lbl_805186D0, &lbl_805189C0,
};
static const struct SfdTrnIf *const mwsfcre_trn_sfd[9] = {
    &lbl_80518650, &lbl_80518688, &lbl_805186D0, &lbl_805189C0, &lbl_80518988,
};

const struct SfdTrnIf *const *lbl_80569D20[68] = {
    mwsfcre_trn_all, mwsfcre_trn_vid, mwsfcre_trn_sfd,
};

MwsfcreWk lbl_805DD808;

static inline void *mwsfcre_Malloc(MwPly *ply, Sint32 size) {
    void *p;
    if (ply->nAlloc >= 32) {
        fn_804030F8("E2053001 MWSFD_Malloc: cnt over.");
        return NULL;
    }
    if (size < 0) {
        return NULL;
    }
    if (ply->wkBuf != NULL) {
        if (ply->wkUsed + size > ply->wkSize) {
            p = NULL;
        } else {
            p = ply->wkPtr;
            ply->wkPtr += size;
            ply->wkUsed += size;
        }
    } else {
        MwsfdWork *w = fn_80406EB0();
        p = w->malloc(w->mobj, size);
    }
    if (p != NULL) {
        ply->alloc[ply->nAlloc] = p;
        ply->nAlloc++;
    }
    return p;
}

static inline void mwsfcre_FreeAll(MwPly *ply) {
    Sint32 i;
    Sint32 idx;
    void *p;
    for (i = 0; i < 32; i++) {
        idx = 31 - i;
        p = ply->alloc[idx];
        if (p != NULL) {
            if (ply->wkBuf == NULL) {
                MwsfdWork *w = fn_80406EB0();
                w->free(w->mobj, p);
            }
            ply->nAlloc--;
            ply->alloc[idx] = NULL;
        }
    }
}

static inline Sint32 mwsfcre_FrmSize(Sint32 w, Sint32 h) {
    Sint32 h16;
    Sint32 w16;
    w16 = (w + 15) / 16 * 16;
    h16 = (h + 15) / 16 * 16;
    return h16 * ((w16 + 31) / 32 * 32) + (h16 / 2) * ((w16 / 2 + 31) / 32 * 32) * 2 + 0x20;
}

/* Uncalled stand-ins: retail does not link them; they keep their messages in the pool. */
static void *MWSFD_Malloc(MwPly *ply, Sint32 size) {
    return mwsfcre_Malloc(ply, size);
}

static void mwPlyGetHdrInf(void) {
    fn_804030F8("E204161: mwPlyGetHdrInf(): NULL pointer");
    fn_804030F8("E204162: mwPlyGetHdrInf(): bufsize error");
}

void MWSFCRE_DestroySfd(MwPly *ply) {
    if (ply == NULL) {
        return;
    }
    fn_8040707C(ply);
    ply->used = 0;
    fn_804038DC(ply);
    if (ply->sfx != NULL) {
        fn_80403E04(ply->sfx);
    }
    if (ply->sj != NULL) {
        fn_803C86F4(ply->sj);
    }
    if (ply->adxt != NULL) {
        fn_8040346C(ply->adxt);
    }
    if (ply->sj1C0 != NULL) {
        ply->sj1C0->vtbl->destroy(ply->sj1C0);
    }
    if (ply->sj1E0 != NULL) {
        ply->sj1E0->vtbl->destroy(ply->sj1E0);
    }
    if (ply->sfd != NULL && fn_803F9D5C(ply->sfd) != 0) {
        fn_80406A78(-0x132);
        fn_804030F8("E20010703E MWSFCRE_DestroySfd: ");
    }
    fn_80408048(&ply->stm);
    mwsfcre_FreeAll(ply);
    if (ply->nAlloc != 0) {
        fn_804030F8("E2053005: forgot free.");
    }
    memset(ply, 0, sizeof(MwPly));
    ply->used = 0;
}

Sint32 fn_80404038(MwPly *ply) {
    MwsfdCrePrm *cprm = &ply->cprm;
    Sint32 size = fn_80403E44(ply->cprm.f08, ply->cprm.f0C);
    void *p = mwsfcre_Malloc(ply, size);
    if (p == NULL) {
        fn_804030F8("E2053003: not enough work: sfx_wk");
        mwsfcre_FreeAll(ply);
        return -1;
    }
    ply->sfxWk = p;
    ply->sfxWkSize = size;
    if (fn_804039A0(cprm) == 1) {
        p = mwsfcre_Malloc(ply, 0x20000);
        if (p == NULL) {
            fn_804030F8("E2053004: not enough work: ainfsj_buf");
            mwsfcre_FreeAll(ply);
            return -1;
        }
        ply->f180 = p;
        ply->f184 = 0x20000;
    } else {
        ply->f180 = NULL;
        ply->f184 = 0;
    }
    return 0;
}

/* Not written yet: mwPlyCreateSofdec (0x804042FC); its messages stand here. */
static float mwsfcre_CreateMsgs(float f, Sint32 i) {
    fn_804030F8("E3012102: Buffer format is invalid.");
    fn_804030F8("E4110901: Number of frame pool exceeds 14.");
    fn_804030F8("E1122612 mwPlyCreateSofdec : cprm is NULL.");
    fn_804030F8("E4061801 mwPlyCreateSofdec: Number of MWPLY handles exceeds its maximum number.");
    fn_804030F8("E2053006 mwPlyCreateSofdec: Didn't set malloc/free func.");
    fn_804030F8("E2012 mwPlyCreate:can't create SFD");
    fn_804030F8("E02120501: Internal Error: mwsfcre_AttachPicUsrBuf().");
    fn_804030F8("E02120502: mwsfcre_AttachPicUsrBuf(): usrdatbuf is short.");
    f *= 0.5f;
    fn_804030F8("E2013 mwPlyCreate:can't create SJ");
    fn_804030F8("E2020 mwPlyCreate:can't create SJ");
    fn_804030F8("E201185: can't create SfxHn");
    fn_804030F8("E201212 mwPlyCreate: can't set AddInfSJ");
    return f + (float)i;
}

Sint32 MWSFCRE_ResetSfdHn(MwPly *ply) {
    Sint32 n;
    Sint32 size;
    char *buf;
    MwsfcreUsrBuf *ub;
    void *sfd = ply->sfd;
    ply->sfd = NULL;
    if (fn_803F9BF0(sfd) != 0) {
        fn_804030F8("E0203261: MWSFCRE_ResetSfdHn: SFD_Stop() failed.");
        return -1;
    }
    ply->sfd = sfd;
    if (fn_803F13AC(sfd, fn_80406894, ply) != 0) {
        fn_80406A78(-0x12F);
        fn_804030F8("E0203262: MWSFCRE_ResetSfdHn: SFD_SetErrFn() failed.");
        return -1;
    }
    ub = (MwsfcreUsrBuf *)ply->f178;
    if (ub == NULL) {
        fn_804030F8("E02120501: Internal Error: mwsfcre_AttachPicUsrBuf().");
    } else {
        n = ply->cprm.nfrm;
        size = ub->size;
        buf = ub->buf;
        if (ub->total < (n + 3) * size) {
            fn_804030F8("E02120502: mwsfcre_AttachPicUsrBuf(): usrdatbuf is short.");
        } else if (fn_80406B80() == 1) {
            fn_803F83FC(ply->sfd, buf, n + 3, size);
        }
    }
    return 0;
}

static void mwPlyAttachPicUsrBuf(void) {
    fn_804030F8("E02120503: mwPlyAttachPicUsrBuf(): bufsize is short.");
}

/* Not written yet: fn_8040543C; its messages stand here. */
static void mwsfcre_SetupMsgs(void) {
    fn_804030F8("E206011: MwsfdCrePrm: illigal buffmt.");
    fn_804030F8("E2053002: not enough work");
    fn_804030F8("E4041301: not enough work");
    fn_804030F8("E20010703C mwPlyCreateSofdec: create error");
    fn_804030F8("E20010703D mwPlyCreateSofdec: set errcb");
}

/* Allocates the two picture buffers, or takes them from the ones the user set. */
Sint32 fn_8040629C(MwPly *ply, MwsfdCrePrm *cprm, MwsfcrePics *out) {
    Sint32 ret = 0;
    Sint32 size = mwsfcre_FrmSize(cprm->f08, cprm->f0C);
    if (lbl_805DD808.n != 0) {
        if (lbl_805DD808.n < 2 || lbl_805DD808.size < size) {
            ret = -1;
            out->a = NULL;
            out->b = NULL;
        } else {
            out->a = lbl_805DD808.pics[0].a;
            out->b = lbl_805DD808.pics[0].b;
        }
    } else {
        out->a = mwsfcre_Malloc(ply, size);
        out->b = mwsfcre_Malloc(ply, size);
    }
    if (out->a == NULL || out->b == NULL) {
        ret = -1;
    }
    return ret;
}

typedef struct MwsfcreSupply {
    Sint32 type;
    MwObj *sj;
    Sint32 a;
    Sint32 b;
    Sint32 c;
    Sint32 d;
} MwsfcreSupply;

void MWSFCRE_SetSupplySj(MwPly *ply) {
    MwsfcreSupply s;
    MwObj *sj = ply->obj1BC;
    void *sfd = ply->sfd;
    if (sj == NULL) {
        return;
    }
    if (sj == ply->sj1E0) {
        s.type = 1;
        s.sj = sj;
        s.a = ply->f1E4;
        s.b = ply->f1E8;
        s.c = 0;
        s.d = 0;
    } else if (sj == ply->sj1C0) {
        s.type = 0;
        s.sj = sj;
        s.a = ply->f1C4;
        s.b = ply->f1C8;
        s.c = ply->f1CC;
        s.d = 0;
    } else {
        s.type = ply->f1D0;
        s.sj = sj;
        s.a = ply->f1D4;
        s.b = ply->f1D8;
        s.c = ply->f1DC;
        s.d = 0;
    }
    if (fn_803F9528(sfd, &s) != 0) {
        fn_80406A78(-0x138);
        fn_804030F8("E20010703B MWSFCRE_SetSupplySj: ");
    }
}

static inline Sint32 mwsfcre_SfxWk(MwsfdCrePrm *cprm) {
    Sint32 sfx = fn_80403E44(cprm->f08, cprm->f0C);
    if (fn_804039A0(cprm) == 1) {
        sfx += 0x20000;
    }
    return sfx;
}

Sint32 mwPlyCalcWorkCprmSfd(MwsfdCrePrm *cprm) {
    Sint32 base;
    Sint32 sfx;
    if (cprm == NULL) {
        fn_804030F8("E1122613 mwPlyCalcWorkCprmSfd: cprm is NULL.");
        return 0;
    }
    base = fn_804066B8(cprm);
    sfx = mwsfcre_SfxWk(cprm);
    return base + sfx;
}

/* The work size of a player without the SFX work. */
Sint32 fn_804066B8(MwsfdCrePrm *cprm) {
    Sint32 n = cprm->f14;
    Sint32 rate = cprm->f04;
    Sint32 w60;
    Sint32 w5C;
    Sint32 w58;
    Sint32 w48;
    Sint32 w4C;
    Sint32 w64;
    Sint32 w54;
    Sint32 w50;
    Sint32 nfrm;
    Sint32 w;
    Sint32 h;
    Sint32 size;
    if (n <= 0) {
        n = 1;
    }
    if (cprm->ftype == 2) {
        w60 = 0;
        w5C = 0;
        w58 = 0;
        w48 = 0;
        w4C = 0;
        w64 = n * (rate / 8 / 2048 * 2048);
    } else if (cprm->ftype == 3) {
        w60 = 0;
        w58 = 0;
        w48 = 0;
        w4C = 0;
        w64 = n * (rate / 8 / 2048 * 2048);
        w5C = rate / 8 / 2048 * 2048 / 2 + 0x800;
    } else {
        w60 = 0;
        w4C = 0xC1C0;
        w58 = 0x5DCC;
        w48 = 0x5F0C;
        w64 = n * (rate / 8 / 2048 * 2048);
        w5C = rate / 8 / 2048 * 2048 / 2 + 0x800;
    }
    if (lbl_805DD808.n != 0) {
        w54 = 0;
        w50 = 0;
    } else {
        if (cprm->bufFmt >= 4 || cprm->bufFmt < 0) {
            fn_804030F8("E206011: MwsfdCrePrm: illigal buffmt.");
        }
        nfrm = cprm->nfrm;
        w = cprm->f08;
        h = cprm->f0C;
        size = mwsfcre_FrmSize(w, h);
        w50 = nfrm * size;
        w54 = size * 2;
    }
    return w60 + (w5C + w58 + 0x20 + w64 + 0x840 + w54 + w50 + w48 + w4C + 0x4800);
}
