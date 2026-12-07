/* CRI CVFS: the virtual file system's device layer (0x803C6B98..0x803C7F90, wave 45, share c2;
 * finished in wave 46). Its .rodata starts with the banner "CVFS/GC Ver.2.39" (0x80516100,
 * 8-aligned after ADXF's messages), a pointer to it, the "%s:%s" volume format and the
 * "cvFsXxx #n" messages that name the API functions; the .bss (0x805B6010..0x805B6498) is the error
 * callback, a volume-name buffer, the default device name, the table of 32 devices (an interface
 * table and a name of up to 12 characters) and the 40 file handles. A file handle is the device's
 * interface table and the device's own handle; every call goes through the table and reports a
 * missing handle or table entry. A file name is "DEVICE:path"; without a device the default one is
 * used, and a device that answers option 100 with 1 has volumes, whose name is put in front of the
 * path.
 *
 * Retail keeps the messages of the many API functions the game does not link (the volume, directory
 * and file-information functions, cvFsReqWr, cvFsDelDev): the stand-ins below, which the linker
 * drops, keep them in place, and the first one also uses the variables in retail's .bss order
 * (GC/2.7 lays .bss out in the order of first use).
 * C, built with cflags_cri_adx (definition order, automatic inlining).
 *
 * NonMatching (wave 46): every function is written and the data is in place; cvFsGetFileSize
 * (about 30 rows), cvFsOpen (about 55) and cvFsAddDev (2) still differ in which saved
 * registers the expanded name-parsing and device-search helpers get (and cvFsOpen by one
 * instruction). Measured: the device pointer must be a local of cvfs_GetDevice (else GC/2.7 folds
 * the array address into every use and saves one register less); the split loop exits inside a
 * counted loop; the upper-casing counts the length once. Wave 47 (c2): cvfs_SearchDev's length is
 * an s32 declared after the u32 counter (all three functions: 186 rows to 96, and cvFsAddDev's
 * pooled bases in retail's registers). cvFsAddDev (65 rows to 2, traced with tools/alloctrace.py)
 * passes the search result and the getter's result (an inline with a local, whose extra coalesced
 * copy keeps the .bss base blocked in the colourer's first pass, so it gets r31) to the inline
 * cvfs_AddDevIf, and finds the free slot through the inline cvfs_FreeDev (its counter numbered
 * above the slot pointer: i in r3, pointer in r4). What is left there is one instruction: retail
 * branches around the free-slot search with 'beq; b' where GC/2.7 gives one bne (also at the start
 * of wave 47; 30 shapes of the test, the slot loop and the search's return tried). */
/* Wave 50 (S1): cvFsAddDev's last instruction is not a scheduling residue: retail keeps the
 * constant-false test as `li r0,0; cmplwi r0,0; beq +8; b far` where GC/2.7 here inverts it into
 * one `bne far`; both orders of every block around it are retail's (fndiff). A branch-shape
 * question for the code generator's branch optimisation, not for tools/schedtrace.py. */
/* Wave 54 (C6, probes/CRI_cvfs_W54c6a..f.py): the `beq +8; b far` is a conditional expression.
 * `vtbl = (found != NULL) ? vtbl : cvfs_PutDev(name, vtbl);` (the free-slot store in an inline
 * returning vtbl or NULL) gives retail's branches exactly; a one-case switch on found does too but
 * compares signed (cmpwi, whatever the cast). With the ternary the function is register-only (9
 * rows): vtbl and the search counter swap r27/r28. colsim wants the vtbl node (its coalesced group:
 * the getter's local, the ternary, PutDev's or the error inline's parameter) numbered above the
 * search counter, or the counter between the search's pointer and FreeDev's counter. Parameter
 * orders, a local for the ternary, PutDev with two returns or a local, the error tail as an inline,
 * the getter without its local, and an own search with the counter as a parameter or declared after
 * the length all leave it; kept the 2-row form until that renumbering is found. */
