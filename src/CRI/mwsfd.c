/* CRI MWSFD, 0x80406894..0x80406EBC: the library's main file ("MWSFD/GC Ver.3.50 Build:Feb 28 2005
 * 19:36:03", "Append: MW2407 GC20Apr2004Patch2"): the SFD error callback (fn_80406894), the
 * library's initialisation and finish (mwPlyInitSfdFx, which registers the three server threads
 * with SVM by name, and fn_80406A98), the last-error record and the work-area accessors.
 *
 * File boundaries: the banner opens the string pool on an 8-byte boundary (0x80519950, after the
 * creation file's pool), followed by the SFD stream-module table and the SFD creation defaults; the
 * pool ends with mwPlyInitSfdFx's last message at 0x80519D00, where the player file mwsfply.c
 * (split off in wave 46: its functions address their messages from 0x80519D00) begins. The pool
 * keeps the messages of mwPlySfdInit, which retail does not link (an uncalled stand-in here).
 * .bss: the library state from 0x805DD878 to 0x805DEF88 (the initialisation count, the
 * initialised flag 0x805DD87C, the error record 0x805DD880, the 0x15B4-byte work area 0x805DD9CC
 * with the eight player handles, the vsync counters 0x805DEF80/0x805DEF84).
 *
 * Status: Matching (wave 46). The error record is five statics (retail reaches them from the pooled
 * .bss base, which GC/2.7 only forms for three or more objects); a stand-in reader of the record
 * puts them in retail's order. The vsync counters live in mwsfply.c (retail addresses 0x805DEF84
 * from here with its own lis/addi).
 *
 * C, built with cflags_cri_sf. */
#include "CRI/c8.h"

void fn_804030F8(const char *format, ...);
Sint32 fn_8040300C(MwPly *ply);
void fn_80403030(MwPly *ply, Sint32 vol);
void fn_8040307C(MwPly *ply, Sint32 arg);
void fn_804034B0(void *adxt);
Sint32 fn_8040830C(MwStm *stm);
void fn_804083AC(MwStm *stm, Sint32 vol);
void mwPlyStartFname(MwPly *ply, const char *fname);
Sint32 fn_803F94D8(void *sfd);
Sint32 fn_803F9CE0(void *sfd);
Sint32 fn_803F977C(void *sfd);
Sint32 fn_803FC410(void *sfd);
void fn_803FC224(void *sfd, Sint32 id, Sint32 value);
Sint32 fn_80403398(void *adxt);


void *mwPlyGetSfdHn(MwPly *ply);
void MWSFCRE_DestroySfd(MwPly *ply);
Sint32 MWSFCRE_ResetSfdHn(MwPly *ply);
void fn_804078D8(Sint32 a, Sint32 b);
void fn_804030D4(void);
void fn_804032B4(void);
void fn_804031D4(void);
void fn_80403244(void);
void fn_80403E4C(void);
void fn_803C8958(void);
void fn_803F1570(void);
void fn_803B61F0(void);
void fn_80403504(void);
void fn_803CAC1C(void);
void fn_803C99A0(void);
void fn_803CAB40(void);
void fn_80403334(void);
void fn_80403354(void);
void fn_803B6288(void);
void fn_803CAB94(void);
void fn_803C99F4(void);
void fn_803CAC70(void);
Sint32 fn_8040350C(void);
void fn_80407930(Sint32 a);
Sint32 fn_803F1758(const char *ver, Sint32 no);
Sint32 fn_803F1638(void *cprm);
Sint32 fn_803F13AC(void *sfd, void (*func)(MwPly *ply, Sint32 err), void *obj);
void fn_803C89FC(void);
void fn_803C8050(void (*func)(void *obj, const char *msg), void *obj);
void fn_80403E94(void);
void fn_804032E4(Sint32 id, void (*func)(void), void *obj, const char *name);
void fn_80403204(void (*func)(void), void *obj, const char *name);
void fn_80403274(void (*func)(void), void *obj, const char *name);
void MWSFSVR_VsyncThrdProc(void);
void MWSFSVR_MainThrdProc(void);
void MWSFSVR_IdleThrdProc(void);
void fn_8040780C(MwPly *ply);
Sint32 fn_803FC0E8(void *sfd, Sint32 id, Sint32 *value);
Sint32 fn_803F92FC(void *sfd, Sint32 sw);
void fn_80408438(MwStm *stm, Sint32 sw);
Sint32 fn_803F9BF0(void *sfd);
void fn_80408564(MwStm *stm);
void fn_804033B8(void *adxt);
void fn_803C8294(void *sj);
void fn_804081E4(MwPly *ply);
void fn_8040381C(MwPly *ply);
Sint32 fn_80403870(MwPly *ply);
void fn_80403854(MwPly *ply);
void fn_80402918(MwPly *ply);
Sint32 fn_803F9128(void *sfd);
void fn_804085F0(MwStm *stm);
void fn_803ACABC(char *dst, const char *src, Sint32 n);
void fn_8040351C(MwPly *ply, Sint32 a, Sint32 b);
void fn_80403518(MwPly *ply, Sint32 a, Sint32 b);
void fn_80406894(MwPly *ply, Sint32 err);
void fn_80406E88(void *obj, const char *msg);
void fn_80407124(MwPly *ply, const char *fname, Sint32 a, Sint32 b);

