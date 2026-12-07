/* CRI MWSFD, 0x80403520..0x80403EC4: the player's frame-conversion layer over CRI SFX
 * (MWSFSFX in its messages: MWSFSFX_SetOutBufSize, the mwPlyFx* composition, Z-scale/offset and
 * conversion functions, MWSFD_MakeTblZ16/Z32), the additional-information SJ (mwPlyAttachAddInfBuf,
 * the "SFXINFS"/"SFXINFE" and "CRITAGS"/"CRITAGE" tags) and the SFX callbacks (fn_80403E04 ..
 * fn_80403E94).
 *
 * File boundaries: its string pool is 0x80518EC0..0x80519400 (it begins with the message of
 * mwPlyFxGetCompoMode and ends on the 8-byte boundary before the creation file's table at
 * 0x80519400); the pool keeps the messages of dead-stripped mwPlyFx* functions, which stand here
 * as uncalled stand-ins (the linker drops them) in the order the pool has them. The first function
 * is fn_80403520 (the frame conversion that fn_80408680 hands to CFT); the creation file starts
 * with MWSFCRE_DestroySfd's user MWSFCRE_DestroySfd.
 *
 * Status (wave 53): Matching. fn_80403A68's second plane loads its address before its pitch
 * (the third plane the other way round): with opt_propagation off around the function, the second
 * plane's two values are block locals assigned address first (declared address first), so they
 * stay where they are assigned instead of being forwarded to their stores (probes/CRI_mwsfsfx_W53C4b.py).
 * History: fn_80403A68 (wave 47: 2 rows, after the first plane's pitch is read into a named local before
 * its inline call, which gives the halved height its register; was 7 rows: the Y pitch and the halved height of the three-plane branch take r4/r5 the
 * other way round; shapesearch and 20 spellings of the plane stores found nothing). Wave 47 trace:
 * the pitch is the first expansion's parameter (node 54) and the halved height the optimizer's
 * shared temporary (node 48), so the pitch is coloured first; every parameter and store order of
 * the plane inline, a nested three-plane inline (with the half as its local or parameter), a
 * halving inline, written-out planes and a named half local left it so. Left: the second
 * plane's two loads come pitch first where retail loads the address first (parameter and store
 * orders of the inline, locals for the second plane, pragmas and declaration orders left it).
 * fn_804039C4 is MWSFSFX_SetOutBufSize (named from its message).
 * Wave 50 (S1, tools/schedtrace.py, probes/CRI_mwsfsfx_W50s1.py): the plane block is scheduled once
 * (first pass). The second plane's two loads both wait on the first plane's store chain, become
 * ready in the same cycle with equal height (16) and free nothing, so the input order decides,
 * and the input has the pitch first: the address is forwarded to its store (no store lies between
 * its load and that store) while the pitch stays where the argument was evaluated (the address
 * store lies between). So the parameter order does not decide it: a reversed-parameter inline
 * for the second plane only and locals for both values stay at 2 rows, written out 3.
 * Round 2 (CRI/mpv_coef's lever): forcing the block through the second pass with a folded no-op
 * (`(f10 + (Sint32)((Uint32)(f10 & 0x80000000) >> 31)) >> 1` leaves a dead rlwinm) does run it
 * again, but with real registers the two loads (pitch r3, address r0, as in retail) still tie
 * (height 16, no anti edge left open) and keep the input order: 3 rows (the add's operands swap).
 * Since retail has the same registers, its first-pass input already had the address first.
 * C, built with cflags_cri_sf. */
#include "CRI/c8.h"

/* A chunk of a stream joint (an address and a size). */
typedef struct MwsfsfxCk {
    char *data;
    Sint32 size;
} MwsfsfxCk;

/* The frame information of mwsffrm.c, as far as this file reads it. */
typedef struct MwsfsfxFrm {
    void *f00;
    Sint32 f04;
    Sint32 bufFmt;                              /* 0x08 */
    Sint32 f0C;
    Sint32 f10;
    char pad14[0x1C];
    Sint32 no;                                  /* 0x30 */
    Sint32 f34;
    char pad38[0x50];
    char *tag;                                  /* 0x88 */
    Sint32 tagSize;                             /* 0x8C */
} MwsfsfxFrm;

