/* Sofdec SFX frame conversion (sfxcnv_IsCnvUpHalf, sfxcnv_ExecCopyAlphaByCbFunc,
 * sfxcnv_MakeCftSrcBuf, sfxcnv_MakeTable, sfxcnv_ChkCompoByCbFunc, SFX_MakeTblZ32/Z16 in its
 * messages), 0x803CF97C..0x803D0FE8 (14 functions), .rodata 0x80517E08..0x80517FB8; no data or bss.
 * A separate unit from sfxz.c: both hold their own "COMPO" and "SFXINFE" strings. Wave 46 moved
 * the two tags at 0x80517DF8 to sfxtag.c (see there): the frame converter's pooled base is
 * 0x80517E08.
 *
 * Written from the retail code; functions take their names from the messages that sit in them
 * (sfxcnv_ExecCopyAlphaByCbFunc, sfxcnv_MakeCftSrcBuf); the others keep their fn_ names. The
 * messages of functions the game does not link ("cnvfrm work is short", SFX_MakeTblZ32/Z16) are
 * kept by uncalled stand-ins that the linker drops. C, built with cflags_cri_sf: retail calls even
 * the one-line getters defined before their callers, so the file has no automatic inlining; what
 * it expands are static inline functions.
 *
 * Levers that closed functions here: a field read through a cast (`((SfxHn *)hn)->out_width`)
 * keeps GC/2.7 from sharing the earlier load, as retail does in the output-pitch choice; the
 * table loops index with a `long` (with `int` GC/2.7 folds their entry tests away); the mode
 * check's switch needs the case labels 0, 0xB-0xD and 0x64 for retail's compare tree.
 *
 * NonMatching (13 of 14 functions match, data matches). fn_803CF97C matched (wave 47) with the
 * plane pointer moved as an integer, `(unsigned char *)((int)p->ptr + y * pitch + x)`.
 * fn_803CFF44 (4260 bytes) has retail's instructions and stack layout but the handle and the
 * destination trade saved registers (r29/r31) throughout: ~40 shapes (casts, wrapper inlines,
 * parameter orders of every expanded inline, pragmas, declaration orders) left it so. Wave 47's
 * allocator trace: all three parameters are set aside; the destination (214 neighbours) is pushed
 * last and coloured first, where retail colours the handle first. Untyped parameters cast into
 * locals (every subset and order) and untyped handle/destination parameters of the expanded
 * inlines did not change that.
 * Wave 54 (C6): hn and frm have the same neighbour set (12 physical registers, the same 11
 * coalesced call-result and callback copies) and dst those plus the five callbacks after which hn
 * is dead, so passes by degree can never push dst before hn nor hn after frm with the parameters'
 * own indices; retail's order (dst, frm, hn pushed) fits all three stuck at the end and taken by the
 * spill rule, which needs about five more neighbours on each. Identity inlines round the seven call
 * results add none (the results are already kept copies); writing the inline's hn parameter
 * splits it into its own nodes (151 -> 184 rows) (probes/CRI_sfxcnv_W54c6a..c.py).
 * Wave 57 (C4): colouring simulations (tools/colsim.py) on the traced graph give retail's three
 * parameters once hn and frm (or all three) share five more never-pushed (coalesced) neighbours;
 * three temporaries are then still one register off (v36, v78, v80), v80 fixed by numbering it
 * above v36. No source adds them: copies of dst or of the call results are propagated or forward
 * substituted (no new nodes, 151 rows), locals for the sizes, the source and the parameter block
 * add plain neighbours (151-204 rows, still swapped), and opt_propagation off (157 rows),
 * opt_dead_assignments off (151), opt_lifetimes off (265) and opt_common_subs off (458) keep the
 * swap (probes/CRI_sfxcnv_W57c4a..e.py).
 * Wave 58 (C4): 151 -> 122 rows, the r29/r31 swap alone. The up-down decision written in
 * ExecCnvByCbFunc itself and the 0x41/0x51/0x61 table mode as an inline's result
 * (sfxcnv_GetTblMode) give the other saved registers (up-down results r28, mode r27, table checks
 * r27/r26): an expanded inline's locals are numbered by inlining depth (docs/research-notes.md).
 * For the swap, a copy that survives (a result defined on two paths, one of them an inline's
 * result) is coalesced into its source and becomes a never-pushed neighbour: the up-down cases
 * written as an inline of the mode (else branch: ret = inline(hn, frm, fn_803CFA34(hn))) put hn
 * in r31 but swap frm and dst and move the up-down results to r27 (the surviving node is the
 * inline's, a depth further down); once the parameters are stuck the spill rule uses real costs
 * (hn 155, frm 71, dst 87). No change: locals for the table makers' arguments, call results in
 * locals or casts (substituted or propagated), copies of the inline's dst, the report moved after
 * the switch (171 rows), the frame height through an inline or ?: (merges its two stores)
 * (probes/CRI_sfxcnv_W58c4a..k.py). */