/* Wave 55 (C6, probes/CRI_cvfs_W55c6a..n.py): cvFsAddDev matches (see cvfs_AddDevIf: the table
 * copied into a second variable on each arm of an if/else). cvFsOpen is down to about 32 rows and
 * the same instruction count as retail: cvfs_AllocHn returns NULL or the slot (two returns, so the
 * error-callback load is scheduled ahead of the freeing stores) and its result is held in a
 * block-scoped const local (retail's `cmplwi r3,0; mr r30,r3`). What is left in cvFsOpen and
 * cvFsGetFileSize (about 30 rows) is which saved registers fname, the .rodata base and the device
 * table address get, plus the order in SplitName's path-copy loop (retail: subf, addi r3, stbx,
 * addi r5; here the counter's addi comes before the store). tools/schedtrace.py shows the cause:
 * in pass 0 a deleted-later extsb of the copied byte takes the second slot of the first cycle,
 * so the strength-reduced pointer's addi falls behind the counter's. Unsigned, signed and int
 * copies of the byte and `!fname[j]` leave it or make it worse (W55c6m, W55c6n). Measured: a u32
 * search length removes one coalesced copy per search, which puts the top-level registers of
 * both functions in retail's places but breaks the search internals (more rows overall). */
#include "CRI/c2.h"

typedef void (*CvFsErrFunc)(void *obj, const char *msg, s32 x);

typedef struct {
    void (*execServer)(void);                       /* 0x00 */
    void (*entryErrFunc)(CvFsErrFunc func, void *obj); /* 0x04 */
    s32 (*getFileSize)(const char *fname);          /* 0x08 */
    void *x0C;
    void *(*open)(const char *fname, void *dir, s32 rw); /* 0x10 */
    void (*close)(void *fh);                        /* 0x14 */
    s32 (*seek)(void *fh, s32 ofs, s32 org);        /* 0x18 */
    s32 (*tell)(void *fh);                          /* 0x1C */
    s32 (*reqRd)(void *fh, s32 nsct, void *buf);    /* 0x20 */
    s32 (*reqWr)(void *fh, s32 nsct, void *buf);    /* 0x24 */
    void (*stopTr)(void *fh);                       /* 0x28 */
    s32 (*getStat)(void *fh);                       /* 0x2C */
    void *x30[12];
    s32 (*optFn1)(void *fh, s32 cmd, s32 a, s32 b); /* 0x60 */
} CvFsIf;

typedef struct {
    CvFsIf *vtbl;
    void *fh;
} CvFsHn;

typedef struct {
    CvFsIf *vtbl;
    char name[12];
} CvFsDev;

typedef CvFsIf *(*CvFsGetIf)(void);

void fn_803C7F50(void *obj, const char *msg, s32 x);

s32 fn_803AC8DC(const void *a, const void *b, u32 n); /* compares n bytes */

// lbl_80516100: cvfs build
static const char lbl_80516100[] = "\nCVFS/GC Ver.2.39 Build:Feb 28 2005 15:48:34\n";
static const char *const volatile cvfs_build_ptr = lbl_80516100;

CvFsErrFunc lbl_805B6010;
void *lbl_805B6014;
s32 cvfs_curvol;
char cvfs_vol[300];
char lbl_805B6148[12];   /* the default device */
CvFsDev lbl_805B6154[32];
CvFsHn cvfs_hn[40];
// lbl_805B6494: cvfs x 484
s32 lbl_805B6494;

static inline void cvfs_Error(const char *msg) {
    if (lbl_805B6010 != NULL) {
        lbl_805B6010(lbl_805B6014, msg, 0);
    }
}

void fn_803C6B98(CvFsErrFunc func, void *obj) {
    if (func == NULL) {
        lbl_805B6010 = NULL;
        lbl_805B6014 = NULL;
    } else {
        lbl_805B6010 = func;
        lbl_805B6014 = obj;
    }
}

/* Stand-ins, not in the game (the linker drops them): they keep their messages in place, and the
 * first one the .bss order. */
void cvFsSetDefVol(char *dev, char *vol) {
    cvfs_curvol = 0;
    cvfs_vol[0] = 0;
    lbl_805B6148[0] = 0;
    lbl_805B6154[0].vtbl = NULL;
    cvfs_hn[0].vtbl = NULL;
    lbl_805B6494 = 0;
    sprintf(cvfs_vol, "%s:%s", dev, vol);
    cvfs_Error("cvFsSetDefVol #1:illegal device name");
    cvfs_Error("cvFsSetDefVol #2:illegal volume name");
    cvfs_Error("cvFsSetDefVol #3:device not found");
}

void cvFsGetVolumeInfo(void) {
    cvfs_Error("cvFsGetVolumeInfo #1:illegal device name");
    cvfs_Error("cvFsGetVolumeInfo #2:illegal volume name");
    cvfs_Error("cvFsGetVolumeInfo #3:device not found");
}

