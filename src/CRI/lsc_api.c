/* CRI LSC: the loading stream controller's API (0x803C7F90..0x803C8958, wave 45, share c2).
 * LSC queues up to sixteen files and streams them one after another into a stream joint through
 * one ADX stream handle. This file is the API side: the error report and its callback, the lock,
 * the parameter setters and getters, stop/start/reset, the queueing of a file, and LSC_Create
 * (named by its error messages). Its messages are the "E20050128xx" ones (0x80516CC0..); the
 * banner "LSC/GC Ver.2.22" that follows them, after 5 bytes of padding, opens the second file
 * (CRI/lsc.c, the server). Retail keeps the messages of the API functions the game does not link
 * (821, 811 to 818, 808); the unused functions below hold them in place.
 * C, built with cflags_cri_adx. Retail calls the two lock wrappers (fn_803C8084, fn_803C80A4) out
 * of line everywhere, so they are defined under "#pragma auto_inline off" (wave 46, which also wrote
 * LSC_Create's stream-clearing loop out in place, with its counter declared there). */
#include "CRI/c2.h"

typedef struct __va_list_struct {
    char gpr;
    char fpr;
    char reserved[2];
    char *input_arg_area;
    char *reg_save_area;
} va_list[1];
#define va_start(ap, fmt) ((void)fmt, __builtin_va_info(&ap))
#define va_end(ap) ((void)0)
int vsprintf(char *dst, const char *fmt, va_list args);

void fn_803C8D94(void *state); /* SJ: unlock */
void fn_803C8DE0(void *state); /* SJ: lock */
void fn_803C0018(void *stm); /* ADX stream: stop */
void LSC_ExecServer(Lsc *lsc);  /* the server, CRI/lsc.c */

typedef struct {
    s32 (*vtbl[16])();
} SjIf;
typedef struct {
    SjIf *vtbl;
} Sj;

LscErrFunc lbl_805B6498 = 0;
void *lbl_805B649C = 0;
char lbl_805B64A0[0x100];
struct {
    void (*func)(void *a, void *b);
    void *a;
    void *b;
} lbl_805B65A0;

extern s32 lbl_805B65B0;
extern Lsc lbl_805B65B4[32];

void fn_803C7F90(const char *fmt, ...) {
    va_list args;

    va_start(args, fmt);
    vsprintf(lbl_805B64A0, fmt, args);
    va_end(args);
    if (lbl_805B6498 != NULL) {
        lbl_805B6498(lbl_805B649C, lbl_805B64A0);
    }
}

void fn_803C8050(LscErrFunc func, void *obj) {
    if (func == NULL) {
        lbl_805B6498 = NULL;
        lbl_805B649C = NULL;
    } else {
        lbl_805B6498 = func;
        lbl_805B649C = obj;
    }
}

#pragma auto_inline off
void fn_803C8084(void *state) {
    fn_803C8D94(state);
}

void fn_803C80A4(void *state) {
    fn_803C8DE0(state);
}
#pragma auto_inline reset

void fn_803C80C4(Lsc *lsc, s32 flag) {
    if (lsc == NULL) {
        fn_803C7F90("E2005012822: Illigal parameter lsc=NULL\n");
        return;
    }
    lsc->cbflag = flag;
}

void unused_lsc_821(void) {
    fn_803C7F90("E2005012821: Illigal parameter lsc=NULL\n");
}

void fn_803C8100(void) {
    if (lbl_805B65A0.func != NULL) {
        lbl_805B65A0.func(lbl_805B65A0.a, lbl_805B65A0.b);
    }
}

void fn_803C8140(Lsc *lsc, s32 minval) {
    if (lsc == NULL) {
        fn_803C7F90("E2005012819: Illigal parameter lsc=NULL\n");
        return;
    }
    if (minval < 0 || minval > lsc->bufsize) {
        fn_803C7F90("E2005012820: Illigal parameter min_val=%d\n");
        return;
    }
    lsc->minval = minval;
}

void unused_lsc_811_818(s32 id) {
    fn_803C7F90("E2005012817: Illigal parameter lsc=NULL\n");
    fn_803C7F90("E2005012818: Can not find stream ID =%d\n", id);
    fn_803C7F90("E2005012815: Illigal parameter lsc=NULL\n");
    fn_803C7F90("E2005012816: Can not find stream ID =%d\n", id);
    fn_803C7F90("E2005012813: Illigal parameter lsc=NULL\n");
    fn_803C7F90("E2005012814: Can not find stream ID =%d\n", id);
    fn_803C7F90("E2005012811: Illigal parameter lsc=NULL\n");
    fn_803C7F90("E2005012812: Illigal parameter no=%d\n", id);
}

s32 fn_803C81A4(Lsc *lsc) {
    if (lsc == NULL) {
        fn_803C7F90("E2005012810: Illigal parameter lsc=NULL\n");
        return -1;
    }
    return lsc->nstm;
}

