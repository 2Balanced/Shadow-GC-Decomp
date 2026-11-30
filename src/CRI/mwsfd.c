/* CRI MWSFD, 0x80406894..0x8040780C: the library's main file ("MWSFD/GC Ver.3.50 Build:Feb 28 2005
 * 19:36:03", "Append: MW2407 GC20Apr2004Patch2"): the SFD error callback, initialisation
 * (mwPlySfdInit / mwPlyInitSfdFx, which registers the three server threads with SVM by name), the
 * start, stop and pause functions (mwPlyStartFname, mwPlyStartFnameRange, mwPlyStartAfs,
 * mwPlyStartSj, mwPlyStartMem, mwSfdStop, mwPlyPause), the volume and status functions and the
 * handle helpers.
 *
 * File boundaries: the banner opens the string pool on an 8-byte boundary (0x80519950, after the
 * creation file's pool); the first user of the pool is the error callback fn_80406894. The pool
 * runs to the 8-byte boundary at 0x8051A108 (the server file's pool); its last user is
 * mwPlyGetSfdHn (0x804077B8), so the file ends at 0x8040780C. .bss: the library state from
 * 0x805DD878 (the initialisation flag 0x805DD87C, the 0x15B4-byte work area 0x805DD9CC with the
 * eight player handles, the vsync counters 0x805DEF80/0x805DEF84) to 0x805DEF88.
 *
 * Only the small functions are written so far; the unit stays NonMatching (its string pool and
 * .bss also need every function in place). C, built with cflags_cri_sf. */
#include "CRI/c8.h"

void fn_804030F8(const char *format, ...);
Sint32 fn_8040300C(MwPly *ply);
void fn_80403030(MwPly *ply, Sint32 vol);
void fn_8040307C(MwPly *ply, Sint32 arg);
void fn_804034B0(void *adxt);
Sint32 fn_8040830C(MwStm *stm);
void fn_804083AC(MwStm *stm, Sint32 vol);
void fn_80407400(MwPly *ply, const char *fname);
Sint32 fn_803F94D8(void *sfd);
Sint32 fn_803F9CE0(void *sfd);
Sint32 fn_803F977C(void *sfd);
Sint32 fn_803FC410(void *sfd);
void fn_803FC224(void *sfd, Sint32 id, Sint32 value);
Sint32 fn_80403398(void *adxt);

extern MwsfdWork lbl_805DD9CC;

#define mwsfd_IsHn(ply) ((((ply) == NULL) ? 0 : (ply)->used) == 1)

/* Records the last error code; returns it, or 0 when it is 0. */
Sint32 fn_80406A78(Sint32 err) {
    lbl_805DD9CC.err = err;
    return (err == 0) ? 0 : err;
}

Sint32 fn_80406B70(void) {
    return lbl_805DD9CC.f03C;
}

Sint32 fn_80406B80(void) {
    return lbl_805DD9CC.f038;
}

void fn_80406E88(void *obj, const char *msg) {
    fn_804030F8(msg);
}

MwsfdWork *fn_80406EB0(void) {
    return &lbl_805DD9CC;
}

void fn_80406EBC(MwPly *ply) {
    void *adxt = ply->adxt;
    void *sfd = ply->sfd;
    if (adxt != NULL && fn_80403398(adxt) == 3) {
        fn_803F977C(sfd);
    }
}

void fn_80407484(MwPly *ply, const char *fname) {
    fn_80407400(ply, fname);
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

Sint32 mwPlyGetOutVol(MwPly *ply) {
    Sint32 vol;
    Sint32 svol;
    if (!mwsfd_IsHn(ply)) {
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

void mwPlySetOutVol(MwPly *ply, Sint32 vol) {
    if (!mwsfd_IsHn(ply)) {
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
    if (ply->stat != 2) {
        return ply->stat;
    }
    stat = fn_803FC410(ply->sfd);
    if (stat == 4 || stat == 6) {
        return 2;
    }
    if (stat >= 0) {
        return 1;
    }
    return 4;
}

Sint32 fn_80407724(MwPly *ply) {
    if (ply == NULL) {
        return 0;
    }
    return ply->used;
}

void fn_8040773C(MwPly *ply, Sint32 arg) {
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