void cvFsDelVolume(void) {
    cvfs_Error("cvFsDelVolume #1:illegal device name");
    cvfs_Error("cvFsDelVolume #2:illegal volume name");
    cvfs_Error("cvFsDelVolume #3:device not found");
}

void cvFsAddVolumeEx(void) {
    cvfs_Error("cvFsAddVolumeEx #1:illegal device name");
    cvfs_Error("cvFsAddVolumeEx #2:illegal volume name");
    cvfs_Error("cvFsAddVolumeEx #3:illegal image handle");
    cvfs_Error("cvFsAddVolumeEx #3:device not found");
}

void cvFsSetCurVolume(void) {
    cvfs_Error("cvFsSetCurVolume #1:illegal device name");
    cvfs_Error("cvFsSetCurVolume #2:illegal image handle");
    cvfs_Error("cvFsSetCurVolume #3:device not found");
}

void cvFsOptFn2(void) {
    cvfs_Error("cvFsOptFn2 #1:handle error");
    cvfs_Error("cvFsOptFn2 #2:vtbl error");
}

void cvFsOptFn1(void) {
    cvfs_Error("cvFsOptFn1 #1:handle error");
    cvfs_Error("cvFsOptFn1 #2:vtbl error");
}

void cvFsGetDevName(void) {
    cvfs_Error("cvFsGetDevName #1:vtbl error");
}

void cvFsDeleteFile(void) {
    cvfs_Error("cvFsDeleteFile #1:illegal file name");
    cvfs_Error("cvFsDeleteFile #2:illegal device name");
    cvfs_Error("cvFsDeleteFile #3:device not found");
    cvfs_Error("cvFsDeleteFile #4:vtbl error");
}

void cvFsRemoveDir(void) {
    cvfs_Error("cvFsRemoveDir #1:illegal directory name");
    cvfs_Error("cvFsRemoveDir #2:illegal device name");
    cvfs_Error("cvFsRemoveDir #3:device not found");
    cvfs_Error("cvFsRemoveDir #4:vtbl error");
}

void cvFsMakeDir(void) {
    cvfs_Error("cvFsMakeDir #1:illegal directory name");
    cvfs_Error("cvFsMakeDir #2:illegal device name");
    cvfs_Error("cvFsMakeDir #3:device not found");
    cvfs_Error("cvFsMakeDir #4:vtbl error");
}

void cvFsGetMaxByteRate(void) {
    cvfs_Error("cvFsGetMaxByteRate #1:handle error");
    cvfs_Error("cvFsGetMaxByteRate #2:vtbl error");
}

void cvFsIsExistFile(void) {
    cvfs_Error("cvFsIsExistFile #2:illegal device name");
    cvfs_Error("cvFsIsExistFile #1:illegal file name");
    cvfs_Error("cvFsIsExistFile #3:device not found");
    cvfs_Error("cvFsIsExistFile #4:vtbl error");
}

void cvFsChangeDir(void) {
    cvfs_Error("cvFsChangeDir #1:illegal directory name");
    cvfs_Error("cvFsChangeDir #2:illegal device name");
    cvfs_Error("cvFsChangeDir #3:device not found");
    cvfs_Error("cvFsChangeDir #4:vtbl error");
}

void cvFsGetNumTr(void) {
    cvfs_Error("cvFsGetNumTr #1:handle error");
    cvfs_Error("cvFsGetNumTr #2:vtbl error");
}

void cvFsSetSctLen(void) {
    cvfs_Error("cvFsSetSctLen #3:handle error");
    cvfs_Error("cvFsSetSctLen #4:vtbl error");
}

void cvFsGetSctLen(void) {
    cvfs_Error("cvFsGetSctLen #1:handle error");
    cvfs_Error("cvFsGetSctLen #2:vtbl error");
}

void cvFsGetFreeSize(void) {
    cvfs_Error("cvFsGetFreeSize #5:device not found");
    cvfs_Error("cvFsGetFreeSize #6:vtbl error");
}

void cvFsGetFileSizeByHndl(void) {
    cvfs_Error("cvFsGetFileSizeByHndl #1:illegal file handle");
}