/* The conversion information handed to SFX (fn_803CFB24). */
typedef struct MwsfsfxCnv {
    Sint32 bufFmt;                              /* 0x00 */
    Sint32 f04;
    Sint32 f08;
    Sint32 f0C;
    Sint32 f10;
    Sint32 f14;
    Sint32 f18;
    Sint32 f1C;
    Sint32 f20;
    Sint32 f24;
    Sint32 f28;
    Sint32 f2C;
    Sint32 f30[5];
    Sint32 f44;
    Sint32 f48;
    Sint32 f4C;
    Sint32 f50;
    Sint32 f54;
    Sint32 f58;
    Sint32 f5C;
    Sint32 pstruct;                             /* 0x60 */
    Sint32 cfmt;                                /* 0x64 */
    Sint32 f68;
    Sint32 f6C;
    Sint32 f70;
    Sint32 cpos74;                              /* 0x74 */
    Sint32 cpos78;                              /* 0x78 */
    Sint32 f7C[3];
    char *tag;                                  /* 0x88 */
    Sint32 tagSize;                             /* 0x8C */
    Sint32 f90;
    Sint32 f94;
    Sint32 f98[3];
} MwsfsfxCnv;

void fn_804030F8(const char *format, ...);
void fn_80402A98(void *sfd, Sint32 a, Sint32 b, Sint32 *out);
Sint32 fn_80407724(MwPly *ply);
void MWSFCRE_DestroySfd(MwPly *ply);
void fn_803CFB24(void *sfx, MwsfsfxCnv *cnv, Sint32 a, void *work, Sint32 b, Sint32 c, Sint32 d,
                 Sint32 e);
void fn_803D101C(void *sfx, void *func);
void fn_803CFF44(void *sfx, MwsfsfxCnv *cnv, void *work);
void fn_803CFA3C(void *sfx, Sint32 *a, Sint32 *b);
void fn_803CFB1C(void *sfx, Sint32 a);
void fn_803CFA6C(void *sfx, char *data, Sint32 size);
void fn_803CFB10(void *sfx, Sint32 a, Sint32 b);
void fn_803CFB08(void *sfx, Sint32 a);
char *fn_803CACD0(MwsfsfxCk *mem, const char *tag, const char *stop, MwsfsfxCk *found);
void *fn_803CA96C(void *buf, Sint32 size, Sint32 x);
Sint32 fn_803FE5C4(void *sfd, Sint32 idx, Sint32 a, Sint32 b);
Sint32 fn_803CF88C(char *tag, Sint32 size);
Sint32 fn_803D1098(void *a, void *b, void *c, void *d);
Sint32 fn_803D10F8(void *a, void *b, void *c, void *d);
Sint32 fn_803D1384(void *a, void *b, void *c, void *d);
void fn_803D13D4(void);
void fn_803D1370(void (*func)(void *obj, const char *msg), void *obj);
void fn_80403A68(MwPly *ply, MwsfsfxFrm *frm, MwsfsfxCnv *cnv);

static inline Sint32 mwsfsfx_IsStopped(MwPly *ply) {
    return ply->cprm.ftype == 2;
}

static inline Sint32 mwsfsfx_IsCompoOk(Sint32 mode) {
    if (mode == 0 || mode == 0x101) {
        return 1;
    }
    return 0;
}

static inline void mwsfsfx_SetPlane(Sint32 *pl, Sint32 addr, Sint32 pitch, Sint32 height) {
    pl[0] = addr;
    pl[1] = pitch;
    pl[2] = height;
}

static inline Sint32 mwsfsfx_GopTop(MwPly *ply, Sint32 no) {
    if (ply->hdr[no % 8].valid != 1) {
        return 0;
    }
    return ply->hdr[no % 8].gopTop;
}

static inline Sint32 mwsfsfx_PicType(MwPly *ply, Sint32 no) {
    if (ply->hdr[no % 8].valid != 1) {
        return 0x11;
    }
    return ply->hdr[no % 8].type;
}

/* Uncalled stand-ins: retail dropped them; they keep their messages in the pool. */
static void mwPlyFxGetCompoMode(void) {
    fn_804030F8("E2011915: mwPlyFxGetCompoMode: handle is invalid.");
}

static void mwPlyGetCnvBottomUp(void) {
    fn_804030F8("E404011: mwPlyGetCnvBottomUp: handle is invalid.");
}

