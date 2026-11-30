/* CRI Sofdec SFD: the library work and its entry points (version banner "CRI SFD/GC Ver.1.958
 * Build:Feb 28 2005 19:36:28").
 *
 * 0x803F1338-0x803F1768 (.rodata 0x805185F8-0x80518650: the banner; .bss 0x805CAB98-0x805CADD0:
 * the version id, a word, the current handle, the banner pointer and the library object, pooled
 * from one base in the init). The lock wrappers, the handle check, the error callback setter, the error
 * setter (0xFF000101 is the handle check's error), a clear helper, the finish and init entries and
 * the version check, defined here in reverse (deferred inlining emits them in reverse; the error
 * setter, defined before the callback setter, is expanded in it). The default parameters the init copies (0x80518770) belong to a later file.
 */
#include <CRI/c6.h>

typedef void (*SfdErrFn)(void *obj, s32 code);

typedef struct SflibCprm {
    s32 a;
    s32 b;
} SflibCprm;

typedef struct SflibObj {
    u8 prm[0x190];      /* the default parameters, copied at init */
    SflibCprm cprm;     /* 0x190: the init's argument */
    s32 x198;
    SfdErrFn errfn;     /* 0x19C */
    void *errobj;       /* 0x1A0 */
    s32 err;            /* 0x1A4 */
    s32 x1a8;
    s32 x1ac;
    u8 x1b0[0x0C];
    u8 x1bc[0x04];
    u8 x1c0[0x3C];
    s32 x1fc;
    s32 x200;
    void *hn[8];        /* 0x204 */
} SflibObj;

typedef struct SfdLibHn {
    u8 pad0[0x48];
    s32 stat;           /* 0x48 */
    u8 pad1[0x9F8 - 0x4C];
    SfdErrFn errfn;     /* 0x9F8 */
    void *errobj;       /* 0x9FC */
    s32 err;            /* 0xA00 */
} SfdLibHn;

void fn_803CBC0C(void *lock);
void fn_803CBC9C(void *lock);
void fn_803CAB94(void);
void fn_803CAB40(void);
void fn_804022CC(void *dst, s32 val, s32 nwords);
void fn_803D35D4(void *dst, const void *src, s32 n);
void fn_803FDCD4(void *p);
void fn_803FDCD0(void *p);
void fn_803F0530(void *p);
void fn_803F052C(void *p);
s32 fn_803FE2E0(void *p, s32 a);
s32 fn_803FE264(void *p);
void fn_803FB438(void);
void fn_803F130C(void);
void fn_803F12EC(void);
s32 fn_803F9D5C(void *hn);

s32 fn_803F1378(SfdLibHn *hn);
void fn_803F1554(s32 *p);
void fn_803F1338(void *lock);
void fn_803F1358(void *lock);

extern const u8 lbl_80518770[0x190];

const char lbl_805185F8[] = "\nCRI SFD/GC Ver.1.958 Build:Feb 28 2005 19:36:28\n\0Append: MW2407 GC20Apr2004Patch2\n";

/* The library's .bss, defined in reverse of its layout (deferred inlining places it so). */
SflibObj lbl_805CABA8;
const char *lbl_805CABA4;
void *lbl_805CABA0;
s32 lbl_805CAB9C;
s32 lbl_805CAB98;

s32 fn_803F1758(void *cprm, s32 ver) {
    return ver == 0x3640;
}