void cvFsGetFileSizeEx(void) {
    cvfs_Error("cvFsGetFileSizeEx #1:illegal file name");
    cvfs_Error("cvFsGetFileSizeEx #2:illegal device name");
    cvfs_Error("cvFsGetFileSizeEx #3:device not found");
    cvfs_Error("cvFsGetFileSizeEx #4:vtbl error");
}

static inline void cvfs_ToUpper(char *s) {
    u32 n;
    u32 i;
    char *p;

    n = strlen(s) + 1;
    p = s;
    for (i = 0; i < n; i++, p++) {
        if (*p >= 'a' && *p <= 'z') {
            *p -= 0x20;
        }
    }
}

/* Splits "DEVICE:path" into the device name (upper case) and the path. */
static inline void cvfs_SplitName(const char *fname, char *dev, char *path) {
    s32 i;
    s32 j;

    if (fname == NULL) {
        return;
    }
    for (i = 0; i < 297; i++) {
        if (fname[i] == ':' || fname[i] == '\0') {
            break;
        }
        dev[i] = fname[i];
    }
    if (fname[i] == '\0') {
        dev[i] = '\0';
        memcpy(path, dev, strlen(dev) + 1);
        dev[0] = '\0';
        return;
    }
    dev[i] = '\0';
    i++;
    if (i == 2) {
        i = 0;
        dev[0] = '\0';
    }
    for (j = i; j < 297; j++) {
        if (fname[j] == '\0') {
            break;
        }
        path[j - i] = fname[j];
    }
    path[j - i] = '\0';
    cvfs_ToUpper(dev);
}

static inline void cvfs_GetDefDev(char *dev) {
    u32 n = strlen(lbl_805B6148);
    if (lbl_805B6148[0] == '\0') {
        dev[0] = '\0';
    } else {
        memcpy(dev, lbl_805B6148, n + 1);
    }
}

static inline CvFsIf *cvfs_SearchDev(const char *name) {
    u32 i;
    s32 n = strlen(name);
    for (i = 0; i < 32; i++) {
        if (fn_803AC8DC(name, lbl_805B6154[i].name, n) == 0) {
            return lbl_805B6154[i].vtbl;
        }
    }
    return NULL;
}

/* Puts the volume in front of the path on a device that has volumes. */
static inline void cvfs_AddVolume(char *dev, char *path) {
    char *name = dev;
    CvFsIf *vtbl;
    s32 ret;
    if (name == NULL) {
        name = lbl_805B6148;
    }
    vtbl = cvfs_SearchDev(name);
    if (vtbl == NULL) {
        ret = 0;
    } else if (vtbl->optFn1 != NULL) {
        ret = vtbl->optFn1(NULL, 100, 0, 0);
    } else {
        ret = 0;
    }
    if (ret == 1) {
        strcpy(cvfs_vol, path);
        sprintf(path, "%s:%s", name, cvfs_vol);
    }
}

/* The device of a split name; an unknown device name is taken as part of the path. */
static inline CvFsIf *cvfs_GetDevice(char *dev, char *path, const char *fname) {
    CvFsIf *vtbl;
    char *d = dev;
    if (dev[0] == '\0') {
        cvfs_GetDefDev(d);
        if (dev[0] == '\0') {
            return NULL;
        }
    }
    cvfs_AddVolume(d, path);
    vtbl = cvfs_SearchDev(d);
    if (vtbl == NULL) {
        cvfs_GetDefDev(d);
        vtbl = cvfs_SearchDev(d);
        if (vtbl == NULL) {
            return NULL;
        }
        strcpy(path, fname);
    }
    return vtbl;
}

s32 cvFsGetFileSize(const char *fname) {
    char dev[300];
    char path[300];
    CvFsIf *vtbl;

    if (fname == NULL) {
        cvfs_Error("cvFsGetFileSize #1:illegal file name");
        return 0;
    }
    cvfs_SplitName(fname, dev, path);
    if (path[0] == '\0') {
        cvfs_Error("cvFsGetFileSize #1:illegal file name");
        return 0;
    }
    vtbl = cvfs_GetDevice(dev, path, fname);
    if (dev == NULL) {
        cvfs_Error("cvFsGetFileSize #2:illegal device name");
    }
    if (vtbl == NULL) {
        cvfs_Error("cvFsGetFileSize #3:device not found");
    }
    if (vtbl->getFileSize != NULL) {
        return vtbl->getFileSize(path);
    }
    cvfs_Error("cvFsGetFileSize #4:vtbl error");
    return 0;
}