struct SfdTrnIf;
extern const struct SfdTrnIf lbl_80518560;
extern const struct SfdTrnIf lbl_805185C0;
extern const struct SfdTrnIf lbl_80518650;
extern const struct SfdTrnIf lbl_80518688;
extern const struct SfdTrnIf lbl_805186D0;
extern const struct SfdTrnIf lbl_80518988;
extern const struct SfdTrnIf lbl_805189C0;

/* The initialisation parameters of mwPlyInitSfdFx (0x20 bytes). */
typedef struct MwsfdInitPrm {
    Float32 rate;
    Sint32 f04;
    Sint32 f08;
    Sint32 f0C;
    Sint32 f10;
    Sint32 f14;
    Sint32 f18;
    Sint32 f1C;
} MwsfdInitPrm;

/* The SFD library's creation parameters. */
typedef struct MwsfdSfdPrm {
    const struct SfdTrnIf *const *trn;
    Sint32 f04;
} MwsfdSfdPrm;

typedef struct MwsfdSfdCfg {
    MwsfdSfdPrm prm;
    Sint32 plySize;
} MwsfdSfdCfg;

// lbl_80519950: mwsfd build
static const char lbl_80519950[] =
    "\nMWSFD/GC Ver.3.50 Build:Feb 28 2005 19:36:03\n\0Append: MW2407 GC20Apr2004Patch2\n";

// lbl_805199A4: mwsfd trn
static const struct SfdTrnIf *const lbl_805199A4[15] = {
    &lbl_80518650, &lbl_80518688, &lbl_805186D0, &lbl_805189C0,
    &lbl_80518560, &lbl_805185C0, &lbl_80518988,
};

// lbl_805199E0: mwsfd sfdcfg
static const MwsfdSfdCfg lbl_805199E0 = {{lbl_805199A4, 0xEA24}, sizeof(MwPly)};

// lbl_805DD878: mwsfd init cnt
static Sint32 lbl_805DD878 = 0;
Sint32 lbl_805DD87C = 0;
/* The last SFD error: the handles, the message and the codes. */
// lbl_805DD880: mwsfd err sfd
static void *lbl_805DD880;
// lbl_805DD884: mwsfd err ply
static MwPly *lbl_805DD884;
// lbl_805DD888: mwsfd err msg
static char lbl_805DD888[0x100];
// lbl_805DD988: mwsfd err n
static Sint32 lbl_805DD988;
// lbl_805DD98C: mwsfd err code
static Sint32 lbl_805DD98C[16];
// lbl_805DD9CC: mwsfd work
static MwsfdWork lbl_805DD9CC;
// lbl_805DEF78: mwsfd version
static const char *lbl_805DEF78;
extern Sint32 lbl_805DEF84; /* the vsync counter (mwsfply.c) */

Sint32 fn_80406B70(void);
Sint32 fn_80406B80(void);
void fn_8040773C(MwPly *ply, Sint32 arg);
void fn_80407784(MwPly *ply, Sint32 id, Sint32 value);
Sint32 fn_80407724(MwPly *ply);
MwsfdWork *fn_80406EB0(void);

#define mwsfd_IsHn(ply) ((((ply) == NULL) ? 0 : (ply)->used) == 1)

