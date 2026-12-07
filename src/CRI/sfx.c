/* CRI SFX/GC Ver.2.29: the Sofdec frame converter's handles (sfx_InitHn, SfxZHn, SfxAHn in its
 * messages), 0x803D0FE8..0x803D1460 (15 functions), .rodata 0x80517FB8..0x80518058, .bss
 * 0x805C3DF0..0x805C42E8. The setters at 0x803D0FE8..0x803D101C are called from the MWSFD layer;
 * the file ends with the finish (0x803D1384) and the init (0x803D13D4), which start and stop
 * sfxa.c, sfxz.c, sfxsud.c and CFT.
 *
 * Written from the retail code; the messages name only sfx_InitHn, which is expanded into the
 * create, so the functions keep their fn_ names. C, built with cflags_cri_adx (functions in
 * definition order). The work-size test is a static inline returning 1 or 0 through an if (retail
 * materialises the comparison and tests it against 1); the init counter is zero-initialised so
 * that it comes first in .bss, ahead of the state word, the pool and the version pointer. */
#include "CRI/c3.h"

typedef struct SfxPool {
    int count;              /* 0x000 */
    int max;                /* 0x004 */
    SfxErrFunc err_func;    /* 0x008 */
    void *err_obj;          /* 0x00C */
    int err_count;          /* 0x010 */
    int flag;               /* 0x014 */
    SfxHn hn[8];            /* 0x018 */
    char pad_4D8[0x10];     /* 0x4D8 */
} SfxPool;

void *fn_803D2710(void);            /* sfxz.c: create */
void fn_803D26EC(void *zhn);        /* sfxz.c: destroy */
void fn_803D2790(void);             /* sfxz.c: finish */
void fn_803D2794(void);             /* sfxz.c: init */
SfxAHn *fn_803D1568(void);          /* sfxa.c: create */
void fn_803D1544(SfxAHn *ahn);      /* sfxa.c: destroy */
void fn_803D15F8(void);             /* sfxa.c: finish */
void fn_803D15FC(void);             /* sfxa.c: init */
void fn_803D27DC(void);             /* sfxsud.c: finish */
void fn_803D27FC(void);             /* sfxsud.c: init */
void fn_8040AB94(void);             /* cft.c: finish */
void fn_8040AB98(void);             /* cft.c: init */

// lbl_80517FB8: sfx build
static const char lbl_80517FB8[] = "\nCRI SFX/GC Ver.2.29 Build:Feb 28 2005 19:36:34\n";

// lbl_805C3DF0: sfx init count
static int lbl_805C3DF0 = 0;
// lbl_805C3DF4: sfx state
static int lbl_805C3DF4;
// lbl_805C3DF8: sfx pool
static SfxPool lbl_805C3DF8;
// lbl_805C42E0: sfx version
static const char *lbl_805C42E0;

void fn_803D0FE8(SfxHn *hn, SfxTblFunc func) {
    hn->tbl_func = func;
}

void fn_803D0FF0(SfxHn *hn, SfxAlphaFunc func) {
    hn->ahn->func1 = func;
}

void fn_803D0FFC(SfxHn *hn, SfxAlphaFunc func) {
    hn->ahn->func0 = func;
}

void fn_803D1008(SfxHn *hn, SfxAlphaTermFunc func) {
    hn->ahn->term = func;
}

void fn_803D1014(SfxHn *hn, SfxCnvFunc func) {
    hn->alpha_func = func;
}

void fn_803D101C(SfxHn *hn, SfxCnvFunc func) {
    hn->cnv_func = func;
}

int fn_803D1024(SfxFrm *frm, const char *tag) {
    return 0x11;
}

int fn_803D102C(void) {
    return lbl_805C3DF4;
}

int fn_803D103C(void) {
    return lbl_805C3DF8.flag;
}

/* Error. */
void fn_803D104C(SfxHn *hn, void *frm, const char *msg) {
    SfxErrFunc func = lbl_805C3DF8.err_func;
    void *obj = lbl_805C3DF8.err_obj;
    lbl_805C3DF8.err_count++;
    if (func != 0) {
        func(obj, msg);
    }
}

/* Destroy. */
void fn_803D1098(SfxHn *hn) {
    void *zhn;
    SfxAHn *ahn;
    if (hn == 0) {
        return;
    }
    zhn = hn->zhn;
    ahn = hn->ahn;
    hn->used = 0;
    fn_803D26EC(zhn);
    fn_803D1544(ahn);
    lbl_805C3DF8.count--;
}

static inline SfxHn *sfx_search_free(void) {
    SfxHn *hn = lbl_805C3DF8.hn;
    int i;
    for (i = 0; i < lbl_805C3DF8.max; i++, hn++) {
        if (hn->used == 0) {
            return hn;
        }
    }
    return 0;
}

static inline int sfx_ChkWorkSize(int wsize) {
    if (wsize >= 0x301F) {
        return 1;
    }
    return 0;
}

static inline void sfx_InitHn(SfxHn *hn, void *work, int wsize) {
    memset(hn, 0, sizeof(SfxHn));
    hn->compo = 0;
    hn->out_width = 0;
    hn->out_height = 0;
    hn->field_28 = 1;
    hn->field_2C = 0;
    hn->tbl_mode = 0;
    hn->tbl0 = (unsigned char *)(((unsigned int)work + 0x1F) & ~0x1F);
    hn->tbl1 = hn->tbl0 + 0x400;
    hn->tbl2 = hn->tbl1 + 0x400;
    hn->tbl3 = hn->tbl2 + 0x400;
    hn->work = work;
    hn->wsize = wsize;
    hn->updown = -1;
    hn->flip = 0;
    hn->used = 1;
}

/* Create. */
SfxHn *fn_803D10F8(void *work, int wsize) {
    SfxHn *hn = sfx_search_free();
    void *zhn;
    SfxAHn *ahn;
    if (hn == 0) {
        return hn;
    }
    if (sfx_ChkWorkSize(wsize) != 1) {
        fn_803D104C(0, 0, "E201194: sfx_InitHn: work size is short.");
        return 0;
    }
    sfx_InitHn(hn, work, wsize);
    zhn = fn_803D2710();
    if (zhn == 0) {
        fn_803D104C(0, 0, "E201281: SfxZHn: can't create.");
        fn_803D1098(hn);
        return 0;
    }
    hn->zhn = zhn;
    ahn = fn_803D1568();
    if (ahn == 0) {
        fn_803D104C(0, 0, "E202011: SfxAHn: can't create.");
        fn_803D1098(hn);
        return 0;
    }
    hn->ahn = ahn;
    lbl_805C3DF8.count++;
    return hn;
}

void fn_803D1370(SfxErrFunc func, void *obj) {
    lbl_805C3DF8.err_func = func;
    lbl_805C3DF8.err_obj = obj;
}

/* Finish. */
void fn_803D1384(void) {
    if (lbl_805C3DF0 <= 0) {
        return;
    }
    fn_803D2790();
    fn_803D15F8();
    fn_803D27DC();
    fn_8040AB94();
    lbl_805C3DF0--;
}

/* Init. */
void fn_803D13D4(void) {
    if (lbl_805C3DF0 >= 1) {
        return;
    }
    lbl_805C42E0 = lbl_80517FB8;
    memset(&lbl_805C3DF8, 0, sizeof(lbl_805C3DF8));
    lbl_805C3DF8.max = 8;
    lbl_805C3DF8.flag = 1;
    fn_8040AB98();
    fn_803D27FC();
    fn_803D2794();
    fn_803D15FC();
    lbl_805C3DF4 = 0;
    lbl_805C3DF0++;
}
