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
 * Data (wave 49): .rodata, .data and .bss match. .data is three SFD creation-parameter records (file
 * types 1 to 3), the video module's defaults (0x80569DEC), the audio module's (0x80569E10) and the
 * audio buffer granularity (0x80569E2C); .bss is thirteen separate variables (the user's picture
 * buffers and the work sizes), not one struct: fn_8040543C addresses them through a pooled .bss
 * base, which GC/2.7 makes only for separate objects. They are laid out in the order of first use,
 * which the uncalled stand-ins mwsfcre_BssOrderN fix (two per function: three references in one
 * function pool the base there and renumber fn_8040543C's pool bases).
 *
 * Status (wave 50): every function is written; NonMatching, 7/9 match (MWSFCRE_DestroySfd,
 * MWSFCRE_ResetSfdHn, MWSFCRE_SetSupplySj, mwPlyCalcWorkCprmSfd, fn_804066B8, fn_8040629C,
 * fn_8040543C). Closed in wave 50, both by redundant tests GC/2.7 leaves behind as branches:
 * - fn_8040629C's 'blt fail; bge ok' is the size test written twice with gotos (the second test,
 *   'usrBufSize >= size', reuses the compare and stays as a branch to the label after 'fail').
 * - fn_8040543C: mwsfcre_HasAudio's dead 'b' is case 4's block emptied late: case 4 stores 1 and
 *   breaks, cases 2/3 store 0 and return, default leaves ret unset (retail's 1 comes from the
 *   switch's join: GC/2.7 gives default the case-4 value). SetFrmBufs' frame size is a const
 *   block local: a plain local is a copy of mwsfcre_FrmSize's result that the allocator deletes,
 *   so the block was scheduled a second time after allocation (tools/schedtrace.py).
 * Left:
 * - fn_80404038 (69 rows, registers only: retail colours the handle first, ahead of the pool
 *   base; the handle is pushed in the second pass at 25 neighbours and must still have 29 there
 *   to be pushed after the base; colsim: only renumbering it above the base works). Wave 50
 *   (build/t sweeps with tools/alloctrace.py): only a call result kept in a block variable of
 *   its own adds a neighbour ('void *q = w->malloc(...); p = q;' in mwsfcre_Malloc: +2, 27);
 *   copies of single-assigned results (fn_80406EB0, fn_80403E44, fn_804039A0), loads, NULL
 *   stores and inline wrappers add none. Inline parameters taken as void * handles (the lever
 *   that fixed mwPlyCreateSofdec's destroy expansions) do not add copies here either.
 * - mwPlyCreateSofdec (241 rows, registers only, same instructions): retail colours the video work
 *   (r27) ahead of cprm (r26); ours has it the other way round, and the destroy/free expansions
 *   take one register higher. colsim: no single renumbering or neighbour change gives both. The
 *   destroy expansions' handle copy (r30) comes from the inline taking a void * handle.
 * Wave 55 (agent C4, tools/alloctrace.py replayed pass by pass): the handle (index 32) is scanned
 * in pass 2 with 25 neighbours (11 physical, 11 coalesced copies, 3 live: size, cprm and the pool
 * base), so it goes before the pool base (pushed later in the same pass); it needs 29 there.
 * Only `void *q = w->malloc(...); p = q;` in the allocator adds coalesced copies (+1 per
 * expansion, 27). Copies of the bump pointer or a NULL into p, longer copy chains, identity
 * inlines round any call, fn_804039A0's or fn_80403E44's result in a block or reused variable,
 * and the work getters through block variables add none. The pool base cannot go in pass 1 (49
 * at its scan, 20 of them physical or coalesced). A conditional handle (`hn ? hn : hn`) makes it
 * a declared local above the parameters but still below the pool base, and costs a test
 * (probes/CRI_mwsfcre_W55C4*.py).
 * Wave 56 (agent C4): fn_80404038 matches.  The handle needed 29 neighbours at its second-pass
 * scan (25 before): the bump allocation as an inline of its own (mwsfcre_WkAlloc, if/else into p)
 * and the cnt-over message through a named pointer add two never-pushed copies per allocator
 * expansion; the early-return form of WkAlloc adds one more and costs fn_8040629C's registers
 * (probes/CRI_mwsfcre_W56C4c..i.py).
 * Wave 56 (agent C4): mwPlyCreateSofdec matches, so the unit is Matching (9/9).  Three changes,
 * all needed (tools/colsim.py on the graph, then probes/CRI_mwsfcre_W56C4j..m.py):
 * - mwsfcre_AttachPicUsrBuf writes the frame count through a pointer to the caller's video work,
 *   and `#pragma opt_lifetimes off` round mwPlyCreateSofdec makes the two one node: the video
 *   work then goes ahead of cprm (r27/r26).
 * - The SFD parameter block (sfd, a, b, t) is an inline of its own: its locals are numbered
 *   between the destroy expansions' free loops and AttachPicUsrBuf's locals, so they are coloured
 *   after AttachPicUsrBuf's (r24/r25) and ahead of the loops; the third of them takes r23, which the
 *   loops' element then reuses (i r24, element r23, offset r25).  As the caller's locals they were
 *   coloured last, and the loops took r24/r25/r27.
 * - Declaration orders: AttachPicUsrBuf buf, size, ub; the block t, a, b, sfd (f anywhere).
 *  * C, built with cflags_cri_sf. */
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

/* The work-area sizes worked out at creation, and the picture buffers the user set. */
typedef struct MwsfcreWk {
    Sint32 n;                                   /* 0x00: picture buffers the user set */
    Sint32 size;                                /* 0x04: their size */
    void *bufs[16];                             /* 0x08 */
    Sint32 w48;                                 /* 0x48: audio work */
    Sint32 w4C;                                 /* 0x4C: audio work */
    Sint32 w50;                                 /* 0x50: the frame pool */
    Sint32 w54;                                 /* 0x54: the two decoding pictures */
    Sint32 w58;                                 /* 0x58 */
    Sint32 w5C;                                 /* 0x5C */
    Sint32 w60;                                 /* 0x60 */
    Sint32 w64;                                 /* 0x64: video work */
    Sint32 mpvWk;                               /* 0x68: the video work, aligned to 64 bytes */
    Sint32 f6C;
} MwsfcreWk;

/* SFD's creation parameters (fn_803FA2C4). */
typedef struct MwsfcreSfdPrm {
    const struct SfdTrnIf *const *trn;          /* 0x00: the transfer modules */
    void *buf;                                  /* 0x04 */
    Sint32 f08;                                 /* 0x08 */
    Sint32 f0C;                                 /* 0x0C */
    Sint32 f10;                                 /* 0x10 */
    Sint32 f14;
    Sint32 f18;
    Sint32 f1C;
    Sint32 f20;
    Sint32 f24;
    Sint32 f28;                                 /* 0x28 */
    Sint32 nfrm;                                /* 0x2C */
    Sint32 w;                                   /* 0x30 */
    Sint32 h;                                   /* 0x34 */
    Sint32 fmt;                                 /* 0x38 */
    void *wk;                                   /* 0x3C */
    Sint32 wkSize;                              /* 0x40 */
} MwsfcreSfdPrm;

/* The video module's parameters (fn_803F87EC). */
typedef struct MwsfcreMpvPrm {
    Sint32 pitch;                               /* 0x00 */
    Sint32 h2;                                  /* 0x04 */
    Sint32 w;                                   /* 0x08 */
    Sint32 h;                                   /* 0x0C */
    Sint32 f10;
    Sint32 w2;                                  /* 0x14 */
    Sint32 h3;                                  /* 0x18 */
    Sint32 nfrm;                                /* 0x1C */
    Sint32 f20;
} MwsfcreMpvPrm;

/* The audio module's parameters (fn_803EE9B0). */
typedef struct MwsfcreAdxPrm {
    Sint32 f00;
    Sint32 f04;
    void *wk0;                                  /* 0x08 */
    Sint32 f0C;
    Sint32 f10;
    Sint32 f14;
    void *wk1;                                  /* 0x18 */
} MwsfcreAdxPrm;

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
void fn_803FC224(void *sfd, Sint32 id, Sint32 value);
Sint32 fn_803F86B8(void *sfd, Sint32 id, Sint32 value);
MwObj *fn_803CA96C(void *buf, Sint32 size, Sint32 x);
MwObj *fn_803C97D4(void *buf, Sint32 size);
Sint32 fn_803FC04C(void *sfd, Sint32 idx, Sint32 *v);
void fn_80407928(MwPly *ply, Sint32 sw);
void fn_80407920(MwPly *ply, Sint32 sw);
void *fn_8040348C(MwObj *sj);
void fn_80406F08(MwPly *ply);
void *LSC_Create(MwObj *sj);
void fn_803C86EC(void *sj, void *adxt);
void *fn_80403E24(void *wk, Sint32 size, Sint32 w, Sint32 h);
void fn_80403A44(MwPly *ply, Sint32 mode);
MwObj *fn_80403914(MwPly *ply);
Sint32 fn_80403870(MwPly *ply);
void fn_80403854(MwPly *ply);
void fn_80402918(MwPly *ply);
void fn_804028C0(MwPly *ply);
void *fn_8040543C(MwPly *ply, MwsfdCrePrm *cprm);
Sint32 fn_8040629C(MwPly *ply, MwsfdCrePrm *cprm, MwsfcrePics *out);
void fn_803F87EC(MwsfcreMpvPrm *prm, MwsfcrePics *pics, void **bufs);
void fn_803EE9B0(MwsfcreAdxPrm *prm);
void *fn_803FA2C4(MwsfcreSfdPrm *prm, void *arg);

// lbl_80519400: mwsfcre trn all
static const struct SfdTrnIf *const lbl_80519400[9] = {
    &lbl_80518650, &lbl_80518688, &lbl_805186D0, &lbl_80518560, NULL,
    NULL,          &lbl_805189C0, &lbl_805185C0, &lbl_80518988,
};
// lbl_80519424: mwsfcre trn vid
static const struct SfdTrnIf *const lbl_80519424[9] = {
    &lbl_80518650, NULL, &lbl_805186D0, NULL, NULL, NULL, &lbl_805189C0, NULL, NULL,
};
// lbl_80519448: mwsfcre trn sfd
static const struct SfdTrnIf *const lbl_80519448[9] = {
    &lbl_80518650, &lbl_80518688, &lbl_805186D0, NULL, NULL, NULL, &lbl_805189C0, NULL, &lbl_80518988,
};

/* SFD's creation parameters by file type (1 to 3), then the defaults of the video and audio
 * modules, which the creation fills in. */
MwsfcreSfdPrm lbl_80569D20 = {lbl_80519400, NULL, 0x10000, 0x50800, 0x12000, 0, 0, 0, 0, 0, 0x800, 3, 0, 0, 3, NULL, 0};
MwsfcreSfdPrm lbl_80569D64 = {lbl_80519424, NULL, 0x10000, 0x50800, 0x12000, 0, 0, 0, 0, 0, 0x800, 3, 0, 0, 3, NULL, 0};
MwsfcreSfdPrm lbl_80569DA8 = {lbl_80519448, NULL, 0x10000, 0x50800, 0x12000, 0, 0, 0, 0, 0, 0x800, 3, 0, 0, 3, NULL, 0};
MwsfcreMpvPrm lbl_80569DEC = {0xC0, 0xF0, 0x160, 0x1E0, 0, 0x160, 0x1E0, 4, 0};
MwsfcreAdxPrm lbl_80569E10 = {0x5DCC, 0x120, NULL, 2, 0xBB80, 0xC1C0, NULL};
Sint32 lbl_80569E2C = 0x800;

Sint32 mwsfcre_nUsrBuf;
Sint32 mwsfcre_usrBufSize;
void *mwsfcre_usrBuf[16];
// lbl_805DD850: mwsfcre wk 48
Sint32 lbl_805DD850;
// lbl_805DD854: mwsfcre wk 4 c
Sint32 lbl_805DD854;
// lbl_805DD858: mwsfcre wk 50
Sint32 lbl_805DD858;
// lbl_805DD85C: mwsfcre wk 54
Sint32 lbl_805DD85C;
// lbl_805DD860: mwsfcre wk 58
Sint32 lbl_805DD860;
// lbl_805DD864: mwsfcre wk 5 c
Sint32 lbl_805DD864;
// lbl_805DD868: mwsfcre wk 60
Sint32 lbl_805DD868;
// lbl_805DD86C: mwsfcre wk 64
Sint32 lbl_805DD86C;
Sint32 mwsfcre_mpvWk;
// lbl_805DD874: mwsfcre wk 6 c
Sint32 lbl_805DD874;

/* Uncalled stand-ins that the linker drops: GC/2.7 lays out uninitialised variables in the order
 * of their first use, and these name them in retail's .bss order. At most two per function: a
 * function that uses three gets a pooled .bss base, and that renumbers the pool bases of
 * fn_8040543C (retail colours the .rodata base first, then .bss, then .data). */
static void mwsfcre_BssOrder0(void) {
    mwsfcre_nUsrBuf = 0;
    mwsfcre_usrBufSize = 0;
}
static void mwsfcre_BssOrder1(void) {
    mwsfcre_usrBuf[0] = 0;
    lbl_805DD850 = 0;
}
static void mwsfcre_BssOrder2(void) {
    lbl_805DD854 = 0;
    lbl_805DD858 = 0;
}
static void mwsfcre_BssOrder3(void) {
    lbl_805DD85C = 0;
    lbl_805DD860 = 0;
}
static void mwsfcre_BssOrder4(void) {
    lbl_805DD864 = 0;
    lbl_805DD868 = 0;
}
static void mwsfcre_BssOrder5(void) {
    lbl_805DD86C = 0;
    mwsfcre_mpvWk = 0;
}
static void mwsfcre_BssOrder6(void) {
    lbl_805DD874 = 0;
}

/* MWSFD_Malloc's bump allocation from the creation work area: NULL when it does not fit.  As an
 * inline of its own (its result copied into the allocator's p) and with the cnt-over message
 * through a named pointer, every expansion leaves two more never-pushed copies beside the handle:
 * fn_80404038's handle then has the 15 coalesced neighbours that colour it first (r31, ahead of
 * the pool base) while fn_8040629C's picture pointer stays at 12 (wave 56). */
static inline void *mwsfcre_WkAlloc(MwPly *ply, Sint32 size) {
    void *p;
    if (ply->wkUsed + size > ply->wkSize) {
        p = NULL;
    } else {
        p = ply->wkPtr;
        ply->wkPtr += size;
        ply->wkUsed += size;
    }
    return p;
}

static inline void *mwsfcre_Malloc(MwPly *ply, Sint32 size) {
    void *p;
    if (ply->nAlloc >= 32) {
        const char *msg = "E2053001 MWSFD_Malloc: cnt over.";
        fn_804030F8(msg);
        return NULL;
    }
    if (size < 0) {
        return NULL;
    }
    if (ply->wkBuf != NULL) {
        p = mwsfcre_WkAlloc(ply, size);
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

static inline void mwsfcre_DestroySfd(void *hn) {
    MwPly *ply = hn;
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

void MWSFCRE_DestroySfd(MwPly *ply) {
    mwsfcre_DestroySfd(ply);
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

/* Uncalled stand-in that the linker drops: it pools mwPlyCreateSofdec's messages and constants
 * in retail's order (the function itself uses them in another order). */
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

/* Fields of the player that the shared MwPly layout keeps as padding. */
typedef struct MwsfcrePlyExt {
    char pad000[0x38];
    Sint32 f038;                                /* 0x038 */
    char pad03C[0x8];
    Sint32 f044;                                /* 0x044 */
    char pad048[0x10];
    Sint32 f058;                                /* 0x058 */
    char pad05C[0x10];
    Sint32 f06C;                                /* 0x06C */
    char pad070[0x3];
    Sint8 f073;                                 /* 0x073 */
    Sint32 f074;                                /* 0x074 */
} MwsfcrePlyExt;
#define MWSFCRE_PLYX(ply) ((MwsfcrePlyExt *)(ply))

static inline Sint32 mwsfcre_ChkCprm(MwsfdCrePrm *cprm) {
    Sint32 ret = 1;
    if (cprm->bufFmt != 0 && cprm->bufFmt != 3) {
        fn_804030F8("E3012102: Buffer format is invalid.");
        ret = 0;
    }
    if (cprm->nfrm > 14) {
        fn_804030F8("E4110901: Number of frame pool exceeds 14.");
        ret = 0;
    }
    return ret;
}

static inline Sint32 mwsfcre_ChkMallocFn(MwsfdCrePrm *cprm) {
    MwsfdWork *w = fn_80406EB0();
    Sint32 ret = 0;
    if (cprm->work == NULL) {
        if (w->malloc == NULL) {
            ret = -1;
        }
        if (w->free == NULL) {
            ret = -1;
        }
    }
    return ret;
}

static inline void mwsfcre_InitWork(MwPly *ply, MwsfdCrePrm *cprm) {
    Sint32 i;
    ply->wkBuf = cprm->work;
    ply->wkSize = cprm->wksize;
    ply->wkPtr = cprm->work;
    ply->wkUsed = 0;
    ply->nAlloc = 0;
    for (i = 0; i < 32; i++) {
        ply->alloc[i] = NULL;
    }
}

static inline void mwsfcre_AttachPicUsrBuf(MwPly *ply, Sint32 *pn) {
    char *buf;
    Sint32 size;
    MwsfcreUsrBuf *ub;
    ub = (MwsfcreUsrBuf *)ply->f178;
    if (ub == NULL) {
        fn_804030F8("E02120501: Internal Error: mwsfcre_AttachPicUsrBuf().");
    } else {
        *pn = ply->cprm.nfrm;
        size = ub->size;
        buf = ub->buf;
        if (ub->total < (*pn + 3) * size) {
            fn_804030F8("E02120502: mwsfcre_AttachPicUsrBuf(): usrdatbuf is short.");
        } else if (fn_80406B80() == 1) {
            fn_803F83FC(ply->sfd, buf, *pn + 3, size);
        }
    }
}

/* The SFD handle's parameters (see the header: as an inline its locals are numbered where retail
 * colours them). */
static inline void mwsfcre_SfdPara(MwPly *ply, MwsfdWork *w) {
    Sint32 t;
    Sint32 a;
    Sint32 b;
    void *sfd;
    Float32 f;
    sfd = ply->sfd;
    a = w->f00C;
    b = w->f008;
    fn_803FC224(sfd, 8, 0);
    fn_803FC224(sfd, 1, 1);
    fn_803FC224(sfd, 0, 0);
    fn_803FC224(sfd, 0x17, 4);
    f = (Float32)(b * a * 1000) + 0.5f;
    t = (Sint32)f;
    if ((Float32)t > f) {
        t--;
    }
    fn_803FC224(sfd, 0x2D, t);
    fn_803FC224(sfd, 0x2C, t);
    fn_803FC224(sfd, 0x2A, t);
    fn_803FC224(sfd, 0xF, 2);
    fn_803FC224(sfd, 0x33, 0);
    fn_803FC224(sfd, 0xE, 0);
    fn_803FC224(sfd, 0x1C, 0);
    fn_803F86B8(sfd, 5, 0);
}

static inline Sint32 mwsfcre_VideoWork(MwsfdCrePrm *cprm) {
    Sint32 n = cprm->f14;
    Sint32 ftype = cprm->ftype;
    Sint32 rate = cprm->f04;
    Sint32 size;
    if (n <= 0) {
        n = 1;
    }
    if (ftype == 2) {
        size = n * (rate / 8 / 2048 * 2048);
    } else if (ftype == 3) {
        size = n * (rate / 8 / 2048 * 2048);
    } else {
        size = n * (rate / 8 / 2048 * 2048);
    }
    return size;
}

#pragma opt_lifetimes off
MwPly *mwPlyCreateSofdec(MwsfdCrePrm *cprm) {
    MwsfdWork *w;
    MwPly *ply;
    void *hn;
    Sint32 vwk;
    Sint32 i;
    void *sfx;
    Sint32 n;
    Sint32 rate;
    Sint32 ftype;
    if (cprm == NULL) {
        fn_804030F8("E1122612 mwPlyCreateSofdec : cprm is NULL.");
        return NULL;
    }
    if (mwsfcre_ChkCprm(cprm) != 1) {
        return NULL;
    }
    w = fn_80406EB0();
    for (i = 0; i < 8; i++) {
        ply = &w->ply[i];
        if (ply->used != 1) {
            break;
        }
    }
    if (i == 8) {
        fn_80406A78(-0xB);
        fn_804030F8("E4061801 mwPlyCreateSofdec: Number of MWPLY handles exceeds its maximum number.");
        return NULL;
    }
    if (mwsfcre_ChkMallocFn(cprm) == -1) {
        fn_804030F8("E2053006 mwPlyCreateSofdec: Didn't set malloc/free func.");
        return NULL;
    }
    if (ply != NULL) {
        memset(ply, 0, sizeof(MwPly));
    }
    mwsfcre_InitWork(ply, cprm);
    ply->cprm = *cprm;
    hn = fn_8040543C(ply, cprm);
    ply->sfd = hn;
    if (ply->sfd == NULL) {
        fn_804030F8("E2012 mwPlyCreate:can't create SFD");
        mwsfcre_DestroySfd(ply);
        return NULL;
    }
    mwsfcre_AttachPicUsrBuf(ply, &vwk);
    n = cprm->f14;
    ftype = cprm->ftype;
    rate = cprm->f04;
    if (n <= 0) {
        n = 1;
    }
    if (ftype == 2) {
        vwk = n * (rate / 8 / 2048 * 2048);
    } else if (ftype == 3) {
        vwk = n * (rate / 8 / 2048 * 2048);
    } else {
        vwk = n * (rate / 8 / 2048 * 2048);
    }
    mwsfcre_SfdPara(ply, w);
    ply->sj1C0 = fn_803CA96C((void *)ply->f1C4, ply->f1C8, ply->f1CC);
    if (ply->sj1C0 == NULL) {
        fn_804030F8("E2013 mwPlyCreate:can't create SJ");
        mwsfcre_DestroySfd(ply);
        return NULL;
    }
    ply->sj1E0 = fn_803C97D4(NULL, 0);
    if (ply->sj1E0 == NULL) {
        fn_804030F8("E2020 mwPlyCreate:can't create SJ");
        mwsfcre_DestroySfd(ply);
        return NULL;
    }
    MWSFCRE_PLYX(ply)->f058 = vwk;
    MWSFCRE_PLYX(ply)->f038 = 1;
    ply->playing = 0;
    ply->stat = 0;
    ply->f04C = cprm->compo;
    ply->f050 = cprm->compo;
    if (fn_803FC04C(hn, 3, (Sint32 *)((char *)ply + 0x44)) != 0) {
        MWSFCRE_PLYX(ply)->f044 = 0;
    }
    MWSFCRE_PLYX(ply)->f06C = 1;
    ply->f070 = 0;
    ply->f071 = 0;
    ply->f072 = 0;
    MWSFCRE_PLYX(ply)->f073 = 0;
    ply->busy = 0;
    fn_80407928(ply, 0);
    fn_80407920(ply, 0);
    ply->f054 = 1;
    ply->nSkipFrm = 0;
    ply->adxt = fn_8040348C(ply->sj1C0);
    if (ply->adxt == NULL) {
        mwsfcre_DestroySfd(ply);
        return NULL;
    }
    fn_80406F08(ply);
    ply->sj = LSC_Create(ply->sj1C0);
    MWSFCRE_PLYX(ply)->f074 = 0;
    fn_803C86EC(ply->sj, ply->adxt);
    if (fn_80404038(ply) == -1) {
        mwsfcre_DestroySfd(ply);
        return NULL;
    }
    sfx = fn_80403E24(ply->sfxWk, ply->sfxWkSize, cprm->f08, cprm->f0C);
    if (sfx == NULL) {
        fn_804030F8("E201185: can't create SfxHn");
        mwsfcre_DestroySfd(ply);
        return NULL;
    }
    ply->sfx = sfx;
    fn_80403A44(ply, ply->cprm.compo);
    ply->addInfSj = fn_80403914(ply);
    if (fn_80403870(ply) != 0) {
        fn_804030F8("E201212 mwPlyCreate: can't set AddInfSJ");
        mwsfcre_DestroySfd(ply);
        return NULL;
    }
    fn_80403854(ply);
    fn_80402918(ply);
    fn_804028C0(ply);
    ply->used = 1;
    return ply;
}
#pragma opt_lifetimes reset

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

/* Builds the SFD handle of a player: works out the work sizes, takes the buffers from the
 * creation work and fills in the creation parameters of SFD, its video and audio modules. */
/* The picture buffers of the frame pool: the user's, or allocated. */
static inline Sint32 mwsfcre_SetFrmBufs(MwPly *ply, MwsfdCrePrm *cprm, void **bufs) {
    void **p;
    Sint32 ret = 0;
    Sint32 fmt = cprm->bufFmt;
    Sint32 nfrm = cprm->nfrm;
    Sint32 w = cprm->f08;
    Sint32 h = cprm->f0C;
    Sint32 i;
    if (fmt >= 4 || fmt < 0) {
        fn_804030F8("E206011: MwsfdCrePrm: illigal buffmt.");
    }
    {
        /* const: the size is the inline's own result (a plain local is a copy that the allocator
         * deletes, and the block is then scheduled again, with the second addi a slot late). */
        const Sint32 size = mwsfcre_FrmSize(w, h);
        if (mwsfcre_nUsrBuf != 0) {
            if (mwsfcre_nUsrBuf < nfrm + 2 || mwsfcre_usrBufSize < size) {
                ret = -1;
            } else {
                for (i = 0; i < nfrm; i++) {
                    bufs[i] = mwsfcre_usrBuf[i + 2];
                    if (bufs[i] == NULL) {
                        ret = -1;
                    }
                }
            }
        } else {
            p = bufs;
            for (i = 0; i < nfrm; i++) {
                *p = mwsfcre_Malloc(ply, size);
                if (*p == NULL) {
                    ret = -1;
                }
                p++;
            }
        }
    }
    return ret;
}

/* Whether the file type carries audio. default leaves ret unset, as retail's code reads: the
 * switch's join holds the 1 of case 4 (see the file comment). */
static inline Sint32 mwsfcre_HasAudio(Sint32 ftype) {
    Sint32 ret;
    switch (ftype) {
    case 4:
        ret = 1;
        break;
    case 2:
    case 3:
        ret = 0;
        return ret;
    default:
        break;
    }
    return ret;
}

static inline Sint32 mwsfcre_BufFmt(Sint32 fmt) {
    Sint32 ret;
    switch (fmt) {
    case 0:
        ret = 3;
        break;
    case 1:
        ret = 1;
        break;
    case 2:
        ret = 2;
        break;
    case 3:
        ret = 3;
        break;
    default:
        fn_804030F8("E206011: MwsfdCrePrm: illigal buffmt.");
        ret = 3;
        break;
    }
    return ret;
}

static inline void mwsfcre_SetMpvPrm(MwsfcreMpvPrm *mp, MwsfdCrePrm *cprm, Sint32 nfrm) {
    Sint32 w = cprm->f08;
    Sint32 h = cprm->f0C;
    mp->pitch = (w / 2 + 31) / 32 * 32;
    mp->h2 = h / 2;
    mp->w = w;
    mp->h = h;
    mp->f10 = 0;
    mp->w2 = w;
    mp->h3 = h;
    mp->nfrm = nfrm;
    mp->f20 = 0;
}

static inline void mwsfcre_SetAdxPrm(MwsfcreAdxPrm *ap, void *wk0, void *wk1) {
    ap->wk0 = wk0;
    ap->wk1 = wk1;
}

void *fn_8040543C(MwPly *ply, MwsfdCrePrm *cprm) {
    MwsfcrePics pics;
    void *bufs[16];
    MwsfcreSfdPrm prm;
    Sint32 ftype;
    void *adxWk0;
    void *adxWk1;
    Sint32 nfrm;
    Sint32 w;
    Sint32 h;
    Sint32 n;
    Sint32 rate;
    void *sfdWk;
    void *mpvWk;
    Sint32 picRet;
    Sint32 bufRet;
    void *usrBuf;
    void *wk4000;
    void *wk700;
    void *wk100;
    void *sfd;
    Sint32 div;
    Sint32 fmt;
    Sint32 sizes[3];
    ftype = cprm->ftype;
    nfrm = cprm->nfrm;
    w = cprm->f08;
    h = cprm->f0C;
    n = cprm->f14;
    rate = cprm->f04;
    if (n <= 0) {
        n = 1;
    }
    if (ftype == 2) {
        lbl_805DD86C = n * (rate / 8 / 2048 * 2048);
        lbl_805DD868 = 0;
        lbl_805DD864 = 0;
        lbl_805DD860 = 0;
        lbl_805DD850 = 0;
        lbl_805DD854 = 0;
    } else if (ftype == 3) {
        lbl_805DD86C = n * (rate / 8 / 2048 * 2048);
        lbl_805DD864 = rate / 8 / 2048 * 2048 / 2 + 0x800;
        lbl_805DD868 = 0;
        lbl_805DD860 = 0;
        lbl_805DD850 = 0;
        lbl_805DD854 = 0;
    } else {
        lbl_805DD86C = n * (rate / 8 / 2048 * 2048);
        lbl_805DD864 = rate / 8 / 2048 * 2048 / 2 + 0x800;
        lbl_805DD868 = 0;
        lbl_805DD860 = 0x5DCC;
        lbl_805DD850 = 0x5F0C;
        lbl_805DD854 = 0xC1C0;
    }
    if (mwsfcre_nUsrBuf != 0) {
        lbl_805DD85C = 0;
        lbl_805DD858 = 0;
    } else {
        Sint32 fmt;
        Sint32 pn;
        Sint32 ph;
        Sint32 pw;
        Sint32 size;
        fmt = cprm->bufFmt;
        pn = cprm->nfrm;
        pw = cprm->f08;
        ph = cprm->f0C;
        if (fmt >= 4 || fmt < 0) {
            fn_804030F8("E206011: MwsfdCrePrm: illigal buffmt.");
        }
        size = mwsfcre_FrmSize(pw, ph);
        lbl_805DD85C = size * 2;
        lbl_805DD858 = pn * size;
    }
    sfdWk = mwsfcre_Malloc(ply, lbl_805DD868 + lbl_805DD864 + lbl_805DD860 + 0x20);
    mpvWk = mwsfcre_Malloc(ply, lbl_805DD86C + 0x40);
    picRet = fn_8040629C(ply, cprm, &pics);
    bufRet = mwsfcre_SetFrmBufs(ply, cprm, bufs);
    if (mwsfcre_HasAudio(ftype) == 1) {
        adxWk0 = mwsfcre_Malloc(ply, lbl_805DD850);
        adxWk1 = mwsfcre_Malloc(ply, lbl_805DD854);
    } else {
        adxWk0 = NULL;
        adxWk1 = NULL;
    }
    sizes[0] = 0x800;
    sizes[1] = 0x4000;
    sizes[2] = 0x700;
    usrBuf = mwsfcre_Malloc(ply, sizes[0]);
    wk4000 = mwsfcre_Malloc(ply, sizes[1]);
    wk700 = mwsfcre_Malloc(ply, sizes[2]);
    wk100 = mwsfcre_Malloc(ply, 0x100);
    if (sfdWk == NULL || mpvWk == NULL || picRet != 0 || bufRet != 0 || usrBuf == NULL ||
        wk4000 == NULL || wk100 == NULL || wk700 == NULL) {
        fn_804030F8("E2053002: not enough work");
        mwsfcre_FreeAll(ply);
        return NULL;
    }
    if (mwsfcre_HasAudio(ftype) == 1 && (adxWk0 == NULL || adxWk1 == NULL)) {
        fn_804030F8("E4041301: not enough work");
        mwsfcre_FreeAll(ply);
        return NULL;
    }
    mwsfcre_mpvWk = ((Sint32)mpvWk + 0x3F) & ~0x3F;
    mwsfcre_SetMpvPrm(&lbl_80569DEC, cprm, nfrm);
    mwsfcre_SetAdxPrm(&lbl_80569E10, adxWk0, adxWk1);
    switch (ftype) {
    case 1:
        prm = lbl_80569D20;
        ply->f1C4 = mwsfcre_mpvWk;
        ply->f1C8 = lbl_805DD86C - lbl_80569E2C;
        ply->f1CC = lbl_80569E2C;
        break;
    case 2:
        prm = lbl_80569D64;
        ply->f1C4 = mwsfcre_mpvWk;
        ply->f1C8 = lbl_805DD86C - 0x800;
        ply->f1CC = 0x800;
        break;
    case 3:
        prm = lbl_80569DA8;
        ply->f1C4 = mwsfcre_mpvWk;
        ply->f1C8 = lbl_805DD86C - lbl_80569E2C;
        ply->f1CC = lbl_80569E2C;
        break;
    }
    div = lbl_80569E2C;
    prm.f28 = div;
    if (lbl_805DD868 != 0) {
        lbl_805DD868 = lbl_805DD868 - lbl_805DD868 % div;
    }
    fmt = mwsfcre_BufFmt(cprm->bufFmt);
    prm.buf = sfdWk;
    prm.f08 = lbl_805DD868;
    prm.f0C = lbl_805DD864;
    prm.f10 = lbl_805DD860;
    prm.nfrm = nfrm;
    prm.w = w;
    prm.h = h;
    prm.fmt = fmt;
    prm.wk = wk4000;
    prm.wkSize = 0x4000;
    fn_803F87EC(&lbl_80569DEC, &pics, bufs);
    switch (ftype) {
    case 1:
        fn_803EE9B0(&lbl_80569E10);
        break;
    case 2:
    case 3:
        break;
    }
    sfd = fn_803FA2C4(&prm, NULL);
    if (sfd == NULL) {
        fn_80406A78(-0x131);
        fn_804030F8("E20010703C mwPlyCreateSofdec: create error");
        return NULL;
    }
    if (fn_803F13AC(sfd, fn_80406894, ply) != 0) {
        fn_80406A78(-0x12F);
        fn_804030F8("E20010703D mwPlyCreateSofdec: set errcb");
        return NULL;
    }
    ply->fname = wk100;
    ply->fnameLen = 0x100;
    {
        MwsfcreUsrBuf *ub = (MwsfcreUsrBuf *)ply->f160;
        ub->buf = usrBuf;
        ub->total = 0x800;
        ub->size = 0x40;
        ply->f178 = ub;
    }
    ply->frmApi = 0;
    return sfd;
}

/* Allocates the two picture buffers, or takes them from the ones the user set. */
Sint32 fn_8040629C(MwPly *ply, MwsfdCrePrm *cprm, MwsfcrePics *out) {
    Sint32 ret = 0;
    Sint32 size = mwsfcre_FrmSize(cprm->f08, cprm->f0C);
    if (mwsfcre_nUsrBuf != 0) {
        if (mwsfcre_nUsrBuf < 2) {
            goto fail;
        }
        if (mwsfcre_usrBufSize < size) {
            goto fail;
        }
        /* tested again: retail keeps this as 'bge ok' behind the 'blt fail' */
        if (mwsfcre_usrBufSize >= size) {
            goto ok;
        }
    fail:
        ret = -1;
        out->a = NULL;
        out->b = NULL;
        goto done;
    ok:
        out->a = mwsfcre_usrBuf[0];
        out->b = mwsfcre_usrBuf[1];
    done:;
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

/* The work size of a player without the SFX work. The loads are written in retail's order
 * (n, type, rate), the declarations in its colouring order. */
Sint32 fn_804066B8(MwsfdCrePrm *cprm) {
    Sint32 n;
    Sint32 rate;
    Sint32 ftype;
    Sint32 nfrm;
    Sint32 w64;
    Sint32 w60;
    Sint32 w5C;
    Sint32 w58;
    Sint32 w48;
    Sint32 w4C;
    Sint32 h;
    Sint32 w;
    Sint32 w54;
    Sint32 w50;
    Sint32 size;
    /* Fixed pieces kept in locals: as literals GC/2.7 folds them into one constant. */
    Sint32 c20 = 0x20, c840 = 0x840, c4800 = 0x4800;
    n = cprm->f14;
    ftype = cprm->ftype;
    rate = cprm->f04;
    if (n <= 0) {
        n = 1;
    }
    if (ftype == 2) {
        w60 = 0;
        w5C = 0;
        w58 = 0;
        w48 = 0;
        w4C = 0;
        w64 = n * (rate / 8 / 2048 * 2048);
    } else if (ftype == 3) {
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
    if (mwsfcre_nUsrBuf != 0) {
        w54 = 0;
        w50 = 0;
    } else {
        Sint32 fmt = cprm->bufFmt;
        nfrm = cprm->nfrm;
        w = cprm->f08;
        h = cprm->f0C;
        if (fmt >= 4 || fmt < 0) {
            fn_804030F8("E206011: MwsfdCrePrm: illigal buffmt.");
        }
        size = mwsfcre_FrmSize(w, h);
        w50 = nfrm * size;
        w54 = size * 2;
    }
    return w60 + w5C + w58 + c20 + w64 + c840 + w54 + w50 + w48 + w4C + c4800;
}
