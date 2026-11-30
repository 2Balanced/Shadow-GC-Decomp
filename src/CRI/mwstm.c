/* CRI MWSFD, 0x80408048..0x80408680: the stream interface (MWSTM in the library's messages, e.g.
 * "MWSTM_ReqStart: can't start" printed by the server file): a table of optional stream functions
 * registered once for the library (.data 0x80569E30: the table and its user count), and the calls
 * that forward a player's stream requests to it.
 *
 * File boundaries: the server file's last function (fn_80407D30) ends at 0x80408048; this file
 * owns the eight-byte .data record after the creation file's 0x110-byte table (0x80569E30, on an
 * 8-byte boundary), which only these functions read. The CFT glue (fn_80408680) that follows uses
 * nothing of it and goes with cft.c.
 *
 * C, built with cflags_cri_sf (GC/2.7 -O4,p, no automatic inlining, no small data, read-only strings). */
#include "CRI/c8.h"

void fn_804030D4(void);
void fn_803F34D8(void *sfd, void *sj, MwObj *obj, Sint32 a, Sint32 b);

MwStmLib lbl_80569E30 = {NULL, 0};

static inline Sint32 mwstm_IsValid(MwStm *stm) {
    if (lbl_80569E30.funcs == NULL) {
        return 0;
    }
    if (stm->used != 1) {
        return 0;
    }
    if (stm->hn == NULL) {
        return 0;
    }
    return 1;
}

static inline void mwstm_Stop(void *hn) {
    if (lbl_80569E30.funcs != NULL && lbl_80569E30.funcs->stop != NULL) {
        lbl_80569E30.funcs->stop(hn);
    }
}

static inline void mwstm_Destroy(MwStm *stm) {
    MwStmIf *funcs = lbl_80569E30.funcs;
    if (stm != NULL && funcs != NULL && funcs->destroy != NULL) {
        funcs->destroy(stm);
    }
}

static inline void mwstm_Release(void) {
    MwStmIf *funcs = lbl_80569E30.funcs;
    if (funcs != NULL && lbl_80569E30.nuser != 0) {
        if (--lbl_80569E30.nuser == 0 && funcs->release != NULL) {
            funcs->release();
        }
    }
}

static inline void mwstm_Start(void *hn, void *obj) {
    if (lbl_80569E30.funcs != NULL && lbl_80569E30.funcs->start != NULL) {
        lbl_80569E30.funcs->start(hn, obj);
    }
}

static inline void mwstm_Func24(void *hn, Sint32 arg) {
    if (lbl_80569E30.funcs != NULL && lbl_80569E30.funcs->func24 != NULL) {
        lbl_80569E30.funcs->func24(hn, arg);
    }
}

static inline void mwstm_Func28(void *hn, Sint32 arg) {
    if (lbl_80569E30.funcs != NULL && lbl_80569E30.funcs->func28 != NULL) {
        lbl_80569E30.funcs->func28(hn, arg);
    }
}

void fn_80408048(MwStm *stm) {
    MwStm *hn;
    MwObj *obj;
    if (mwstm_IsValid(stm) == 1) {
        hn = stm->hn;
        obj = stm->obj;
        if (hn != NULL) {
            fn_804030D4();
            if (mwstm_IsValid(hn) == 1) {
                mwstm_Stop(hn->hn);
            }
            stm->used = 0;
            mwstm_Destroy(hn);
            obj->vtbl->destroy(obj);
            stm->hn = NULL;
            mwstm_Release();
        }
    }
}

void fn_804081E4(MwPly *ply) {
    void *sfd = ply->sfd;
    MwStm *hn = ply->stm.hn;
    MwObj *obj = ply->stm.obj;
    char *sj = ply->stm.sj;
    if (mwstm_IsValid(&ply->stm) == 1) {
        if (hn != NULL) {
            if (mwstm_IsValid(hn) == 1) {
                mwstm_Stop(hn->hn);
            }
        }
        obj->vtbl->reset(obj);
        fn_803F34D8(sfd, sj + 0xC0, obj, 0, 0);
    }
}

Sint32 fn_8040830C(MwStm *stm) {
    Sint32 ret = 0;
    void *hn;
    if (mwstm_IsValid(stm) != 1) {
        return 0;
    }
    hn = stm->hn;
    if (lbl_80569E30.funcs != NULL && lbl_80569E30.funcs->func2C != NULL) {
        ret = lbl_80569E30.funcs->func2C(hn);
    }
    return ret;
}

void fn_804083AC(MwStm *stm, Sint32 arg) {
    if (mwstm_IsValid(stm) == 1) {
        mwstm_Func28(stm->hn, arg);
    }
}

void fn_80408438(MwStm *stm, Sint32 arg) {
    if (mwstm_IsValid(stm) == 1) {
        mwstm_Func24(stm->hn, arg);
    }
}

Sint32 fn_804084C4(MwStm *stm) {
    Sint32 ret = 0;
    void *hn;
    if (mwstm_IsValid(stm) != 1) {
        return 0;
    }
    hn = stm->hn;
    if (lbl_80569E30.funcs != NULL && lbl_80569E30.funcs->getStat != NULL) {
        ret = lbl_80569E30.funcs->getStat(hn);
    }
    return ret;
}

void fn_80408564(MwStm *stm) {
    if (mwstm_IsValid(stm) == 1) {
        mwstm_Stop(stm->hn);
    }
}

void fn_804085F0(MwStm *stm) {
    if (mwstm_IsValid(stm) == 1) {
        void *hn = stm->hn;
        mwstm_Start(hn, stm->obj);
    }
}
