/* CRI MWSFD, 0x8040780C..0x80408048: the player server (MWSFSVR): the busy flags around the SFD
 * server calls, the per-handle server (mwPlyExecSvrHndl), the server loop over the eight players run
 * by the three server threads (MWSFSVR_VsyncThrdProc, MainThrdProc, IdleThrdProc, registered by name
 * in mwsfd.c), and the decode server of a playing handle (mwlSfdExecDecSvrPlaying in its message).
 *
 * File boundaries: the main file (mwsfd.c) ends with mwPlyGetSfdHn, the last user of its string
 * pool; this file's pool (0x8051A108..0x8051A1F0) starts on an 8-byte boundary with the message of
 * MWSFSVR_IsSvrBdrHndl, a function retail does not have (dead-stripped; its message stays in the
 * pool). The first functions (the busy flags) have no data; they set the fields the server
 * functions test. .bss: the handle being served (0x805DEF88).
 *
 * Status (wave 51): Matching. fn_8040780C closed by moving its server loop into an inline
 * (mwsfsvr_ServeLoop) with its own counter; the .bss is one 0x18-byte object (see there).
 * Earlier notes (wave 47, 12/13 functions): fn_80407D30 matched with `case 0: case 3:
 * break;` ahead of case 1 (the extra label gives retail's compare tree: 2, then 0, and the dead
 * branch). Left: fn_8040780C (the busy-flag loop: retail hoists the two zero stores of the second
 * expansion as two copies of the loop counter's zero, r30/r31, where GC/2.7 here hoists one `li 0`;
 * the 1-stores share one register in both. Not the loop pragmas (they do not move the back end's
 * hoisting), the field/parameter/counter types, a written-out expansion or other loop forms).
 * C, built with cflags_cri_sf (GC/2.7 -O4,p, no automatic inlining, no small data, read-only strings). */
/* Wave 50 (S1, tools/schedtrace.py): not a scheduling residue. The loop's preheader reaches the
 * scheduler as `li i,0; li one,1; li zero,0` (one hoisted zero); retail has two zero values made
 * as copies of the counter's zero (`mr r30,r28; mr r31,r28`), which is the optimizer's hoisting
 * and value numbering, before scheduling. The probes/CRI_mwsfsvr_c5w49.py shapes (ClrBusy with
 * literal zeros, macros, written-out stores, typed zeros) all stay at 27 rows. */
#include "CRI/c8.h"

void fn_80403054(void);
void fn_80403058(void);
void fn_804030D4(void);
void fn_804030F8(const char *format, ...);
Sint32 fn_804031B4(Sint32 *lock);
Sint32 fn_80403398(void *adxt);
Sint32 fn_804033EC(void *adxt);
void fn_8040340C(void *adxt, char *fname, Sint32 a, Sint32 b, Sint32 c);
Sint32 fn_804034D8(void *adxt);
Sint32 fn_804030A8(void *sj);
void fn_80403514(MwPly *ply);
Sint32 fn_80406A78(Sint32 err);
MwsfdWork *fn_80406EB0(void);
void fn_80406EBC(MwPly *ply);
void MWSFCRE_SetSupplySj(MwPly *ply);
void fn_80406F64(MwPly *ply, Sint32 sw);
void mwPlySfdStart(MwPly *ply);
Sint32 fn_804084C4(MwStm *stm);
void fn_80408438(MwStm *stm, Sint32 arg);
void fn_803C46E0(void);
Sint32 fn_80407D30(MwPly *ply);
Sint32 fn_803C81A4(void *sj);
Sint32 fn_803F0894(void *sfd);
Sint32 fn_803F977C(void *sfd);
void fn_803FB2F0(void *sfd);
Sint32 fn_803FB344(void);
Sint32 fn_803FB3F0(void *sfd);
void fn_803FB418(void);
Sint32 fn_803FC410(void *sfd);
Sint32 fn_803C0294(void *adxt);

extern Sint32 lbl_805DD87C; /* the library is initialised */
extern Sint32 lbl_805DEF80;
extern Sint32 lbl_805DEF84;

/* The server's state: the handle being served, and 0x14 bytes (to 0x805DEFA0, where CRI/cftcnv.c's
 * 8-byte-aligned tables start) that nothing in the linked code reads, presumably used by the
 * functions the game's link dropped. One 0x18-byte object, as dtk sizes it: our link strips
 * unreferenced data (a separate force_active array was dropped here), so the rest is kept as part
 * of the handle's object. */
