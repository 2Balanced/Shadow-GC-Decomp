/* CRI MWSFD, 0x804026E8..0x8040300C: frames (the mwsffrm module of its messages): the picture
 * header callback that the stream header parser (SFH) runs for every video packet, and the get and
 * release frame API (mwPlyGetCurFrm, mwPlyRelCurFrm) with the conversion of an SFD frame into the
 * player's frame information.
 *
 * File boundaries: this is the first file of the MWSFD library. Its .data (the header callback's
 * jump table, 0x80569CF8) starts on an 8-byte boundary after the SFH file's jump table, and its
 * string pool (0x80518BF8..0x80518EC0) follows the timer file's one string. The pool keeps the
 * messages of the frame functions retail does not have (mwPlyGetNumRemainFrm, mwPlyGetNumSkipDisp,
 * mwPlyGetNextPicUsr, mwPlyRelFrm, mwPlyGetFrm, mwPlyGetFrmSync, mwPlySetFrmSync and the picture
 * type conversion to SFD): they were dead-stripped, so they stand here only as their messages, in
 * the order the pool has them. The file ends with mwPlyGetCurFrm, the last user of the pool.
 *
 * Status (wave 53): Matching. fn_804026E8 needed the SFH handle declared last (the lowest local
 * index, so it is visited first) with 29 neighbours, so it waits for the second simplify pass and
 * is pushed after the player: the results of the first two readers (fn_80401D54, fn_80401C64) go
 * through an identity inline, whose kept copies are two more neighbours of the handle (and of the
 * player), while the GOP-top flag, pushed in the first pass after type and tmpRef, keeps r29
 * (probes/CRI_mwsffrm_W53C4b.py, n_ab; one wrapper or the old declaration order: 12-25 rows).
 * History (wave 47): NonMatching, 6/7 functions. mwPlyGetCurFrm matched with both parameters untyped
 * (void *) and cast into locals; fn_80402AF8 with a declaration order found by shapesearch's climb,
 * opt_propagation off around it and the tag size's decrement folded into the call's argument.
 * Left: fn_804026E8 (12 rows, registers only): the allocator trace shows the GOP-top flag with 29
 * neighbours (set aside, r31) and the SFH handle with 27, where retail has the handle first: the
 * handle would need two more neighbours and the flag one fewer (the store order, an inline for
 * the header entry, inlines for the readers and every declaration order left them so).
 * The .rodata pool is in retail's order.
 * Wave 49 trace: retail's order (handle, ply, flag, tmpRef) needs the handle set aside (+2
 * neighbours), the flag pushed in the first pass (-1: its 29 are the switch's five values, the
 * seq/pstr loads and the record stores after the handle's last use, none removable without new
 * code) and the flag declared before tmpRef; an inline computing the flag did not move it.
 * C, built with cflags_cri_sf (GC/2.7 -O4,p, no automatic inlining, no small data, read-only
 * strings). */
#include "CRI/c8.h"

typedef struct SfdFrmBuf {
    char *data;
    Sint32 size;
} SfdFrmBuf;

/* The picture attributes of an SFD frame (copied whole into the frame information). */
typedef struct SfdPicAtr {
    Sint32 f00;
    Sint32 f04;
    Sint32 f08;
    Sint32 f0C;
    Sint32 pstruct;                             /* 0x10 */
    Sint32 f14;
    Sint32 f18;
    Sint32 f1C;
    Sint32 f20;
    Sint8 topFirst;                             /* 0x24 */
    Sint8 f25;
    Sint8 f26;
    Sint8 f27;
    Sint32 f28;
    Sint32 f2C;
    Sint32 f30;
    Sint32 f34;
} SfdPicAtr;

/* An SFD frame (its fields as the conversion reads them). */
typedef struct SfdFrm {
    Sint32 f00;
    Sint32 f04;
    Sint32 f08;
    Sint32 f0C;
    Sint32 ptype;                               /* 0x10 */
    Sint32 f14;
    Sint32 fpsBase;                             /* 0x18 */
    Sint32 field;                               /* 0x1C */
    Sint32 f20;
    Sint32 f24;
    Sint32 f28;
    Sint32 f2C;
    Sint32 f30;
    Sint32 f34;
    SfdFrmBuf *usr;                             /* 0x38 */
    Sint32 f3C;
    Sint32 f40;
    Sint32 f44;
    SfdPicAtr atr;                              /* 0x48 */
} SfdFrm;