static void mwPlySetCnvBottomUp(void) {
    fn_804030F8("E404010: mwPlySetCnvBottomUp: handle is invalid.");
}

static void MWSFD_MakeTblZ32(void) {
    fn_804030F8("E202285: MWSFD_MakeTblZ32: handle is invalid.");
    fn_804030F8("E202286: MWSFD_MakeTblZ32: getfrm is failed.");
}

static void MWSFD_MakeTblZ16(void) {
    fn_804030F8("E202283: MWSFD_MakeTblZ16: handle is invalid.");
    fn_804030F8("E202284: MWSFD_MakeTblZ16: getfrm is failed.");
}

static void mwPlyAttachAddInfBuf(void) {
    fn_804030F8("SFXINFS");
    fn_804030F8("SFXINFE");
    fn_804030F8("W2121001 : mwPlyAttachAddInfBuf(): bufsize is short.");
}

/* Converts the current frame with SFX. */
void fn_80403520(MwPly *ply, MwsfsfxFrm *frm, Sint32 a, void *func, Sint32 b, Sint32 c, Sint32 d,
                 Sint32 e) {
    Sint32 work[0x11];
    MwsfsfxCnv cnv;
    void *sfx = ply->sfx;
    fn_80403A68(ply, frm, &cnv);
    fn_803CFB24(sfx, &cnv, a, work, b, c, d, e);
    fn_803D101C(sfx, func);
    fn_803CFF44(sfx, &cnv, work);
}

void fn_804035A8(MwPly *ply, MwsfsfxFrm *frm, Sint32 a, void *func) {
    fn_80403520(ply, frm, a, func, 0, 0, frm->f0C, frm->f10);
}

/* Takes the CRI tags out of the additional-information SJ. */
void fn_804035D8(MwPly *ply) {
    MwsfsfxCk in;
    MwsfsfxCk found;
    MwsfsfxCk ck;
    MwObj *sj = ply->addInfSj;
    Sint32 n = sj->vtbl->query(sj, 1);
    if (n == 0) {
        ply->f198 = NULL;
        ply->f19C = 0;
        ply->f194 = 1;
        return;
    }
    in.data = ply->f180;
    in.size = n;
    if (fn_803CACD0(&in, "CRITAGS", "CRITAGE", &found) == NULL) {
        ply->f198 = NULL;
        ply->f19C = 0;
        ply->f194 = 1;
        return;
    }
    if (ply->f188 != NULL) {
        memcpy(ply->f188, found.data, found.size);
        ply->f198 = ply->f188;
        ply->f19C = found.size;
        ply->f194 = 1;
        sj->vtbl->getChunk(sj, 1, 0x7FFFFFFF, &ck);
        sj->vtbl->putChunk(sj, 0, &ck);
        sj->vtbl->reset(sj);
        return;
    }
    ply->f198 = found.data;
    ply->f19C = found.size;
    ply->f194 = 1;
    if (mwsfsfx_IsStopped(ply) == 1) {
        return;
    }
    if (ply->addInfSj == NULL) {
        return;
    }
    fn_803FE5C4(ply->sfd, 2, 0, 0);
}

/* Hands the SFX information between the "SFXINFS" and "SFXINFE" tags to SFX. */
void fn_80403764(MwPly *ply) {
    void *sfx;
    MwsfsfxCk found;
    MwsfsfxCk in;
    if (ply->addInfSj == NULL) {
        return;
    }
    fn_804035D8(ply);
    sfx = ply->sfx;
    if (ply->f198 == NULL) {
        fn_803CFA6C(sfx, NULL, 0);
        return;
    }
    in.data = ply->f198;
    in.size = ply->f19C;
    if (fn_803CACD0(&in, "SFXINFS", "SFXINFE", &found) == NULL) {
        fn_803CFA6C(sfx, NULL, 0);
        return;
    }
    fn_803CFA6C(sfx, found.data, found.size);
}

void fn_8040381C(MwPly *ply) {
    MwObj *sj = ply->addInfSj;
    if (sj != NULL) {
        sj->vtbl->reset(sj);
    }
}

void fn_80403854(MwPly *ply) {
    ply->f194 = 0;
    ply->f198 = NULL;
    ply->f19C = 0;
    ply->f190 = -1;
}