s32 cvFsGetStat(CvFsHn *hn) {
    s32 stat;

    stat = 3;
    if (hn == NULL) {
        cvfs_Error("cvFsGetStat #1:handle error");
        return 3;
    }
    if (hn->vtbl->getStat != NULL) {
        stat = hn->vtbl->getStat(hn->fh);
    } else {
        cvfs_Error("cvFsGetStat #2:vtbl error");
    }
    return stat;
}

void fn_803C7130(void) {
    s32 i;

    for (i = 0; i < 32; i++) {
        if (lbl_805B6154[i].vtbl != NULL && lbl_805B6154[i].vtbl->execServer != NULL) {
            lbl_805B6154[i].vtbl->execServer();
        }
    }
}

void cvFsStopTr(CvFsHn *hn) {
    if (hn == NULL) {
        cvfs_Error("cvFsStopTr #1:handle error");
        return;
    }
    if (hn->vtbl->stopTr != NULL) {
        hn->vtbl->stopTr(hn->fh);
    } else {
        cvfs_Error("cvFsStopTr #2:vtbl error");
    }
}

/* Stand-in, not in the game (the linker drops it): keeps its messages in place. */
s32 unused_cvFsReqWr(CvFsHn *hn, s32 nsct, void *buf) {
    s32 n;

    if (hn == NULL) {
        cvfs_Error("cvFsReqWr #1:handle error");
        return 0;
    }
    if (hn->vtbl->reqWr != NULL) {
        n = hn->vtbl->reqWr(hn->fh, nsct, buf);
    } else {
        n = 0;
        cvfs_Error("cvFsReqWr #2:vtbl error");
    }
    return n;
}

s32 cvFsReqRd(CvFsHn *hn, s32 nsct, void *buf) {
    s32 n;

    if (hn == NULL) {
        cvfs_Error("cvFsReqRd #1:handle error");
        return 0;
    }
    if (hn->vtbl->reqRd != NULL) {
        n = hn->vtbl->reqRd(hn->fh, nsct, buf);
    } else {
        n = 0;
        cvfs_Error("cvFsReqRd #2:vtbl error");
    }
    return n;
}

s32 cvFsSeek(CvFsHn *hn, s32 ofs, s32 org) {
    s32 n;

    if (hn == NULL) {
        cvfs_Error("cvFsSeek #1:handle error");
        return 0;
    }
    if (hn->vtbl->seek != NULL) {
        n = hn->vtbl->seek(hn->fh, ofs, org);
    } else {
        n = 0;
        cvfs_Error("cvFsSeek #2:vtbl error");
    }
    return n;
}

s32 cvFsTell(CvFsHn *hn) {
    s32 n;

    if (hn == NULL) {
        cvfs_Error("cvFsTell #1:handle error");
        return 0;
    }
    if (hn->vtbl->tell != NULL) {
        n = hn->vtbl->tell(hn->fh);
    } else {
        n = 0;
        cvfs_Error("cvFsTell #2:vtbl error");
    }
    return n;
}

void cvFsClose(CvFsHn *hn) {
    if (hn == NULL) {
        cvfs_Error("cvFsClose #1:handle error");
        return;
    }
    if (hn->vtbl->close != NULL) {
        hn->vtbl->close(hn->fh);
        hn->fh = NULL;
        hn->vtbl = NULL;
    } else {
        cvfs_Error("cvFsClose #2:vtbl error");
    }
}

static inline CvFsHn *cvfs_AllocHn(void) {
    s32 i;
    for (i = 0; i < 40; i++) {
        if (cvfs_hn[i].fh == NULL) {
            break;
        }
    }
    if (i == 40) {
        return NULL;
    }
    return &cvfs_hn[i];
}

static inline void cvfs_FreeHn(CvFsHn *hn) {
    hn->fh = NULL;
    hn->vtbl = NULL;
}

