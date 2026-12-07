/* CRI MWSFD, 0x80406EBC..0x8040780C: the player's start, stop and pause functions
 * (mwPlyStartFname, the internal start fn_80407124 with mw_sfd_start_ex and mwPlySfdStandby
 * expanded, mwPlyPause, the SFD stop fn_8040707C), the volume and status functions and the handle
 * helpers (mwPlyGetSfdHn).
 *
 * File boundaries: split from the library's main file (mwsfd.c) in wave 46. Its string pool starts
 * on the 8-byte boundary at 0x80519D00 after the main file's last message ("ERR20010421A :
 * mwPlyInitSfdFx"), and every function here addresses its messages from that base, not from the
 * main file's (0x80519950): retail compiled these functions as a translation unit of their own.
 * The pool keeps the messages of functions retail does not link (mwPlyStartFnameRange,
 * mwPlyStartAfs, mwSfdStop, mwPlyStartSj, mwPlyStartMem), as uncalled stand-ins the linker drops,
 * and the two double constants of fn_80406F08 (0x80519DB8, 0x80519DC0). Which of the string-free
 * functions 0x80406E88..0x80406F08 open the file the binary does not show; the cut is placed
 * before fn_80406EBC, the first one that works on a player. It ends with mwPlyGetSfdHn, the last
 * user of the pool, at 0x8040780C (the server file). Its .bss is the two vsync counters at
 * 0x805DEF80 (8-byte aligned after the main file's .bss), which mwsfsvr.c counts and the main file
 * resets: mwsfd.c reaches 0x805DEF84 with an address of its own, not from its pooled .bss base.
 *
 * Status (wave 49): Matching. The API functions take the handle untyped (void *) and cast it into
 * a local: that local is what retail colours ahead of the other parameters (mwPlyGetOutVol,
 * mwPlySetOutVol, mwPlyStartFname, mwPlyPause; in mwPlyGetOutVol and mwPlySetOutVol the handle test
 * reads the parameter itself, so it is made before the copy). mwPlyPause's body has the cast declared
 * after its locals, while mw_sfd_start_ex expands the pause on the typed player with the flag passed
 * straight in (`mwsfd_Pause(ply, ply->f072)`): the two inlines differ only in that. fn_80406F08 was
 * the last: retail leaves the unscaled volume in r5 at the call, so fn_8040773C takes it as a third
 * argument it does not read (no single-argument shape gives r5/r6/r7).
 * C, built with cflags_cri_sf. */
#include "CRI/c8.h"

void fn_804030F8(const char *format, ...);
Sint32 fn_8040300C(MwPly *ply);
void fn_80403030(MwPly *ply, Sint32 vol);
void fn_8040307C(MwPly *ply, Sint32 arg);
void fn_804034B0(void *adxt);
Sint32 fn_8040830C(MwStm *stm);
void fn_804083AC(MwStm *stm, Sint32 vol);
void mwPlyStartFname(void *hn, const char *fname);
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

Sint32 fn_80406A78(Sint32 err);
Sint32 fn_80406B70(void);
Sint32 fn_80406B80(void);
void fn_8040773C(MwPly *ply, Sint32 arg, Sint32 base);
void fn_80407784(MwPly *ply, Sint32 id, Sint32 value);
Sint32 fn_80407724(MwPly *ply);
MwsfdWork *fn_80406EB0(void);

/* The vsync counters (counted by the server file, mwsfsvr.c). */
/* (declared the other way round: GC/2.7 writes unreferenced globals in reverse order) */
Sint32 lbl_805DEF84;
Sint32 lbl_805DEF80;

#define mwsfd_IsHn(ply) ((((ply) == NULL) ? 0 : (ply)->used) == 1)

void fn_80406EBC(MwPly *ply) {
    void *adxt = ply->adxt;
    void *sfd = ply->sfd;
    if (adxt != NULL && fn_80403398(adxt) == 3) {
        fn_803F977C(sfd);
    }
}

/* Uncalled stand-in (retail does not link mwPlyStartFnameRange); it keeps its messages. */
static void mwPlyStartFnameRange(char *buf, Sint32 a, Sint32 b) {
    fn_804030F8("E407021: mwPlyStartFnameRange: handle is invalid.");
    fn_804030F8("E407022: mwPlyStartFnameRange: fname is NULL.");
    fn_804030F8("E211121: filename is longer.");
    sprintf(buf, "%08x.%08x", a, b);
    fn_804030F8("E211151: ADXF_GetFnameRangeEx() faild.");
}

/* The volume setter takes the unscaled volume as a third argument, which it does not read: retail
 * hands the field over in r5 (the load goes straight into it, so the constants' addresses take r6
 * and r7 and the flipped value r4). */