Sint32 fn_80403870(MwPly *ply) {
    if (mwsfsfx_IsStopped(ply) == 1) {
        return 0;
    }
    if (ply->addInfSj == NULL) {
        return 0;
    }
    if (fn_803FE5C4(ply->sfd, 2, (Sint32)ply->addInfSj, 0) != 0) {
        return -1;
    }
    return 0;
}

void fn_804038DC(MwPly *ply) {
    MwObj *sj = ply->addInfSj;
    if (sj != NULL) {
        sj->vtbl->destroy(sj);
    }
}

void *fn_80403914(MwPly *ply) {
    void *sj;
    if (mwsfsfx_IsCompoOk(ply->cprm.compo) != 1) {
        return NULL;
    }
    sj = fn_803CA96C(ply->f180, ply->f184, 0);
    if (sj == NULL) {
        fn_804030F8("E201211 mwPlyCreate: can't create AddInfSJ");
        MWSFCRE_DestroySfd(ply);
        return NULL;
    }
    return sj;
}

Sint32 fn_804039A0(MwsfdCrePrm *cprm) {
    return mwsfsfx_IsCompoOk(cprm->compo);
}

static void mwPlyFxGetOutZoffset(void) {
    fn_804030F8("E2011921: mwPlyFxGetOutZoffset: handle is invalid.");
}

static void mwPlyFxSetOutZoffset(void) {
    fn_804030F8("E2011920: mwPlyFxSetOutZoffset: handle is invalid.");
}

static void mwPlyFxGetOutZscale(void) {
    fn_804030F8("E2011919: mwPlyFxGetOutZscale: handle is invalid.");
}

static void mwPlyFxSetOutZscale(void) {
    fn_804030F8("E2011918: mwPlyFxSetOutZscale: handle is invalid.");
}

void MWSFSFX_SetOutBufSize(MwPly *ply, Sint32 pitch, Sint32 height) {
    void *sfx;
    if (fn_80407724(ply) != 1) {
        fn_804030F8("E306091: MWSFSFX_SetOutBufSize: handle is invalid.");
        return;
    }
    sfx = ply->sfx;
    fn_803CFB10(sfx, pitch, height);
    fn_803CFB08(sfx, 0);
}

static void mwPlyFxGetOutBufPitchHeight(void) {
    fn_804030F8("E307092: mwPlyFxGetOutBufPitchHeight: handle is invalid.");
}

static void mwPlyFxSetCompoMode(void) {
    fn_804030F8("E201214: mwPlyFxSetCompoMode: handle is invalid.");
    fn_804030F8("E204011: mwPlyFxSetCompoMode: COMPO_Z needs setting in MWPLY Creation.");
    fn_804030F8("E204012: mwPlyFxSetCompoMode: COMPO_AUTO needs setting in MWPLY Creation.");
}

void fn_80403A44(MwPly *ply, Sint32 mode) {
    fn_803CFB1C(ply->sfx, mode);
}

static void mwPlyFxCnvFrmZ32(void) {
    fn_804030F8("E2011913: mwPlyFxCnvFrmZ32: handle is invalid.");
    fn_804030F8("E2011914: mwPlyFxCnvFrmZ32: getfrm is failed.");
}

static void mwPlyFxCnvFrmZ16(void) {
    fn_804030F8("E2011911: mwPlyFxCnvFrmZ16: handle is invalid.");
    fn_804030F8("E2011912: mwPlyFxCnvFrmZ16: getfrm is failed.");
}

/* Stand-ins for the conversions fn_80403A68 has expanded (their messages run the other way). */
static void mwsfsfx_ConvChromaPos(void) {
    fn_804030F8("E301274 : chromapos is invalid.");
}

static void mwsfsfx_ConvChromaFmt(void) {
    fn_804030F8("E301273 : chroma_format is invalid.");
}

static void mwsfsfx_ConvPicStruct(void) {
    fn_804030F8("E301272 : picture_structure is invalid.");
}

static void mwsfsfx_ConvBufFmt(void) {
    fn_804030F8("E201184 : MwsfdBufFmt value is invalid.");
}