/* Uncalled stand-in: retail lays the error record out as handles, message, count, codes, which
 * is the order a reader of the record (not linked by the game) first uses them in. */
static void mwsfd_GetErrRec(void **sfd, MwPly **ply, char **msg, Sint32 *n, Sint32 **code) {
    *sfd = lbl_805DD880;
    *ply = lbl_805DD884;
    *msg = lbl_805DD888;
    *n = lbl_805DD988;
    *code = lbl_805DD98C;
}

/* The SFD error callback: records the error and prints its message. */
void fn_80406894(MwPly *ply, Sint32 err) {
    if (ply != NULL) {
        void *sfd = mwPlyGetSfdHn(ply);
        lbl_805DD884 = ply;
        lbl_805DD880 = sfd;
    } else {
        lbl_805DD884 = NULL;
        lbl_805DD880 = NULL;
    }
    if (err != 0) {
        lbl_805DD98C[lbl_805DD988] = err;
        if (lbl_805DD988 < 15) {
            lbl_805DD988++;
        }
    }
    switch (err) {
    case -3:
    case -2:
        sprintf(lbl_805DD888, "DATA ERROR(%08X)", err);
        break;
    case (Sint32)0xFF000F17:
    case (Sint32)0xFF000F18:
        sprintf(lbl_805DD888,
                "SFD ERROR(%08X): 'max_width, max_height' of creation parameter is small. Increase this value.",
                err);
        break;
    case (Sint32)0xFF000408:
    case (Sint32)0xFF00040C:
    case (Sint32)0xFF000F1C:
        sprintf(lbl_805DD888,
                "SFD ERROR(%08X): Read buffer is small. Increase 'max_bps' of creation parameter.", err);
        break;
    case (Sint32)0xFF000F15:
        sprintf(lbl_805DD888,
                "SFD ERROR(%08X): Frame pool size is incorrect. Set positive integer to 'nfrm_pool_wk' of creation parameter.",
                err);
        break;
    case (Sint32)0xFF000C04:
        sprintf(lbl_805DD888,
                "SFD ERROR(%08X): Number of ADXT handles exceeds its maximum number. MWPLY handle uses one ADXT handle(stereo) for MWSFD_FTYPE_SFD.",
                err);
        break;
    case (Sint32)0xFF000F1F:
        sprintf(lbl_805DD888, "SFD ERROR(%08X): mwPlyRelFrm() was called twice to the same frame ID.", err);
        break;
    case (Sint32)0xFF000F16:
    default:
        sprintf(lbl_805DD888, "SFD ERROR(%08X)", err);
        break;
    }
    fn_804030F8(lbl_805DD888);
}

/* Records the last error code; returns it, or 0 when it is 0. */
Sint32 fn_80406A78(Sint32 err) {
    lbl_805DD9CC.err = err;
    return (err == 0) ? 0 : err;
}

/* Finish: destroys the handles still open and finishes the libraries under MWSFD. */
void fn_80406A98(void) {
    MwsfdWork *work = &lbl_805DD9CC;
    MwPly *ply;
    Sint32 i;
    Sint32 n;
    if (--lbl_805DD878 != 0) {
        return;
    }
    n = 0;
    for (i = 0; i < 8; i++) {
        ply = &work->ply[i];
        if (ply->used == 1) {
            MWSFCRE_DestroySfd(ply);
            n++;
        }
    }
    if (n == 0) {
        fn_804078D8(0, 1);
        fn_804030D4();
        fn_804078D8(0, 0);
    }
    fn_804032B4();
    fn_804031D4();
    fn_80403244();
    fn_80403E4C();
    fn_803C8958();
    fn_803F1570();
    fn_803B61F0();
    fn_80403504();
    fn_803CAC1C();
    fn_803C99A0();
    fn_803CAB40();
    fn_80403334();
}

Sint32 fn_80406B70(void) {
    return lbl_805DD9CC.f03C;
}

Sint32 fn_80406B80(void) {
    return lbl_805DD9CC.f038;
}

/* Uncalled stand-in (retail does not link mwPlySfdInit); it keeps its messages in the pool. */
static Float32 mwPlySfdInit(void) {
    if (fn_803F1758("1.958", 0x3640) != 1) {
        fn_804030F8("E011081 mwPlySfdInit: Not compatible SFD Version.");
    }
    return 59.94f;
}