CvFsHn *cvFsOpen(const char *fname, void *dir, s32 rw) {
    char dev[300];
    char path[300];
    CvFsHn *hn;

    if (fname == NULL) {
        cvfs_Error("cvFsOpen #1:illegal file name");
        return NULL;
    }
    cvfs_SplitName(fname, dev, path);
    if (path[0] == '\0') {
        cvfs_Error("cvFsOpen #1:illegal file name");
        return NULL;
    }
    {
        CvFsHn *const h = cvfs_AllocHn();
        hn = h;
        if (h == NULL) {
            cvfs_Error("cvFsOpen #3:failed handle alloced");
            return NULL;
        }
    }
    hn->vtbl = cvfs_GetDevice(dev, path, fname);
    if (dev == NULL) {
        cvfs_FreeHn(hn);
        cvfs_Error("cvFsOpen #2:illegal device name");
        return NULL;
    }
    if (hn->vtbl == NULL) {
        cvfs_FreeHn(hn);
        cvfs_Error("cvFsOpen #4:device not found");
        return NULL;
    }
    if (hn->vtbl->open != NULL) {
        hn->fh = hn->vtbl->open(path, dir, rw);
    } else {
        cvfs_FreeHn(hn);
        cvfs_Error("cvFsOpen #5:vtbl error");
        return NULL;
    }
    if (hn->fh == NULL) {
        cvfs_FreeHn(hn);
        cvfs_Error("cvFsOpen #6:open failed");
        return NULL;
    }
    return hn;
}

static inline s32 cvfs_IsDev(const char *name, s32 len) {
    s32 i;
    for (i = 0; i < 32; i++) {
        if (fn_803AC8DC(name, lbl_805B6154[i].name, len) == 0) {
            return 1;
        }
    }
    return 0;
}

void cvFsSetDefDev(char *name) {
    s32 len;

    if (name == NULL) {
        cvfs_Error("cvFsSetDefDev #1:illegal device name");
        return;
    }
    len = strlen(name);
    if (len == 0) {
        lbl_805B6148[0] = 0;
        return;
    }
    cvfs_ToUpper(name);
    if (cvfs_IsDev(name, len) == 1) {
        memcpy(lbl_805B6148, name, len + 1);
    } else {
        cvfs_Error("cvFsSetDefDev #2:unknown device name");
    }
}

/* Stand-in, not in the game (the linker drops it): keeps its message in place. */
void cvFsDelDev(char *name) {
    if (name == NULL) {
        cvfs_Error("cvFsDelDev #1:illegal device name");
    }
}

/* The first free device slot (32 when none is free). */
static inline s32 cvfs_FreeDev(void) {
    s32 i;
    for (i = 0; i < 32; i++) {
        if (lbl_805B6154[i].name[0] == '\0') {
            break;
        }
    }
    return i;
}

/* Calls a device's interface getter. */
static inline CvFsIf *cvfs_CallGetIf(CvFsGetIf f) {
    CvFsIf *v = f();
    return v;
}

/* Enters `v` under `name` unless `found` (the device of that name) exists, and hands the device
 * the error callback. Its parameters are coloured as an expanded inline's, ahead of the search's
 * counter: the interface table takes r28 as in retail. The table is copied into a second variable
 * on each arm: the copy on the found arm is coalesced only after the branch optimisation, which
 * leaves retail's `beq +8; b far` round the free-slot search (wave 55). */
static inline void cvfs_AddDevIf(char *name, CvFsIf *found, CvFsIf *v) {
    CvFsIf *vtbl;
    s32 i;
    if (found != NULL) {
        vtbl = v;
    } else {
        i = cvfs_FreeDev();
        if (i == 32) {
            vtbl = NULL;
        } else {
            lbl_805B6154[i].vtbl = v;
            memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);
            vtbl = v;
        }
    }
    if (vtbl == NULL) {
        cvfs_Error("cvFsAddDev #3:failed added a device");
        return;
    }
    if (vtbl->entryErrFunc != NULL) {
        vtbl->entryErrFunc((CvFsErrFunc)fn_803C7F50, NULL);
    }
}

/* Adds a device: `getif` returns its interface table. */
void cvFsAddDev(char *name, CvFsGetIf getif, void *x) {
    (void)cvfs_build_ptr;
    if (name == NULL) {
        cvfs_Error("cvFsAddDev #1:illegal device name");
        return;
    }
    if (getif == NULL) {
        cvfs_Error("cvFsAddDev #2:illegal I/F func name");
        return;
    }
    cvfs_ToUpper(name);
    /* arguments are evaluated right to left: the getter is called before the search */
    cvfs_AddDevIf(name, cvfs_SearchDev(name), cvfs_CallGetIf(getif));
}

void fn_803C7F50(void *obj, const char *msg, s32 x) {
    if (lbl_805B6010 != NULL) {
        lbl_805B6010(lbl_805B6014, msg, x);
    }
}