typedef struct MwsfsvrState {
    MwPly *ply;             /* 0x00 */
    Sint32 unused[5];       /* 0x04 */
} MwsfsvrState;

MwsfsvrState lbl_805DEF88;

static inline void mwsfsvr_SetBusy(MwPly *ply, Sint32 busy) {
    MwsfdWork *work = fn_80406EB0();
    if (ply != NULL) {
        ply->busy = busy;
    }
    work->busy = busy;
}

/* The server loop: up to ten SFD server passes while the handle stays in the server. Its own
 * inline: with the counter local to the expansion, the two zero stores of the second busy flag are
 * hoisted as copies of the counter's zero (retail's mr r30/r31), which a function-level counter
 * does not give. */
static inline void mwsfsvr_ServeLoop(MwPly *ply) {
    Sint32 i;
    for (i = 0; i < 10; i++) {
        mwsfsvr_SetBusy(ply, 1);
        fn_803C46E0();
        mwsfsvr_SetBusy(ply, 0);
        if (ply->inSvr != 1) {
            break;
        }
    }
}

void fn_8040780C(MwPly *ply) {
    Sint32 i;
    fn_80403058();
    mwsfsvr_SetBusy(ply, 1);
    fn_804030D4();
    mwsfsvr_SetBusy(ply, 0);
    fn_80403054();
    if (ply->inSvr == 1) {
        mwsfsvr_ServeLoop(ply);
    }
}

void fn_804078D8(MwPly *ply, Sint32 busy) {
    mwsfsvr_SetBusy(ply, busy);
}

void fn_80407920(MwPly *ply, Sint32 sw) {
    ply->inDec = sw;
}

void fn_80407928(MwPly *ply, Sint32 sw) {
    ply->inSvr = sw;
}

void fn_80407930(Sint32 lock) {
    fn_80406EB0()->lock58 = lock;
}

#pragma opt_propagation off
Sint32 fn_80407960(MwPly *hn) {
    MwPly *ply = hn;
    void *sfd = ply->sfd;
    ply->inSvr = 1;
    if (ply->used != 1) {
        ply->inSvr = 0;
        return 0;
    }
    lbl_805DEF88.ply = ply;
    ply->inDec = 1;
    fn_803FB2F0(sfd);
    ply->inDec = 0;
    if (ply->stat == 0) {
        ply->playing = 0;
    } else {
        ply->playing = 1;
        fn_80407D30(ply);
    }
    ply->inSvr = 0;
    return fn_803FB3F0(sfd) != 1;
}
#pragma opt_propagation reset

/* Dead-stripped in retail; its message opens the string pool. */
static Sint32 MWSFSVR_IsSvrBdrHndl(MwPly *ply) {
    if (ply == NULL) {
        fn_804030F8("E2011101: MWSFSVR_IsSvrBdrHndl: handle is invalid.");
        return 0;
    }
    return ply->busy;
}

Sint32 mwPlyExecSvrHndl(MwPly *ply) {
    if (lbl_805DD87C != 1) {
        return 0;
    }
    if (ply == NULL) {
        fn_804030F8("E1071901 mwPlyExecSvrHndl: NULL handle.");
        return 0;
    }
    if (ply->used != 1) {
        return 0;
    }
    if (ply->inSvr == 1) {
        return 0;
    }
    if (fn_80406EB0()->busy == 1) {
        return 0;
    }
    return fn_80407960(ply);
}

Sint32 fn_80407AC0(MwPly *ply) {
    return mwPlyExecSvrHndl(ply);
}

static inline void mwsfsvr_CallCb(MwsfdCb cb, void *arg) {
    if (cb != NULL) {
        cb(arg);
    }
}

Sint32 fn_80407AE0(void *arg) {
    MwsfdWork *work;
    Sint32 i;
    Sint32 ret;
    if (lbl_805DD87C != 1) {
        return 0;
    }
    work = fn_80406EB0();
    if (fn_804031B4(&work->lock58) != 1) {
        return 0;
    }
    {
        MwsfdWork *w = fn_80406EB0();
        mwsfsvr_CallCb(w->cb40, w->cbArg44);
    }
    for (i = 0; i < 8; i++) {
        MwPly *ply = &work->ply[i];
        if (ply != NULL) {
            fn_80407AC0(ply);
        }
    }
    work = fn_80406EB0();
    work->lock58 = 0;
    ret = fn_803FB344() != 1;
    {
        MwsfdWork *w = fn_80406EB0();
        mwsfsvr_CallCb(w->cb48, w->cbArg4C);
    }
    if (ret != 1 && fn_80406EB0()->busy != 1) {
        MwsfdWork *w = fn_80406EB0();
        mwsfsvr_CallCb(w->cb50, w->cbArg54);
    }
    return ret;
}