void fn_80406F08(MwPly *ply) {
    Sint32 vol = ply->f1C8;
    fn_8040773C(ply, (Sint32)(0.8 * vol), vol);
}

static void mwPlyStartAfs(void) {
    fn_804030F8("E1122638: mwPlyStartAfs: handle is invalid.");
}

/* mwPlyPause's body: the handle comes in untyped and is cast after the locals (retail colours it
 * after them); mw_sfd_start_ex expands the same pause on the player itself (mwsfd_Pause). */
static inline void mwsfd_PauseHn(void *hn, Sint32 sw) {
    void *sfd;
    Sint32 v;
    MwPly *ply = (MwPly *)hn;
    if (fn_80407724(ply) != 1) {
        fn_804030F8("E1122604 mwPlyPause; handle is invalid.");
        return;
    }
    sfd = ply->sfd;
    if (ply->f072 == 0 && sw == 0) {
        return;
    }
    if (fn_80406B70() == 1 && ply->cprm.ftype == 1) {
        if (fn_803FC0E8(sfd, 6, &v) == 0) {
            if (v == 1) {
                fn_8040780C(ply);
            }
        } else {
            fn_8040780C(ply);
        }
    }
    if (fn_803F92FC(sfd, sw) != 0) {
        fn_80406A78(-0x136);
        fn_804030F8("E2007 mwPlyPause; can't pause (%s)", (sw == 1) ? "ON" : "OFF");
    }
    fn_80408438(&ply->stm, sw);
    ply->f072 = sw;
}

static inline void mwsfd_Pause(MwPly *ply, Sint32 sw) {
    void *sfd;
    Sint32 v;
    if (fn_80407724(ply) != 1) {
        fn_804030F8("E1122604 mwPlyPause; handle is invalid.");
        return;
    }
    sfd = ply->sfd;
    if (ply->f072 == 0 && sw == 0) {
        return;
    }
    if (fn_80406B70() == 1 && ply->cprm.ftype == 1) {
        if (fn_803FC0E8(sfd, 6, &v) == 0) {
            if (v == 1) {
                fn_8040780C(ply);
            }
        } else {
            fn_8040780C(ply);
        }
    }
    if (fn_803F92FC(sfd, sw) != 0) {
        fn_80406A78(-0x136);
        fn_804030F8("E2007 mwPlyPause; can't pause (%s)", (sw == 1) ? "ON" : "OFF");
    }
    fn_80408438(&ply->stm, sw);
    ply->f072 = sw;
}

// fn_80406F64: mw ply pause
void fn_80406F64(MwPly *ply, Sint32 sw) {
    mwsfd_PauseHn(ply, sw);
}

static void mwSfdStop(void) {
    fn_804030F8("E1122602 mwSfdStop: handle is invalid.");
}

static inline void mwsfd_StopSfd(MwPly *ply) {
    void *sfd = ply->sfd;
    if (sfd == NULL) {
        return;
    }
    fn_8040780C(ply);
    ply->stat = 0;
    ply->sfd = NULL;
    if (fn_803F9BF0(sfd) != 0) {
        fn_80406A78(-0x134);
        fn_804030F8("E2003 mwSfdStop:can't stop SFD");
    }
    ply->sfd = sfd;
    fn_80408564(&ply->stm);
    ply->f2A0 = 0;
    if (ply->adxt != NULL) {
        fn_804033B8(ply->adxt);
    }
    if (ply->sj != NULL) {
        fn_803C8294(ply->sj);
    }
}

void fn_8040707C(MwPly *ply) {
    mwsfd_StopSfd(ply);
}

static void mwPlyStartSj(void) {
    fn_804030F8("E1122609 mwPlyStartSj: handle is invalid.");
}

static inline void mwsfd_StartEx(MwPly *ply) {
    MwsfdWork *work = fn_80406EB0();
    if (ply->sfd != NULL) {
        if (MWSFCRE_ResetSfdHn(ply) != 0) {
            fn_804030F8("E0203263: mw_sfd_start_ex: RESET failed.");
            return;
        }
        fn_804081E4(ply);
        fn_8040381C(ply);
        if (fn_80403870(ply) != 0) {
            fn_804030F8("E201213 mw_sfd_start_ex: can't set AddInfSJ");
            return;
        }
        fn_80403854(ply);
        fn_80402918(ply);
    }
    ply->nGetFrm = 0;
    ply->nRelFrm = 0;
    if (fn_803F9128(ply->sfd) != 0) {
        fn_80406A78(-0x137);
        fn_804030F8("E20010703F mwPlySfdStandby: ");
    }
    mwsfd_Pause(ply, ply->f072);
    fn_80408438(&ply->stm, 1);
    fn_804085F0(&ply->stm);
    ply->nSkipFrm = 0;
    ply->f071 = 0;
    ply->stat = 1;
    ply->frmApi = 0;
}