#pragma opt_propagation off
s32 fn_803F1638(s32 *cprm) {
    s32 err;
    s32 ret;
    lbl_805CAB98 = 0x3640;
    lbl_805CABA4 = lbl_805185F8;
    fn_803CAB94();
    fn_804022CC(&lbl_805CABA8, 0, sizeof(SflibObj) / 4);
    fn_803D35D4(&lbl_805CABA8, lbl_80518770, 0x190);
    {
        s32 b = cprm[1];
        s32 a = cprm[0];
        lbl_805CABA8.cprm.a = a;
        lbl_805CABA8.cprm.b = b;
    }
    lbl_805CABA8.x198 = 0;
    lbl_805CABA8.errfn = NULL;
    lbl_805CABA8.errobj = NULL;
    lbl_805CABA8.err = 0;
    lbl_805CABA8.x1a8 = 0;
    lbl_805CABA8.x1ac = 0;
    fn_803FDCD4(lbl_805CABA8.x1b0);
    fn_803F0530(lbl_805CABA8.x1bc);
    lbl_805CABA8.x1fc = 0;
    lbl_805CABA8.x200 = 0;
    lbl_805CABA8.hn[0] = NULL;
    lbl_805CABA8.hn[1] = NULL;
    lbl_805CABA8.hn[2] = NULL;
    lbl_805CABA8.hn[3] = NULL;
    lbl_805CABA8.hn[4] = NULL;
    lbl_805CABA8.hn[5] = NULL;
    lbl_805CABA8.hn[6] = NULL;
    lbl_805CABA8.hn[7] = NULL;
    ret = fn_803FE2E0(lbl_805CABA8.x1c0, cprm[0]);
    err = 0;
    if (ret != 0) {
        err = ret;
    }
    if (err != 0) {
        return err;
    }
    fn_803FB438();
    fn_803F130C();
    return 0;
}
#pragma opt_propagation reset

s32 fn_803F1570(void) {
    void **hn = lbl_805CABA8.hn;
    s32 err = 0;
    s32 ret;
    s32 i;
    for (i = 0; i < 8; i++) {
        if (*hn != NULL) {
            err = fn_803F9D5C(*hn);
        }
        hn++;
    }
    fn_803FDCD0(lbl_805CABA8.x1b0);
    fn_803F052C(lbl_805CABA8.x1bc);
    ret = fn_803FE264(lbl_805CABA8.x1c0);
    fn_803F12EC();
    fn_803CAB40();
    if (ret != 0) {
        return ret;
    }
    ret = 0;
    if (err != 0) {
        ret = err;
    }
    return ret;
}

void fn_803F1554(s32 *p) {
    p[0] = 0;
    p[1] = 0;
    p[2] = 0;
    p[3] = 0;
    p[4] = 0;
}

#pragma auto_inline on
s32 fn_803F1478(void *hn, s32 code) {
    SfdLibHn *h = hn;
    if (code == 0) {
        return 0;
    }
    if (h == NULL) {
        if (lbl_805CABA8.err == 0) {
            lbl_805CABA8.err = code;
        }
        if (code != 0 && lbl_805CABA8.errfn != NULL) {
            lbl_805CABA8.errfn(lbl_805CABA8.errobj, code);
        }
    } else {
        if (h->err == 0) {
            h->err = code;
        }
        if (code != 0 && h->errfn != NULL) {
            h->errfn(h->errobj, code);
        }
        if (h->stat > 0) {
            h->stat = -h->stat;
        }
    }
    return code;
}
#pragma auto_inline reset

s32 fn_803F13AC(SfdLibHn *hn, SfdErrFn fn, void *obj) {
    if (hn == NULL) {
        lbl_805CABA8.errfn = fn;
        lbl_805CABA8.errobj = obj;
    } else {
        if (fn_803F1378(hn) != 0) {
            return fn_803F1478(NULL, 0xFF000101);
        }
        hn->errfn = fn;
        hn->errobj = obj;
    }
    return 0;
}

#pragma auto_inline on
s32 fn_803F1378(SfdLibHn *hn) {
    if (hn == NULL) {
        return -1;
    }
    if (hn->stat == 0) {
        return -1;
    }
    lbl_805CABA0 = hn;
    return 0;
}
#pragma auto_inline reset

void fn_803F1358(void *lock) {
    fn_803CBC9C(lock);
}

void fn_803F1338(void *lock) {
    fn_803CBC0C(lock);
}