Sint32 MWSFSVR_IdleThrdProc(void *arg) {
    Sint32 ret = 0;
    if (fn_80406EB0()->f010 != 1) {
        ret = fn_80407AE0(arg);
    }
    return ret;
}

Sint32 MWSFSVR_MainThrdProc(void *arg) {
    Sint32 ret = 0;
    if (fn_80406EB0()->f010 == 1) {
        ret = fn_80407AE0(arg);
    }
    return ret;
}

Sint32 MWSFSVR_VsyncThrdProc(void *arg) {
    MwsfdWork *work;
    lbl_805DEF80++;
    lbl_805DEF84++;
    if (lbl_805DD87C == 1) {
        work = fn_80406EB0();
        if (fn_804031B4(&work->lock5C) == 1) {
            if (lbl_805DD87C == 1) {
                fn_803FB418();
            }
            work->lock5C = 0;
        }
    }
    return 0;
}

/* The decode server of a handle that is playing. */
Sint32 fn_80407D30(MwPly *ply) {
    void *sfd;
    void *sfd2;
    MwStm *stm;
    Sint32 stat;
    Sint32 ret;
    switch (ply->stat) {
    case 0:
    case 3:
        break;
    case 1:
        sfd = ply->sfd;
        if (ply->reqStart == 1) {
            if (fn_80403398(ply->adxt) == 2) {
                ret = -1;
            } else {
                if (ply->obj1BC != NULL) {
                    ply->obj1BC->vtbl->reset(ply->obj1BC);
                }
                fn_8040340C(ply->adxt, ply->fname, ply->f1B0, ply->f1B4, ply->f1B8);
                if (fn_804033EC(ply->adxt) == -1) {
                    ply->stat = 4;
                    fn_80406A78(-0x66);
                    fn_804030F8("E211141 MWSTM_ReqStart: can't start '%s'", ply->fname);
                    ply->reqStart = 0;
                    ret = -1;
                } else {
                    MWSFCRE_SetSupplySj(ply);
                    ret = 1;
                }
            }
            if (ret == 1) {
                ply->reqStart = 0;
            }
        }
        if (ply->stm.used == 1) {
            Sint32 stmStat;
            stm = &ply->stm;
            stat = fn_803FC410(ply->sfd);
            stmStat = fn_804084C4(stm);
            if (stat == 3 && (stmStat == 2 || stm->obj->vtbl->query(stm->obj, 1) == 0)) {
                mwPlySfdStart(ply);
                if (!ply->f072) {
                    fn_80406F64(ply, 0);
                }
                if (ply->f070 == 1 && fn_803F0894(ply->sfd) != 0) {
                    fn_804030F8("E99072103 mwPlyStartXX: can't link stream");
                }
                if (!ply->f072) {
                    fn_80408438(stm, 0);
                }
            }
        } else if (fn_803FC410(ply->sfd) == 3) {
            mwPlySfdStart(ply);
            if (!ply->f072) {
                fn_80406F64(ply, 0);
            }
            if (ply->f070 == 1 && fn_803F0894(ply->sfd) != 0) {
                fn_804030F8("E99072103 mwPlyStartXX: can't link stream");
            }
        }
        stat = fn_803FC410(sfd);
        if (stat == 4 || stat == 6) {
            ply->stat = 2;
        }
        break;
    case 2:
        sfd2 = ply->sfd;
        if (ply->f071 == 1 && fn_803C81A4(ply->sj) == 0) {
            if (fn_803F977C(sfd2) != 0) {
                fn_804030F8("E99072102 mwlSfdExecDecSvrPlaying: can't term");
            }
            ply->f071 = 0;
        }
        if (!ply->f070 && !ply->f071 && fn_803C81A4(ply->sj) == 0) {
            fn_80406EBC(ply);
        }
        if (fn_803FC410(sfd2) == 6) {
            ply->stat = 3;
        }
        break;
    }
    if (ply->adxt != NULL && fn_804034D8(ply->adxt) != 0) {
        ply->stat = 4;
    }
    if (ply->sj != NULL && fn_804030A8(ply->sj) == 1) {
        ply->stat = 4;
    }
    fn_80403514(ply);
    return 0;
}