void fn_80407124(MwPly *ply, const char *fname, Sint32 a, Sint32 b) {
    ply->obj1BC = ply->sj1C0;
    mwsfd_StopSfd(ply);
    mwsfd_StartEx(ply);
    if ((Sint32)strlen(fname) > ply->fnameLen) {
        fn_804030F8("E211121: filename is longer.");
        fn_803ACABC(ply->fname, fname, ply->fnameLen);
    } else {
        strcpy(ply->fname, fname);
    }
    ply->f1B0 = 0;
    ply->f1B4 = 0;
    ply->f1B8 = 0xFFFFF;
    ply->reqStart = 1;
    fn_8040351C(ply, a, b);
    fn_80403518(ply, a, b);
}

static void mwPlyStartMem(void) {
    fn_804030F8("E1122610 mwPlyStartMem: handle is invalid.");
    fn_804030F8("E4111701 mwPlyStartMem: can't play file type MPV. Use memory file system(MFS).");
}

void mwPlyStartFname(void *hn, const char *fname) {
    MwPly *ply = (MwPly *)hn;
    if (fn_80407724(ply) != 1) {
        fn_804030F8("E1122601: mwPlyStartFname: handle is invalid.");
        return;
    }
    if (fname == NULL) {
        fn_804030F8("E10915C: mwPlyStartFname: fname is NULL.");
        return;
    }
    fn_80407124(ply, fname, 0, -1);
}

void fn_80407484(MwPly *ply, const char *fname) {
    mwPlyStartFname(ply, fname);
}

Sint32 fn_804074A4(MwPly *ply) {
    Sint32 stat;
    if (ply->sfd == NULL) {
        return 0;
    }
    stat = fn_803F94D8(ply->sfd);
    switch (stat) {
    case 1:
        return 1;
    case 0:
        return 0;
    }
    fn_804030F8("E10821A : Invalid value of SFD_GetPaStat : %d", stat);
    return 0;
}

Sint32 mwPlySfdStart(MwPly *ply) {
    if (fn_803F9CE0(ply->sfd) != 0) {
        fn_80406A78(-0x133);
        fn_804030F8("E20010703G mwPlySfdStart: ");
        return -0x133;
    }
    return 0;
}

/* Uncalled stand-in: the pool has mwPlyGetSfdHn's message here. */
static void mwsfd_GetSfdHnMsg(void) {
    fn_804030F8("E1122640: mwPlyGetSfdHn: handle is invalid.");
}

Sint32 mwPlyGetOutVol(void *hn) {
    MwPly *ply = (MwPly *)hn;
    Sint32 vol;
    Sint32 svol;
    if (!mwsfd_IsHn((MwPly *)hn)) {
        fn_804030F8("E1122606 mwPlyGetOutVol: handle is invalid.");
        return 0;
    }
    if (ply->sfd == NULL) {
        return 0;
    }
    vol = fn_8040300C(ply);
    svol = fn_8040830C(&ply->stm);
    if (vol == svol) {
        return vol;
    }
    if (vol != 0) {
        return vol;
    }
    return svol;
}

void mwPlySetOutVol(void *hn, Sint32 vol) {
    MwPly *ply = (MwPly *)hn;
    if (!mwsfd_IsHn((MwPly *)hn)) {
        fn_804030F8("E1122605 mwPlySetOutVol: handle is invalid.");
        return;
    }
    fn_80403030(ply, vol);
    fn_804083AC(&ply->stm, vol);
}

Sint32 mwPlyGetStat(MwPly *ply) {
    Sint32 stat;
    if (!mwsfd_IsHn(ply)) {
        fn_80406A78(-0xC);
        fn_804030F8("W2004 mwPlyGetStat: handle is invalid");
        return 0;
    }
    if (ply->stat == 2) {
        stat = fn_803FC410(ply->sfd);
        if (stat == 4 || stat == 6) {
            return 2;
        }
        if (stat < 0) {
            return 4;
        }
        return 1;
    }
    return ply->stat;
}

Sint32 fn_80407724(MwPly *ply) {
    if (ply == NULL) {
        return 0;
    }
    return ply->used;
}

void fn_8040773C(MwPly *ply, Sint32 arg, Sint32 base) {
    fn_804034B0(ply->adxt);
    fn_8040307C(ply, arg);
}

void fn_80407784(MwPly *ply, Sint32 id, Sint32 value) {
    fn_803FC224((ply != NULL) ? ply->sfd : NULL, id, value);
}

void *mwPlyGetSfdHn(MwPly *ply) {
    if (!mwsfd_IsHn(ply)) {
        fn_804030F8("E1122640: mwPlyGetSfdHn: handle is invalid.");
        return NULL;
    }
    return ply->sfd;
}