/* Fills the SFX conversion information from a frame (opt_propagation off: see the header). */
#pragma opt_propagation off
void fn_80403A68(MwPly *ply, MwsfsfxFrm *frm, MwsfsfxCnv *cnv) {
    Sint32 pitch;
    Sint32 v;
    Sint32 f0C;
    Sint32 f10;
    Sint32 half;
    Sint32 pl[6];
    Sint32 b;
    Sint32 a;
    switch (frm->bufFmt) {
    case 1:
        v = 1;
        break;
    case 2:
        v = 2;
        break;
    case 3:
        v = 3;
        break;
    default:
        fn_804030F8("E201184 : MwsfdBufFmt value is invalid.");
        v = 3;
        break;
    }
    cnv->bufFmt = v;
    f0C = frm->f0C;
    f10 = frm->f10;
    cnv->f44 = f0C;
    cnv->f48 = f10;
    if (frm->bufFmt != 3) {
        cnv->f04 = (Sint32)frm->f00;
        cnv->f08 = f0C;
        cnv->f0C = f10;
    } else {
        fn_80402A98(frm->f00, f0C, f10, pl);
        pitch = pl[3];
        mwsfsfx_SetPlane(&cnv->f04, pl[0], pitch, f10);
        {
            Sint32 a2;
            Sint32 p2;
            a2 = pl[1];
            p2 = pl[4];
            mwsfsfx_SetPlane(&cnv->f14, a2, p2, f10 / 2);
        }
        mwsfsfx_SetPlane(&cnv->f24, pl[2], pl[5], f10 / 2);
    }
    cnv->f4C = frm->f34;
    fn_803CFA3C(ply->sfx, &a, &b);
    cnv->f50 = a;
    cnv->f54 = b;
    cnv->f58 = 0;
    cnv->f5C = 0;
    v = 3;
    switch (ply->f088) {
    case 1:
        v = 1;
        break;
    case 2:
        v = 2;
        break;
    case 3:
        v = 3;
        break;
    default:
        fn_804030F8("E301272 : picture_structure is invalid.");
        break;
    }
    cnv->pstruct = v;
    v = 1;
    switch (ply->f08C) {
    case 1:
        v = 1;
        break;
    case 2:
        v = 2;
        break;
    case 3:
        v = 3;
        break;
    default:
        fn_804030F8("E301273 : chroma_format is invalid.");
        break;
    }
    cnv->cfmt = v;
    v = 1;
    cnv->f68 = ply->f090;
    cnv->f6C = ply->f094;
    cnv->f70 = ply->f098;
    switch (ply->f09C) {
    case 0:
        v = 0;
        break;
    case 1:
        v = 1;
        break;
    default:
        fn_804030F8("E301274 : chromapos is invalid.");
        break;
    }
    cnv->cpos74 = v;
    v = 1;
    switch (ply->f0A0) {
    case 0:
        v = 0;
        break;
    case 1:
        v = 1;
        break;
    default:
        fn_804030F8("E301274 : chromapos is invalid.");
        break;
    }
    cnv->cpos78 = v;
    cnv->tag = frm->tag;
    cnv->tagSize = frm->tagSize;
    v = mwsfsfx_GopTop(ply, frm->no) == 1;
    if (frm->tag != NULL) {
        if (fn_803CF88C(frm->tag, frm->tagSize) == 1) {
            v = 1;
        } else {
            v = 0;
        }
    }
    cnv->f90 = v;
    cnv->f94 = mwsfsfx_PicType(ply, frm->no);
    if (ply->f04C == 0) {
        v = mwsfsfx_PicType(ply, frm->no);
        if (v != -1) {
            ply->f050 = v;
        } else {
            ply->f050 = 0x11;
        }
    }
    fn_803CFB1C(ply->sfx, ply->f050);
}
#pragma opt_propagation reset

Sint32 fn_80403E04(void *a, void *b, void *c, void *d) {
    return fn_803D1098(a, b, c, d);
}

Sint32 fn_80403E24(void *a, void *b, void *c, void *d) {
    return fn_803D10F8(a, b, c, d);
}

Sint32 fn_80403E44(void) {
    return 0x301F;
}

Sint32 fn_80403E4C(void *a, void *b, void *c, void *d) {
    return fn_803D1384(a, b, c, d);
}

void fn_80403E6C(void *obj, const char *msg) {
    fn_804030F8(msg);
}

void fn_80403E94(void) {
    fn_803D13D4();
    fn_803D1370(fn_80403E6C, NULL);
}