static void mwsfd_SetVsyncName(void) {
    fn_804032E4(2, MWSFSVR_VsyncThrdProc, NULL, "MWSFSVR_VsyncThrdProc");
}

static void mwsfd_SetNames(void) {
    fn_80403204(MWSFSVR_MainThrdProc, NULL, "MWSFSVR_MainThrdProc");
    fn_80403274(MWSFSVR_IdleThrdProc, NULL, "MWSFSVR_IdleThrdProc");
}

static inline MwsfdWork *mwsfd_Work(void) {
    return &lbl_805DD9CC;
}

static inline void mwsfd_SetPrm(MwsfdWork *work, MwsfdInitPrm *ip) {
    if (ip != NULL) {
        work->rate = ip->rate;
        work->f008 = ip->f04;
        work->f00C = ip->f08;
        work->f010 = ip->f0C;
    } else {
        work->rate = 59.94f;
        work->f008 = 1;
        work->f00C = 1;
        work->f010 = 0;
    }
}

static inline Sint32 mwsfd_InitSfd(MwsfdInitPrm *ip) {
    MwsfdSfdPrm prm;
    prm = lbl_805199E0.prm;
    prm.f04 = (Sint32)(1000.0f * ip->rate + 0.5f);
    if (fn_803F1758("1.958", 0x3640) != 1) {
        fn_804030F8("E011081 mwPlySfdInit: Not compatible SFD Version.");
        return -1;
    }
    if (fn_803F1638(&prm) != 0) {
        mwsfd_Work()->err = -0x12D;
        return -0x12D;
    }
    if (fn_803F13AC(NULL, fn_80406894, NULL) != 0) {
        mwsfd_Work()->err = -0x12F;
        return -0x12F;
    }
    return 0;
}

void mwPlyInitSfdFx(MwsfdInitPrm *iprm) {
    MwsfdInitPrm ip;
    MwsfdInitPrm *p;
    MwsfdWork *work;
    if (iprm == NULL) {
        fn_804030F8("E1122611 mwPlyInitSfdFx: iprm is NULL.");
        return;
    }
    memset(&ip, 0, sizeof(ip));
    p = &ip;
    ip.rate = iprm->rate;
    ip.f04 = iprm->f04;
    ip.f08 = iprm->f08;
    ip.f0C = iprm->f0C;
    ip.f10 = iprm->f10;
    ip.f14 = iprm->f14;
    ip.f18 = iprm->f18;
    ip.f1C = iprm->f1C;
    lbl_805DEF78 = lbl_80519950;
    fn_80403354();
    if ((ip.f08 -= 2) < 0) {
        ip.f08 = 0;
    }
    if (lbl_805DD878 == 0) {
        fn_803B6288();
        fn_803CAB94();
        fn_803C99F4();
        fn_803CAC70();
        if (fn_8040350C() != 0) {
            mwsfd_Work()->err = -0x65;
            fn_804030F8("E2005 mwPlyInitSfdFx: can't init GSC");
        }
        work = mwsfd_Work();
        memset(work, 0, sizeof(MwsfdWork));
        fn_80407930(0);
        work->lock5C = 0;
        mwsfd_SetPrm(mwsfd_Work(), p);
        work->f038 = 1;
        work->f03C = 0;
        lbl_805DEF84 = 0;
        if (mwsfd_InitSfd(p) != 0) {
            fn_804030F8("ERR20010421A : mwPlyInitSfdFx");
        }
        lbl_805DD87C = 1;
        fn_80407784(NULL, 0x1B, (Sint32)ip.rate);
        fn_80407784(NULL, 7, 1);
        fn_803C89FC();
        fn_803C8050(fn_80406E88, NULL);
        fn_80403E94();
        fn_804032E4(2, MWSFSVR_VsyncThrdProc, NULL, "MWSFSVR_VsyncThrdProc");
        fn_80403204(MWSFSVR_MainThrdProc, NULL, "MWSFSVR_MainThrdProc");
        fn_80403274(MWSFSVR_IdleThrdProc, NULL, "MWSFSVR_IdleThrdProc");
    }
    lbl_805DD878++;
}

void fn_80406E88(void *obj, const char *msg) {
    fn_804030F8(msg);
}

MwsfdWork *fn_80406EB0(void) {
    return &lbl_805DD9CC;
}

