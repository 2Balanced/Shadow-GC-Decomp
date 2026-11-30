/* CRI SVM: the server manager (0x803CAF68..0x803CBD04, wave 45, share c2; the file starts in this
 * share and runs past its end at 0x803CB4A0, so it is finished here).
 * Its .rodata starts with the banner "SVM/GC Ver.1.58" (0x80517490) and its pointer; the messages
 * name SVM_ExecSvrFuncId, SVM_SetCbSvrId, SVM_DelCbSvr and SVM_SetCbSvr. MFCI's banner (0x80517690)
 * starts the next file. SVM keeps eight server types of six callbacks each and runs a type's
 * callbacks on request (the ADX threads of CRI/adx_gc.c drive types 2, 4, 5 and 6), the ID
 * callbacks, the user's lock and unlock callbacks around its own changes (with a check that the
 * lock type matches), a test-and-set, and the error callback with its message buffer.
 * The work variables are one pooled .bss group (0x805BFD60..0x805C00F8); an unused function at
 * the top fixes their order (GC/2.7 lays tentative definitions out in the order of first use).
 * Messages of functions the game does not link (SVM_ExecSvrFuncId's, and a " ") are held by unused
 * functions in their places.
 * C, built with cflags_cri_adx. */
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
char *fn_803ACABC(char *dst, const char *src, u32 n); /* copies at most n characters */

typedef struct {
    void (*func)(void *obj);
    void *obj;
} SvmCb;

typedef struct {
    void (*func)(void *obj, const char *msg);
    void *obj;
} SvmErrCb;

typedef struct {
    s32 (*func)(void *obj);
    void *obj;
    const char *name;
} SvmSvr;

static const char lbl_80517490[] = "\nSVM/GC Ver.1.58 Build:Feb 28 2005 15:48:25\n";
const char *const lbl_805174C0 = lbl_80517490;

volatile s32 lbl_805BFD60;           /* open count */
volatile s32 lbl_805BFD64;           /* lock depth */
volatile s32 lbl_805BFD68;           /* lock type */
u8 lbl_805BFD6C[0x20];
SvmCb lbl_805BFD8C;
SvmCb lbl_805BFD94;
s32 (*lbl_805BFD9C)(s32 *p); /* the user's test-and-set */
char lbl_805BFDA0[0x80];    /* the error message */
SvmErrCb lbl_805BFE20;
SvmCb lbl_805BFE28;         /* unlock */
SvmCb lbl_805BFE30;         /* lock */
SvmCb lbl_805BFE38[8];      /* the ID callbacks */
SvmSvr lbl_805BFE78[8][6];  /* the servers, per type */
s32 lbl_805C00B8[8];        /* a type's servers are running */
s32 lbl_805C00D8[8];        /* how often each type ran */

/* Never called, so the linker drops it: it names the work variables in retail's order. */
void unused_svm_order(void) {
    lbl_805BFD60 = 0;
    lbl_805BFD64 = 0;
    lbl_805BFD68 = 0;
    lbl_805BFD6C[0] = 0;
    lbl_805BFD8C.func = NULL;
    lbl_805BFD94.func = NULL;
    lbl_805BFD9C = NULL;
    lbl_805BFDA0[0] = 0;
    lbl_805BFE20.func = NULL;
    lbl_805BFE28.func = NULL;
    lbl_805BFE30.func = NULL;
    lbl_805BFE38[0].func = NULL;
    lbl_805BFE78[0][0].func = NULL;
    lbl_805C00B8[0] = 0;
    lbl_805C00D8[0] = 0;
}

void fn_803CBB34(const char *fmt, ...);

static inline void svm_Lock(s32 type) {
    if (lbl_805BFE30.func == NULL) {
        return;
    }
    lbl_805BFE30.func(lbl_805BFE30.obj);
    if (lbl_805BFD64 == 0) {
        lbl_805BFD68 = type;
    }
    lbl_805BFD64++;
}

static inline void svm_Unlock(s32 type) {
    if (lbl_805BFE28.func == NULL) {
        return;
    }
    lbl_805BFD64--;
    if (lbl_805BFD64 == 0) {
        if (lbl_805BFD68 != type) {
            fn_803CBB34("2103102:SVM:svm_unlock:lock type miss match.(type org=%d, type now=%d)",
                        lbl_805BFD68, type);
        }
        lbl_805BFD68 = 0;
    }
    lbl_805BFE28.func(lbl_805BFE28.obj);
}

static inline void svm_CallErr(const char *msg) {
    fn_803ACABC(lbl_805BFDA0, msg, 0x7F);
    if (lbl_805BFE20.func != NULL) {
        lbl_805BFE20.func(lbl_805BFE20.obj, lbl_805BFDA0);
    }
}

s32 fn_803CAF68(s32 *p) {
    s32 ret;
    s32 old;

    if (lbl_805BFD9C != NULL) {
        ret = lbl_805BFD9C(p);
    } else {
        svm_Lock(1);
        old = *p;
        *p = 1;
        ret = (old != 1);
        svm_Unlock(1);
    }
    return ret;
}

static inline void svm_Clear(void) {
    s32 i;
    s32 *cnt;

    memset(lbl_805C00B8, 0, sizeof(lbl_805C00B8));
    memset(&lbl_805BFE30, 0, sizeof(lbl_805BFE30));
    memset(&lbl_805BFE28, 0, sizeof(lbl_805BFE28));
    memset(&lbl_805BFD94, 0, sizeof(lbl_805BFD94));
    memset(&lbl_805BFD8C, 0, sizeof(lbl_805BFD8C));
    cnt = lbl_805C00D8;
    for (i = 0; i < 6; i++) {
        cnt[i] = 0;
    }
    lbl_805BFD9C = NULL;
}