#include "CRI/c3.h"

extern const char sfx_tag_sfxz[];    /* sfxtag.c */
extern const char sfx_tag_sfxinfe[]; /* sfxtag.c */

typedef struct SfxRange {
    char *data;
    int len;
} SfxRange;

char *fn_803CACD0(SfxRange *mem, const char *tag, const char *stop, SfxRange *found);
int fn_803CF8DC(char *header, int size);           /* sud.c: the 'D' flag */
void fn_803D2614(void *zhn, int lo, int hi);       /* sfxz.c */
void fn_803D1ACC(void *zhn, int alpha, void *tbl); /* sfxz.c */




/* Moves the frame's planes to (x, y), rounded down to even. */
static inline void sfxcnv_MovePlane(SfxPlane *p, int x, int y) {
    int pitch = p->pitch;
    int h = p->height;
    p->ptr = (unsigned char *)((int)p->ptr + y * pitch + x);
    p->height = h - y;
}

void fn_803CF97C(SfxFrm *frm, int x, int y) {
    y = (y / 2) * 2;
    x = (x / 2) * 2;
    sfxcnv_MovePlane(&frm->plane[0], x, y);
    sfxcnv_MovePlane(&frm->plane[1], x / 2, y / 2);
    sfxcnv_MovePlane(&frm->plane[2], x / 2, y / 2);
}

int fn_803CFA24(SfxHn *hn) {
    return hn->flip;
}

int fn_803CFA2C(SfxHn *hn) {
    return hn->field_5C;
}

int fn_803CFA34(SfxHn *hn) {
    return hn->updown;
}

void fn_803CFA3C(SfxHn *hn, int *lo, int *hi) {
    if (hn->zinf_set != 1) {
        *lo = 0;
        *hi = 0;
        return;
    }
    *lo = hn->zinf_lo;
    *hi = hn->zinf_hi;
}

void fn_803CFA6C(SfxHn *hn, char *data, int len) {
    SfxRange mem;
    SfxRange found;
    void *zhn = hn->zhn;
    hn->zinf_lo = (int)data;
    hn->zinf_hi = len;
    mem.data = data;
    mem.len = len;
    if (fn_803CACD0(&mem, sfx_tag_sfxz, sfx_tag_sfxinfe, &found) == 0) {
        fn_803D2614(zhn, 0, 0);
    } else {
        fn_803D2614(zhn, (int)found.data, found.len);
    }
    hn->zinf_set = 1;
}

void fn_803CFB08(SfxHn *hn, int flag) {
    hn->out_flag = flag;
}

void fn_803CFB10(SfxHn *hn, int width, int height) {
    hn->out_width = width;
    hn->out_height = height;
}

void fn_803CFB1C(SfxHn *hn, int compo) {
    hn->compo = compo;
}

/* Stand-in: the game does not link the function that reported this message; it keeps the message
 * in its place in the pool. */
void sfxcnv_StandIn0(SfxHn *hn) {
    fn_803D104C(hn, 0, "E5022301: cnvfrm work is short.");
}

static inline int sfxcnv_IsCnvUpHalf(SfxHn *hn) {
    switch (hn->compo) {
    case 0x11:
    case 0x31:
    case 0x41:
    case 0x51:
    case 0x61:
    case 0x71:
    case 0xF1:
    case 0x111:
    case 0x1001:
        return 0;
    case 0x21:
    case 0x101:
        return 1;
    default:
        fn_803D104C(0, 0, "E201312: sfxcnv_IsCnvUpHalf : compo is invalid.");
        return 0;
    }
}

static inline int sfxcnv_GetPitch(SfxHn *hn, SfxFrm *frm) {
    if (hn->out_width == 0) {
        return frm->width;
    }
    if (hn->out_flag == 0 && hn->bpp != 0) {
        return hn->out_width / hn->bpp;
    }
    return ((SfxHn *)hn)->out_width;
}

void fn_803CFB24(SfxHn *hn, SfxFrm *frm, unsigned char *ptr, CftBuf *dst, int x, int y, int width,
                 int height) {
    frm->width = width;
    frm->height = height;
    fn_803CF97C(frm, x, y);
    dst->plane[0].ptr = ptr;
    dst->plane[0].width = frm->width;
    if (sfxcnv_IsCnvUpHalf(hn) == 1) {
        dst->plane[0].height = frm->height / 2;
    } else {
        dst->plane[0].height = frm->height;
    }
    dst->plane[0].pitch = sfxcnv_GetPitch(hn, frm);
    dst->type = 1;
}

void fn_803CFCB0(SfxHn *hn, int bpp) {
    hn->bpp = bpp;
}