/* The frame information mwPlyGetCurFrm returns (0x90 bytes). */
typedef struct MwsfdFrmInf {
    Sint32 f00;
    Sint32 f04;
    Sint32 f08;
    Sint32 f0C;
    Sint32 f10;
    Sint32 f14;
    Sint32 f18;
    Sint32 f1C;
    Sint32 fps;                                 /* 0x20 */
    Sint32 f24;
    Sint32 f28;
    Sint32 f2C;
    Sint32 f30;
    Sint32 f34;
    Sint32 f38;
    Sint32 f3C;
    Sint32 f40;
    char *usr;                                  /* 0x44 */
    Sint32 usrSize;                             /* 0x48 */
    Sint32 f4C;
    SfdPicAtr atr;                              /* 0x50 */
    char *tag;                                  /* 0x88 */
    Sint32 tagSize;                             /* 0x8C */
} MwsfdFrmInf;

void fn_803FC224(void *sfd, Sint32 id, void *value);
Sint32 fn_803F8764(void *sfd, Sint32 a, Sint32 b, void *out);
void fn_803F9588(void *sfd, void *frm);
void fn_803F9654(void *sfd, SfdFrm **frm);
Sint32 fn_803F8BD0(void *sfd);
Sint32 fn_803FC970(void *sfd, Sint32 *fps);
void fn_803CF7C4(char *data, Sint32 size, char **tag, Sint32 *tagSize);
Sint32 fn_803CF8DC(char *tag, Sint32 tagSize);
void *fn_80401FEC(void *buf, Sint32 len);
void fn_80401FC0(void *sfh);
Sint32 fn_80401D54(void *sfh, Sint32 *out);
Sint32 fn_80401C64(void *sfh, Sint32 id, Sint32 *out);
Sint32 fn_80400338(void *sfh, Sint32 id, Sint32 *out);
Sint32 fn_8040102C(void *sfh, Sint32 *out);
Sint32 fn_803FF848(void *sfh, Sint32 id, Sint32 *out);
Sint32 fn_80402344(Sint32 a, Sint32 b, Sint32 c);
void fn_804030F8(const char *format, ...);
void fn_80403764(MwPly *ply);
Sint32 fn_80406B80(void);
Sint32 fn_80407724(MwPly *ply);
void *mwPlyGetSfdHn(MwPly *ply);

/* A reader's result passed through an inline: the kept copy of the call result is one more
 * interference neighbour of the SFH handle (see the header). */
static inline Sint32 mwsffrm_Result(Sint32 r) {
    return r;
}

/* The picture header callback: records the picture type and GOP position of each video packet. */
void fn_804026E8(MwPly *ply, void *buf, Sint32 len) {
    Sint32 vid;
    Sint32 pstr;
    Sint32 seq;
    Sint32 tr;
    Sint32 code;
    Sint32 gopTop;
    Sint32 tmpRef;
    Sint32 type;
    Sint32 idx;
    void *sfh;
    ply->nHdr++;
    if (len < 0x800 || buf == NULL) {
        return;
    }
    sfh = fn_80401FEC(buf, len);
    if (sfh == NULL) {
        return;
    }
    if (mwsffrm_Result(fn_80401D54(sfh, &vid)) != 1 || vid != 1) {
        fn_80401FC0(sfh);
        return;
    }
    gopTop = 0;
    if (mwsffrm_Result(fn_80401C64(sfh, 0xE0, &seq)) != 1 || seq != 1) {
        gopTop = 0;
    } else if (fn_80400338(sfh, 0xE0, &pstr) != 1) {
        gopTop = 0;
    } else if (pstr == 3) {
        gopTop = 1;
    }
    if (fn_8040102C(sfh, &tr) != 1) {
        tmpRef = -1;
    } else {
        tmpRef = tr;
    }
    if (fn_803FF848(sfh, 0xE0, &code) != 1) {
        type = 0x11;
    } else {
        switch (code) {
        case 1:
            type = 0x21;
            break;
        case 3:
            type = 0x51;
            break;
        case 6:
            type = 0x61;
            break;
        case 0:
        case 2:
        case 4:
        case 5:
        case 7:
        case 8:
        default:
            type = 0x11;
            break;
        }
    }
    idx = ply->hdrIdx;
    ply->hdr[idx].no = ply->nHdr - 1;
    ply->hdr[idx].gopTop = gopTop;
    ply->hdr[idx].tmpRef = tmpRef;
    ply->hdr[idx].type = type;
    ply->hdr[idx].valid = 1;
    ply->hdrIdx++;
    ply->hdrIdx = ply->hdrIdx % 8;
    fn_80401FC0(sfh);
}