void fn_803CB07C(void) {
    lbl_805BFD60--;
    if (lbl_805BFD60 == 0) {
        svm_Clear();
        memset(&lbl_805BFE20, 0, sizeof(lbl_805BFE20));
    }
}

void fn_803CB144(void) {
    if (lbl_805BFD60 == 0) {
        svm_Clear();
    }
    lbl_805BFD60++;
}

static inline s32 svm_ExecSvr(s32 type) {
    s32 i;
    s32 ret;
    SvmSvr *svr;
    s32 (*func)(void *obj);
    void *obj;

    ret = 0;
    for (i = 0; i < 6; i++) {
        svr = &lbl_805BFE78[type][i];
        func = svr->func;
        obj = svr->obj;
        if (func != NULL) {
            lbl_805C00B8[type] = 1;
            ret |= func(obj);
            lbl_805C00B8[type] = 0;
        }
    }
    lbl_805C00D8[type]++;
    return ret;
}

s32 fn_803CB1FC(void) {
    return svm_ExecSvr(6);
}

s32 fn_803CB28C(void) {
    return svm_ExecSvr(5);
}

s32 fn_803CB31C(void) {
    return svm_ExecSvr(4);
}

s32 fn_803CB3AC(void) {
    return svm_ExecSvr(2);
}

void fn_803CB43C(void (*func)(void *obj), void *obj) {
    lbl_805BFE28.func = func;
    lbl_805BFE28.obj = obj;
}

void fn_803CB44C(void (*func)(void *obj), void *obj) {
    lbl_805BFE30.func = func;
    lbl_805BFE30.obj = obj;
}

void fn_803CB45C(s32 id) {
    if (lbl_805BFE38[id].func != NULL) {
        lbl_805BFE38[id].func(lbl_805BFE38[id].obj);
    }
}

void fn_803CB4A0(s32 id, void (*func)(void *obj), void *obj) {
    svm_Lock(1);
    lbl_805BFE38[id].func = func;
    lbl_805BFE38[id].obj = obj;
    svm_Unlock(1);
}

s32 unused_svm_ExecSvrFuncId(s32 type, s32 id) {
    if (id < 0 || id >= 6) {
        svm_CallErr("1071301:SVM_ExecSvrFuncId:illegal id");
        return 0;
    }
    if (type < 0 || type >= 8) {
        svm_CallErr("1071302:SVM_ExecSvrFuncId:illegal svtype");
        return 0;
    }
    return lbl_805BFE78[type][id].func(lbl_805BFE78[type][id].obj);
}

void SVM_SetCbSvrId(s32 type, s32 id, s32 (*func)(void *obj), void *obj, const char *name) {
    SvmSvr *svr;

    svm_Lock(1);
    if (id < 0 || id >= 6) {
        svm_CallErr("1071201:SVM_SetCbSvrId:illegal id");
    } else if (type < 0 || type >= 8) {
        svm_CallErr("1071202:SVM_SetCbSvrId:illegal svtype");
    } else {
        svr = &lbl_805BFE78[type][id];
        if (svr->func != NULL) {
            svm_CallErr("2100801:SVM_SetCbSvrId:over write callback function.");
        }
        svr->func = func;
        svr->obj = obj;
        if (name != NULL) {
            svr->name = name;
        } else {
            svr->name = "Unknown";
        }
    }
    svm_Unlock(1);
}

void SVM_DelCbSvr(s32 type, s32 id) {
    svm_Lock(1);
    if (id < 0 || id >= 6) {
        svm_CallErr("1051002:SVM_DelCbSvr:illegal id");
    } else if (type < 0 || type >= 8) {
        svm_CallErr("1071206:SVM_SetCbSvrId:illegal svtype");
    } else {
        lbl_805BFE78[type][id].func = NULL;
        lbl_805BFE78[type][id].obj = NULL;
        lbl_805BFE78[type][id].name = NULL;
    }
    svm_Unlock(1);
}

s32 SVM_SetCbSvr(s32 type, s32 (*func)(void *obj), void *obj, const char *name) {
    s32 id;
    SvmSvr *svr;

    svm_Lock(1);
    if (type < 0 || type >= 8) {
        svm_CallErr("1071205:SVM_SetCbSvrId:illegal svtype");
        id = -1;
    } else {
        for (id = 0; id < 6; id++) {
            svr = &lbl_805BFE78[type][id];
            if (svr->func == NULL) {
                svr->func = func;
                svr->obj = obj;
                if (name != NULL) {
                    svr->name = name;
                } else {
                    svr->name = "Unknown";
                }
                break;
            }
        }
        if (id == 6) {
            svm_CallErr("1051001:SVM_SetCbSvr:too many server function");
            id = -1;
        }
    }
    svm_Unlock(1);
    return id;
}

const char *unused_svm_space(void) {
    return " ";
}

void fn_803CBADC(const char *msg) {
    svm_CallErr(msg);
}

void fn_803CBB34(const char *fmt, ...) {
    va_list args;

    memset(lbl_805BFDA0, 0, sizeof(lbl_805BFDA0));
    va_start(args, fmt);
    vsprintf(lbl_805BFDA0, fmt, args);
    va_end(args);
    if (lbl_805BFE20.func != NULL) {
        lbl_805BFE20.func(lbl_805BFE20.obj, lbl_805BFDA0);
    }
}

void fn_803CBC0C(void) {
    svm_Unlock(1);
}

void fn_803CBC9C(void) {
    svm_Lock(1);
}