void sfxcnv_MakeCftSrcBuf(SfxHn *hn, SfxFrm *frm, CftBuf *src);

void sfxcnv_ExecCopyAlphaByCbFunc(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {
    CftBuf src;
    CftBuf prm;
    CftPrm tbl;
    int half;
    sfxcnv_MakeCftSrcBuf(hn, frm, &src);
    switch (frm->fmt) {
    case 3:
        half = (src.plane[0].pitch * src.plane[0].height) / 2;
        src.plane[0].ptr += half;
        half /= 2;
        src.plane[1].ptr += half;
        src.plane[2].ptr += half;
        prm.plane[0].ptr = dst->plane[0].ptr;
        prm.plane[0].width = dst->plane[0].width;
        prm.plane[0].height = dst->plane[0].height;
        if (hn->out_width == 0) {
            prm.plane[0].pitch = src.plane[0].width * 4;
        } else if (hn->out_flag == 0 && hn->bpp != 0) {
            prm.plane[0].pitch = hn->out_width / hn->bpp;
        } else {
            prm.plane[0].pitch = ((SfxHn *)hn)->out_width;
        }
        break;
    case 1:
    case 2:
        break;
    default:
        fn_803D104C(hn, frm, "E4011801: sfxcnv_ExecCopyAlphaByCbFunc : frame format is invalid.");
        break;
    }
    if (fn_803D103C() == 1) {
        tbl.tbl = hn->tbl0;
    } else {
        tbl.tbl = 0;
    }
    if (hn->alpha_func != 0) {
        hn->alpha_func(&src, &prm, &tbl);
    }
}

void sfxcnv_MakeCftSrcBuf(SfxHn *hn, SfxFrm *frm, CftBuf *src) {
    switch (frm->fmt) {
    case 1:
        src->type = 1;
        src->plane[0].ptr = frm->plane[0].ptr;
        src->plane[0].width = frm->width;
        src->plane[0].height = frm->plane[0].height;
        src->plane[0].pitch = frm->plane[0].pitch;
        break;
    case 2:
        src->type = 1;
        src->plane[0].ptr = frm->plane[0].ptr;
        src->plane[0].width = frm->width;
        src->plane[0].height = frm->plane[0].height;
        src->plane[0].pitch = frm->plane[0].pitch;
        break;
    case 3:
        src->type = 3;
        src->plane[0].ptr = frm->plane[0].ptr;
        src->plane[0].width = frm->width;
        src->plane[0].height = frm->plane[0].height;
        src->plane[0].pitch = frm->plane[0].pitch;
        src->plane[1].ptr = frm->plane[1].ptr;
        src->plane[1].width = frm->width / 2;
        src->plane[1].height = frm->plane[1].height;
        src->plane[1].pitch = frm->plane[1].pitch;
        src->plane[2].ptr = frm->plane[2].ptr;
        src->plane[2].width = frm->width / 2;
        src->plane[2].height = frm->plane[2].height;
        src->plane[2].pitch = frm->plane[2].pitch;
        break;
    default:
        fn_803D104C(hn, frm, "E4111901: sfxcnv_MakeCftSrcBuf : frame format is invalid.");
        break;
    }
}

/* The up-down decision is written here, not in an inline of its own: its result is then this
 * expansion's local, numbered with the first depth of expanded locals, above mode and the table
 * checks' results (wave 58). */
static inline void sfxcnv_ExecCnvByCbFunc(SfxHn *hn, SfxFrm *frm, CftBuf *dst, int use_tbl) {
    CftBuf src;
    CftPrm prm;
    int ret;
    memset(&src, 0, sizeof(src));
    sfxcnv_MakeCftSrcBuf(hn, frm, &src);
    if (use_tbl) {
        prm.tbl = hn->tbl0;
    } else {
        prm.tbl = 0;
    }
    prm.work = hn->work;
    if (hn->out_height == 0) {
        prm.height = frm->height;
    } else {
        prm.height = hn->out_height;
    }
    if (fn_803D102C() == 1) {
        ret = 0;
    } else {
        switch (fn_803CFA34(hn)) {
        case -1:
            ret = 0;
            if (frm->sud != 0 && fn_803CF8DC(frm->sud, frm->sud_size) == 1 && fn_803CFA2C(hn) == 0) {
                ret = 1;
            }
            break;
        case 0:
            ret = 0;
            break;
        case 1:
            ret = 1;
            break;
        default:
            ret = 0;
            break;
        }
    }
    if (ret == 1) {
        prm.updown = 1;
    } else {
        prm.updown = 0;
    }
    if (fn_803CFA24(hn) == 1) {
        dst->plane[0].ptr += dst->plane[0].pitch * (dst->plane[0].height - 1);
        dst->plane[0].pitch = -dst->plane[0].pitch;
    }
    if (hn->cnv_func != 0) {
        hn->cnv_func(&src, dst, &prm);
    }
}

/* Whether the table for `mode` has to be made again. */
static inline int sfxcnv_IsNeedMakeTable(SfxHn *hn, int mode) {
    int ret = 1;
    if (hn->tbl_mode == 0x64) {
        ret = 0;
    } else if (hn->tbl_mode == mode) {
        switch (mode) {
        case 0:
        case 0xB:
        case 0xC:
        case 0xD:
        case 0x64:
            break;
        case 2:
            if (fn_803D1460(hn->ahn) != 1) {
                ret = 0;
            }
            break;
        case 1:
        case 4:
        case 5:
        case 0x15:
            ret = 0;
            break;
        }
    }
    return ret;
}

static inline void sfxcnv_MakeTable(SfxHn *hn, SfxFrm *frm, int mode) {
    unsigned char *tbl;
    long i;
    switch (mode) {
    case 0xB:
    case 0xD:
        fn_803D1ACC(hn->zhn, frm->alpha, hn->tbl0);
        break;
    case 2:
        fn_803D14F0(hn->ahn, frm->alpha, hn->tbl0);
        break;
    case 4:
        fn_803D14AC(hn->ahn, frm->alpha, hn->tbl0);
        break;
    case 5:
        fn_803D1468(hn->ahn, frm->alpha, hn->tbl0);
        break;
    case 0x15:
        {
            SfxTblFunc func = hn->tbl_func;
            unsigned char *arg = hn->tbl0;
            if (func != 0) {
                func(arg);
            }
        }
        break;
    case 1:
        tbl = hn->tbl0;
        for (i = 0; i <= 15; i++) {
            tbl[i] = 0;
        }
        for (i = 16; i <= 235; i++) {
            tbl[i] = (i - 16) * 1.164f;
        }
        for (i = 236; i <= 255; i++) {
            tbl[i] = 0xFF;
        }
        break;
    case 3:
    case 0x64:
    default:
        fn_803D104C(hn, frm, "E201311: sfxcnv_MakeTable : compo is not support.");
        break;
    }
}

static inline void sfxcnv_UpdateTable(SfxHn *hn, SfxFrm *frm, int mode) {
    if (sfxcnv_IsNeedMakeTable(hn, mode) == 1) {
        hn->tbl_mode = mode;
        sfxcnv_MakeTable(hn, frm, mode);
    }
}

static inline void sfxcnv_ExecCnvAlpha(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {
    sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 0);
    sfxcnv_ExecCopyAlphaByCbFunc(hn, frm, dst);
}

/* The table mode of the alpha compositions 0x41, 0x51 and 0x61: the handle's own, else the
 * frame's, else 5. An inline: its local is numbered among the first depth of expanded locals, after
 * the 0x31 case's up-down result and before the table checks', which gives retail's colours. */
static inline int sfxcnv_GetTblMode(SfxHn *hn, SfxFrm *frm) {
    int mode;
    if (hn->compo == 0x51) {
        mode = 4;
    } else if (hn->compo == 0x61) {
        mode = 5;
    } else if (frm->compo == 0x51) {
        mode = 4;
    } else if (frm->compo == 0x61) {
        mode = 5;
    } else {
        mode = 5;
    }
    return mode;
}

void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {
    int mode;
    int compo = hn->compo;
    if (compo == 0) {
        hn->compo = fn_803D1024(frm, "COMPO");
    }
    switch (compo) {
    case 0x11:
        if (frm->field_90 != 1) {
            sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 0);
            break;
        }
    case 0x1001:
        sfxcnv_UpdateTable(hn, frm, 0x15);
        sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 1);
        break;
    case 0x21:
        sfxcnv_UpdateTable(hn, frm, 1);
        sfxcnv_ExecCnvAlpha(hn, frm, dst);
        break;
    case 0x31:
        sfxcnv_UpdateTable(hn, frm, 2);
        sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 1);
        break;
    case 0x41:
    case 0x51:
    case 0x61:
        mode = sfxcnv_GetTblMode(hn, frm);
        sfxcnv_UpdateTable(hn, frm, mode);
        sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 1);
        break;
    case 0x101:
        sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 0);
        break;
    case 0x71:
    case 0xF1:
    case 0x111:
    default:
        fn_803D104C(hn, frm, "E4111902: sfxcnv_ChkCompoByCbFunc : compo is not support.");
        break;
    }
}

/* Stand-ins: the game does not link the Z table makers; their messages keep their place. */
void SFX_MakeTblZ32(SfxHn *hn) {
    fn_803D104C(hn, 0, "E202281: SFX_MakeTblZ32 : zclip is not set.");
}

void SFX_MakeTblZ16(SfxHn *hn) {
    fn_803D104C(hn, 0, "E202282: SFX_MakeTblZ16 : zclip is not set.");
}
