/* CRI CVFS: the virtual file system's device layer (0x803C6B98..0x803C7F90, wave 45, share c2).
 * Its .rodata starts with the banner "CVFS/GC Ver.2.39" (0x80516100, 8-aligned after ADXF's
 * messages) and holds the "cvFsXxx #n" messages that name the API functions; the .bss
 * (0x805B6010..) is the error callback, the default device name and the table of 32 devices (an
 * interface getter's result and a name of up to 12 characters). A file handle is the device's
 * interface table and the device's own handle; every call goes through the table and reports a
 * missing handle or table entry.
 * NonMatching: cvFsGetFileSize (0x803C6BCC) and cvFsOpen (0x803C753C) are not written yet, and the
 * .rodata keeps the messages of the many functions the game does not link.
 * C, built with cflags_cri_adx. */
#include "CRI/c2.h"

typedef void (*CvFsErrFunc)(void *obj, const char *msg, s32 x);

typedef struct {
    void *x00[5];
    void (*close)(void *fh);              /* 0x14 */
    s32 (*seek)(void *fh, s32 ofs, s32 org); /* 0x18 */
    s32 (*tell)(void *fh);                /* 0x1C */
    s32 (*reqRd)(void *fh, s32 nsct, void *buf); /* 0x20 */
    s32 (*reqWr)(void *fh, s32 nsct, void *buf); /* 0x24 */
    void (*stopTr)(void *fh);             /* 0x28 */
    s32 (*getStat)(void *fh);             /* 0x2C */
} CvFsIf;

typedef struct {
    CvFsIf *vtbl;
    void *fh;
} CvFsHn;

typedef struct {
    CvFsIf *vtbl;
    char name[12];
} CvFsDev;

s32 fn_803AC8DC(const void *a, const void *b, u32 n); /* compares n bytes */

CvFsErrFunc lbl_805B6010;
void *lbl_805B6014;
u8 lbl_805B6018[0x120];
char lbl_805B6148[12];   /* the default device */
CvFsDev lbl_805B6154[32];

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
        if (lbl_805B6154[i].vtbl != NULL && lbl_805B6154[i].vtbl->x00[0] != NULL) {
            ((void (*)(void))lbl_805B6154[i].vtbl->x00[0])();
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

static inline void cvfs_ToUpper(char *s) {
    u32 i;

    for (i = 0; i < strlen(s) + 1; i++, s++) {
        if (*s >= 'a' && *s <= 'z') {
            *s -= 0x20;
        }
    }
}

void cvFsSetDefDev(char *name) {
    s32 len;
    s32 i;
    s32 found;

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
    for (i = 0; i < 32; i++) {
        if (fn_803AC8DC(name, lbl_805B6154[i].name, len) == 0) {
            found = 1;
            goto done;
        }
    }
    found = 0;
done:
    if (found == 1) {
        memcpy(lbl_805B6148, name, len + 1);
    } else {
        cvfs_Error("cvFsSetDefDev #2:unknown device name");
    }
}

void fn_803C7F50(void *obj, const char *msg, s32 x) {
    if (lbl_805B6010 != NULL) {
        lbl_805B6010(lbl_805B6014, msg, x);
    }
}