void fn_804028C0(MwPly *ply) {
    void *sfd = ply->sfd;
    fn_803FC224(sfd, 0x4B, fn_804026E8);
    fn_803FC224(sfd, 0x4C, ply);
}

void fn_80402918(MwPly *ply) {
    Sint32 i;
    ply->nHdr = 0;
    ply->f0B8 = 0;
    ply->hdrIdx = 0;
    for (i = 0; i < 8; i++) {
        ply->hdr[i].valid = 0;
        ply->hdr[i].no = 0;
        ply->hdr[i].gopTop = 0;
        ply->hdr[i].tmpRef = 0;
        ply->hdr[i].type = 0x11;
    }
}

/* Dead-stripped in retail; only their messages are left in the pool. */
static void mwPlyGetNumRemainFrm(void) {
    fn_804030F8("E409171: mwPlyGetNumRemainFrm: handle is invalid.");
}

static void mwPlyGetNumSkipDisp(void) {
    fn_804030F8("E202231: mwPlyGetNumSkipDisp: handle is invalid.");
}

static void mwPlyGetNextPicUsr(void) {
    fn_804030F8("E3122201: mwPlyGetNextPicUsr: handle is invalid.");
}

static inline Sint32 mwsffrm_IsNextFrmReady(MwPly *ply) {
    void *sfd;
    if (fn_80407724(ply) != 1) {
        fn_804030F8("E1122618: mwPlyIsNextFrmReady: handle is invalid.");
        return 0;
    }
    sfd = mwPlyGetSfdHn(ply);
    if (sfd == NULL) {
        return 0;
    }
    return fn_803F8BD0(sfd);
}

/* Dead-stripped in retail (mwPlyGetCurFrm has it inline). */
static Sint32 mwPlyIsNextFrmReady(MwPly *ply) {
    return mwsffrm_IsNextFrmReady(ply);
}

#define MWSFFRM_CHECK_API(ply)                                                                    \
    if ((ply)->frmApi == 0) {                                                                     \
        (ply)->frmApi = 1;                                                                        \
    } else if ((ply)->frmApi != 1) {                                                              \
        fn_804030F8("E4110902: Don't use another type get/rel frame API together.");              \
    }

void mwPlyRelCurFrm(MwPly *ply) {
    void *frm;
    Sint32 nget;
    Sint32 nrel;
    void *sfd;
    if (fn_80407724(ply) != 1) {
        fn_804030F8("E1122615: mwPlyRelCurFrm: handle is invalid.");
        return;
    }
    frm = ply->curFrm;
    nget = ply->nGetFrm;
    nrel = ply->nRelFrm;
    MWSFFRM_CHECK_API(ply);
    sfd = mwPlyGetSfdHn(ply);
    if (nget > nrel) {
        fn_803F9588(sfd, frm);
        ply->nRelFrm++;
        ply->nGetFrm = ply->nRelFrm;
    }
}

typedef struct MwsfdPicInf {
    Sint32 f08;
    Sint32 f0C;
    Sint32 f10;
    Sint16 f14;
    Sint16 f16;
} MwsfdPicInf;

void fn_80402A98(void *sfd, Sint32 a, Sint32 b, Sint32 *out) {
    MwsfdPicInf inf;
    fn_803F8764(sfd, a, b, &inf);
    out[0] = inf.f10;
    out[1] = inf.f08;
    out[2] = inf.f0C;
    out[3] = inf.f16;
    out[4] = inf.f14;
    out[5] = inf.f14;
}