s32 fn_803C81E4(Lsc *lsc) {
    if (lsc == NULL) {
        fn_803C7F90("E2005012809: Illigal parameter lsc=NULL\n");
        return -1;
    }
    return lsc->stat;
}

void fn_803C8228(void) {
    u8 state[8];
    s32 i;

    fn_803C80A4(state);
    for (i = 0; i < 32; i++) {
        if (lbl_805B65B4[i].used == 1) {
            LSC_ExecServer(&lbl_805B65B4[i]);
        }
    }
    fn_803C8084(state);
}

void unused_lsc_808(void) {
    fn_803C7F90("E2005012808: Illigal parameter lsc=NULL\n");
}

static inline void lsc_ResetQueue(Lsc *lsc) {
    if (lsc == NULL) {
        fn_803C7F90("E2005012805: Illigal parameter lsc=NULL\n");
        return;
    }
    if (!lsc->stat) {
        lsc->widx = 0;
        lsc->ridx = 0;
        lsc->nstm = 0;
    }
}

void fn_803C8294(Lsc *lsc) {
    if (lsc == NULL) {
        fn_803C7F90("E2005012807: Illigal parameter lsc=NULL\n");
        return;
    }
    if (!lsc->stat) {
        return;
    }
    lsc->stat = 0;
    if (lsc->stm != NULL && lsc->reading == 1) {
        fn_803C0018(lsc->stm);
        lsc->reading = 0;
    }
    lsc->x2C = 0;
    lsc_ResetQueue(lsc);
    lsc->x34 = 0;
}

void fn_803C8350(Lsc *lsc) {
    u8 state[8];

    if (lsc == NULL) {
        fn_803C7F90("E2005012806: Illigal parameter lsc=NULL\n");
        return;
    }
    fn_803C80A4(state);
    if (lsc->stat) {
        fn_803C8294(lsc);
    }
    if (lsc->nstm > 0) {
        lsc->stat = 2;
    } else {
        lsc->stat = 1;
    }
    fn_803C8084(state);
}

void fn_803C8464(Lsc *lsc) {
    lsc_ResetQueue(lsc);
}

s32 fn_803C84B8(Lsc *lsc, char *fname, s32 ofs, s32 x10, s32 x14) {
    LscStm *stm;
    s32 prev;
    s32 id;
    u32 len;
    u32 i;

    if (lsc == NULL) {
        fn_803C7F90("E2005012803: Illigal parameter lsc=NULL\n");
        return -1;
    }
    if (lsc->nstm >= 16) {
        return -1;
    }
    if (fname == NULL) {
        fn_803C7F90("E2005012804: Illigal parameter fname=%s\n", fname);
        return -1;
    }
    prev = lsc->stms[(lsc->widx + 15) % 16].id;
    stm = &lsc->stms[lsc->widx];
    if (prev == 0x7FFFFFFF) {
        id = 0;
    } else {
        id = prev + 1;
    }
    stm->id = id;
    stm->fname = fname;
    len = strlen(fname);
    stm->sum = 0;
    for (i = 0; i < len; i++) {
        stm->sum += (u8)fname[i];
    }
    stm->x10 = x10;
    stm->x14 = x14;
    stm->ofs = ofs;
    stm->stat = 0;
    stm->nread = 0;
    lsc->nstm++;
    lsc->widx = (lsc->widx + 1) % 16;
    if (lsc->stat == 1) {
        lsc->stat = 2;
    }
    return id;
}

void fn_803C86EC(Lsc *lsc, void *stm) {
    lsc->stm = stm;
}

void fn_803C86F4(Lsc *lsc) {
    if (lsc != NULL) {
        fn_803C8294(lsc);
        lsc->used = 0;
        memset(lsc, 0, sizeof(Lsc));
    }
}

#define LSC_STM_STAT_WAIT 0

static inline Lsc *lsc_Alloc(void) {
    Lsc *lsc;
    s32 i;

    lsc = NULL;
    for (i = 0; i < 32; i++) {
        if (!lbl_805B65B4[i].used) {
            lsc = &lbl_805B65B4[i];
            break;
        }
    }
    return lsc;
}

Lsc *LSC_Create(Sj *sj) {
    u8 state[8];
    Lsc *lsc;
    s32 i;

    if (sj == NULL) {
        fn_803C7F90("E2005012801: Illigal parameter=sj (LSC_Create)\n");
        return NULL;
    }
    fn_803C80A4(state);
    lsc = lsc_Alloc();
    if (lsc == NULL) {
        fn_803C7F90("E2005012802: Not enough instance (LSC_Create)\n");
    } else {
        lsc->sj = sj;
        lsc->stat = 0;
        lsc->bufsize = sj->vtbl->vtbl[9](sj, 0) + sj->vtbl->vtbl[9](sj, 1);
        lsc->minval = (lsc->bufsize * 8) / 10;
        for (i = 0; i < 16; i++) {
            lsc->stms[i].stat = 0;
        }
        lsc->used = 1;
    }
    fn_803C8084(state);
    return lsc;
}