static void mwPlyRelFrm(void) {
    fn_804030F8("E410132: mwPlyRelFrm: handle is invalid.");
}

static void mwl_convPtypeToSFD(void) {
    fn_804030F8("mwl_convPtypeToSFD : Invalid Ptype");
}

static inline Sint32 mwsffrm_DecideFrmTypeInl(SfdFrm *frm) {
    Sint32 type = 0;
    switch (frm->atr.pstruct) {
    case 3:
        if (!frm->atr.topFirst) {
            type = 2;
        }
        break;
    case 1:
    case 2:
        type = 2;
        break;
    case 0:
    default:
        fn_804030F8("E301271: mwsffrm_DecideFrmType() : Invalid Pstruct");
        break;
    }
    return type;
}

static inline Sint32 mwl_convPtypeFromSFDInl(Sint32 ptype) {
    switch (ptype) {
    case 1:
        return 1;
    case 2:
        return 2;
    case 3:
        return 3;
    case 4:
        return 4;
    }
    fn_804030F8("mwl_convPtypeFromSFD : Invalid Ptype");
    return 1;
}

/* Out of line in the original (their messages sit here in the pool); retail has them only
 * expanded in fn_80402AF8. */
static Sint32 mwsffrm_DecideFrmType(SfdFrm *frm) {
    return mwsffrm_DecideFrmTypeInl(frm);
}

static Sint32 mwl_convPtypeFromSFD(Sint32 ptype) {
    return mwl_convPtypeFromSFDInl(ptype);
}

/* Converts an SFD frame into the player's frame information. */
#pragma opt_propagation off
void fn_80402AF8(MwPly *ply, SfdFrm *frm, MwsfdFrmInf *inf) {
    Sint32 ptagSize;
    Sint32 field;
    Sint32 ptype;
    Sint32 scale;
    Sint32 f20;
    Sint32 f00;
    Sint32 f04;
    Sint32 f08;
    Sint32 f0C;
    Sint32 f34;
    Sint32 fpsBase;
    Sint32 f30;
    Sint32 f24;
    Sint32 f28;
    Sint32 f2C;
    void *list;
    void *head;
    Sint32 usrSize;
    char *ptag;
    Sint32 type;
    char *ftag;
    Sint32 ftagSize;
    void *sfd;
    Sint32 t24;
    Sint32 t34;
    Sint32 fps;
    Sint32 tagSize;
    char *tag;
    char *usr;
    sfd = ply->sfd;
    f20 = frm->f20;
    switch (frm->field) {
    case 1:
        field = 1;
        break;
    case 2:
        field = 2;
        break;
    case 3:
        field = 3;
        break;
    default:
        field = 3;
        break;
    }
    f00 = frm->f00;
    f04 = frm->f04;
    f08 = frm->f08;
    f0C = frm->f0C;
    switch (frm->ptype) {
    case 1:
        ptype = 1;
        break;
    case 2:
        ptype = 2;
        break;
    case 3:
        ptype = 3;
        break;
    case 4:
        ptype = 4;
        break;
    default:
        fn_804030F8("mwl_convPtypeFromSFD : Invalid Ptype");
        ptype = 1;
        break;
    }
    f34 = frm->f34;
    fpsBase = frm->fpsBase;
    f30 = frm->f30;
    f2C = frm->f2C;
    f24 = frm->f24;
    f28 = frm->f28;
    if (fn_803FC970(sfd, &fps) != 0) {
        fn_804030F8("E201301: MWSFD: GetFps failed.");
    }
    scale = fpsBase * 1000;
    t24 = fn_80402344(f34, fps, scale);
    t34 = fn_80402344(f30, fps, scale);
    inf->f00 = f20;
    inf->f08 = field;
    inf->f0C = f00;
    inf->f10 = f04;
    inf->f14 = f08;
    inf->f18 = f0C;
    inf->f1C = ptype;
    inf->fps = fps;
    inf->f24 = t24;
    inf->f28 = f34;
    inf->f2C = fpsBase;
    inf->f30 = f2C;
    inf->f34 = t34;
    inf->f38 = f30;
    inf->f3C = f24;
    inf->f40 = f28;
    head = ply->f160;
    list = ply->f178;
    usr = frm->usr->data;
    usrSize = frm->usr->size;
    if (fn_80406B80() != 1) {
        inf->usr = NULL;
        inf->usrSize = 0;
    } else if (list == head) {
        inf->usr = NULL;
        inf->usrSize = 0;
    } else {
        if (usr != NULL && usrSize > 4) {
            usr += 4;
            usrSize -= 4;
        }
        inf->usr = usr;
        inf->usrSize = usrSize;
    }
    tag = NULL;
    tagSize = 0;
    ptag = frm->usr->data;
    ptagSize = frm->usr->size;
    inf->tag = NULL;
    inf->tagSize = 0;
    if (ptag != NULL && ptagSize > 4) {
        ptag += 4;
        fn_803CF7C4(ptag, ptagSize - 4, &tag, &tagSize);
    }
    if (tag != NULL && tagSize > 0) {
        inf->tag = tag;
        inf->tagSize = tagSize;
    }
    ftagSize = inf->tagSize;
    ftag = inf->tag;
    type = mwsffrm_DecideFrmTypeInl(frm);
    if (fn_80406B80() == 1 && fn_803CF8DC(ftag, ftagSize) == 1) {
        type = 2;
    }
    inf->f4C = type;
    memcpy(&inf->atr, &frm->atr, sizeof(SfdPicAtr));
}
#pragma opt_propagation reset

static inline void mwsffrm_SaveFrmAtr(MwPly *ply, SfdFrm *frm) {
    ply->f088 = frm->atr.pstruct;
    ply->f08C = frm->atr.f14;
    ply->f090 = frm->atr.topFirst;
    ply->f094 = frm->atr.f25;
    ply->f098 = frm->atr.f26;
    ply->f09C = frm->f3C;
    ply->f0A0 = frm->f40;
    ply->f0A4 = 0;
}

void mwPlyGetCurFrm(void *hn, void *buf) {
    MwPly *ply = (MwPly *)hn;
    MwsfdFrmInf *inf = (MwsfdFrmInf *)buf;
    void *sfd;
    SfdFrm *frm;
    Sint32 i;
    Sint32 n;
    if (fn_80407724(ply) != 1) {
        fn_804030F8("E1122614: mwPlyGetCurFrm: handle is invalid.");
        memset(inf, 0, sizeof(MwsfdFrmInf));
        inf->f00 = 0;
        return;
    }
    MWSFFRM_CHECK_API(ply);
    sfd = mwPlyGetSfdHn(ply);
    if (sfd == NULL) {
        memset(inf, 0, sizeof(MwsfdFrmInf));
        inf->f00 = 0;
        return;
    }
    fn_803F9654(sfd, &frm);
    if (frm != NULL && ply->f054 == 0) {
        n = ply->cprm.nfrm;
        for (i = 0; i < n; i++) {
            if (mwsffrm_IsNextFrmReady(ply) != 1) {
                break;
            }
            fn_803F9588(sfd, frm);
            ply->nSkipFrm++;
            fn_803F9654(sfd, &frm);
        }
    }
    if (frm != NULL) {
        ply->nGetFrm++;
        ply->curFrm = frm;
        mwsffrm_SaveFrmAtr(ply, frm);
        fn_80402AF8(ply, frm, inf);
        inf->f04 = inf->f24;
        ply->f0B8 = inf->f30;
        if (ply->f190 < inf->f30) {
            fn_80403764(ply);
        }
        ply->f190 = inf->f30;
    } else {
        inf->f00 = 0;
    }
}

/* Dead-stripped in retail; only their messages are left in the pool. */
static void mwPlyGetFrm(void) {
    fn_804030F8("E410131: mwPlyGetFrm: handle is invalid.");
}

static void mwPlyGetFrmSync(void) {
    fn_804030F8("E2010801: mwPlyGetFrmSync: handle is invalid.");
}

static void mwPlySetFrmSync(void) {
    fn_804030F8("E1122629: mwPlySetFrmSync: handle is invalid.");
}
