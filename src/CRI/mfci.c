/* CRI MFCI/GC Ver.1.10: the memory-file device of CRI's file system ("mfci_get_adr_size",
 * "mfCiOpen" and "mfCiReqRd" in its messages), 0x803CBD04..0x803CC9D0, .rodata
 * 0x80517690..0x80517928, .data 0x80568EA0..0x80568F08, .bss 0x805C00F8..0x805C0AF0.
 * A "file" is a name of the form AAAAAAAA.SSSSSSSS (a hexadecimal address and size); reads copy
 * from memory. The device's functions are reached through its interface table (mfci_vtbl).
 *
 * Written from the retail code; only the messages name functions (mfCiOpen, mfCiReqRd), the other
 * functions keep their fn_ names. C, built with cflags_cri_adx (functions in definition order).
 * mfCiOpenEntry, which the linker dropped from the game, left its three messages between
 * fn_803CBFA0's and fn_803CC000's; it is defined here so that they keep their place. */
#include "CRI/c3.h"

typedef void (*MfciErrFunc)(void *obj, const char *msg, void *hn);

typedef struct MfciHn {
    char used;              /* 0x00 */
    char stat;              /* 0x01 */
    int sct_len;            /* 0x04 */
    long fsize;             /* 0x08 */
    int fsct;               /* 0x0C */
    int pos;                /* 0x10 */
    int tr_size;            /* 0x14 */
    int rq_sct;             /* 0x18 */
    char fname[20];         /* 0x1C */
    int rd_ofs;             /* 0x30 */
    int rd_len;             /* 0x34 */
} MfciHn;

void fn_803CBC9C(void);     /* SVM: lock */
void fn_803CBC0C(void);     /* SVM: unlock */

// lbl_80517690: mfci build
static const char lbl_80517690[] = "\nMFCI/GC Ver.1.10 Build:Feb 28 2005 15:49:14\n";
// lbl_805176C0: mfci build ptr
static const char *const volatile lbl_805176C0 = lbl_80517690;

// lbl_805C00F8: mfci err func
static MfciErrFunc lbl_805C00F8;
// lbl_805C00FC: mfci err obj
static void *lbl_805C00FC;
static char mfci_err_msg[300];
static MfciHn mfci_hn[40];

#define MFCI_ERR(msg, hn)                                                                       \
    if (lbl_805C00F8 != 0) {                                                                   \
        lbl_805C00F8(lbl_805C00FC, (msg), (hn));                                               \
    }

static inline int mfci_get_num_tr(MfciHn *hn) {
    if (hn == 0) {
        MFCI_ERR("E0092912:handl is null.", 0);
        return 0;
    }
    return hn->tr_size;
}

static inline void mfci_get_adr_size(const char *fname, unsigned long *adr, long *size) {
    char *p;
    if (strlen(fname) != 17) {
        sprintf(mfci_err_msg, "E01100308:length of '%s' is not 17 bytes.(mfci_get_adr_size)", fname);
        MFCI_ERR(mfci_err_msg, 0);
    }
    if (fname[8] != '.') {
        sprintf(mfci_err_msg, "E01100309:illegal file name format '%s'(mfci_get_adr_size)", fname);
        MFCI_ERR(mfci_err_msg, 0);
    }
    p = (char *)fname;
    *adr = strtoul(fname, &p, 16);
    if (*p != '\0') {
        p++;
    }
    if (size != 0) {
        *size = strtoul(p, &p, 16);
    }
}

static inline long mfci_get_file_size(const char *fname) {
    unsigned long adr;
    long size;
    mfci_get_adr_size(fname, &adr, &size);
    return size;
}

/* Option function 1 of the interface. */
int fn_803CBD04(void *obj, int cmd) {
    int ret = 0;
    char *fname = obj;
    if (obj == 0) {
        return 0;
    }
    switch (cmd) {
    case 0xC8:
        ret = 0;
        break;
    case 0xC9:
        ret = mfci_get_num_tr(obj);
        break;
    case 0xCA:
        ret = 0;
        break;
    case 0xCB:
        ret = mfci_get_file_size(fname);
        break;
    case 0xCC:
        ret = 0;
        break;
    case 0xCD:
        ret = mfci_get_file_size(fname);
        break;
    case 0x12B:
        ret = 0;
        break;
    }
    return ret;
}

/* Number of bytes transferred. */
int fn_803CBFA0(MfciHn *hn) {
    return mfci_get_num_tr(hn);
}

/* mfCiOpenEntry: not in the game (the linker dropped it); only its messages are left. */
MfciHn *mfCiOpenEntry(int entry, int rw) {
    if (entry < 0) {
        MFCI_ERR("E1041001:invalid entry number.(mfCiOpenEntry)", 0);
        return 0;
    }
    if (rw != 0) {
        MFCI_ERR("E1041002:rw is illigal.(mfCiOpenEntry)", 0);
        return 0;
    }
    MFCI_ERR("E1041002:not enough handle resource.(mfCiOpenEntry)", 0);
    return 0;
}

/* Sets the sector length. */
void fn_803CC000(MfciHn *hn, int sct_len) {
    int ofs;
    if (hn == 0) {
        MFCI_ERR("E0040302:handl is null.", 0);
        return;
    }
    ofs = hn->pos * hn->sct_len;
    hn->sct_len = sct_len;
    hn->fsct = (hn->fsize + (hn->sct_len - 1)) / hn->sct_len;
    hn->pos = ofs / hn->sct_len;
    hn->tr_size = hn->rq_sct * sct_len;
}

/* Sector length. */
int fn_803CC098(MfciHn *hn) {
    if (hn == 0) {
        MFCI_ERR("E0040301:handl is null.", 0);
        return 0;
    }
    return hn->sct_len;
}

/* Status. */
int fn_803CC0F8(MfciHn *hn) {
    if (hn == 0) {
        MFCI_ERR("E0092912:handl is null.", 0);
        return 0;
    }
    return hn->stat;
}

/* Stops the transfer. */
void fn_803CC15C(MfciHn *hn) {
    if (hn == 0) {
        MFCI_ERR("E0092912:handl is null.", 0);
        return;
    }
    fn_803CBC9C();
    hn->stat = 0;
    fn_803CBC0C();
}

/* mfCiReqRd: reads up to `nsct` sectors into `buf`. */
int mfCiReqRd(void *obj, int nsct, void *buf) {
    MfciHn *hn = obj;
    unsigned long adr;
    long size;
    int len;
    int ofs;
    int rest;
    if (hn == 0) {
        MFCI_ERR("E01100307:handl is null.", 0);
        return 0;
    }
    if (nsct < 0) {
        MFCI_ERR("E01100308:nsct < 0.(mfCiReqRd)", hn);
        return 0;
    }
    if (buf == 0) {
        MFCI_ERR("E01100309:buf is null.(mfCiReqRd)", hn);
        return 0;
    }
    if (nsct == 0) {
        hn->stat = 1;
        return 0;
    }
    if (hn->stat == 2) {
        return 0;
    }
    fn_803CBC9C();
    hn->tr_size = 0;
    rest = hn->fsct - hn->pos;
    hn->rq_sct = (nsct < rest) ? nsct : rest;
    ofs = hn->pos * hn->sct_len;
    len = hn->rq_sct * hn->sct_len;
    if (len == 0) {
        hn->stat = 1;
        fn_803CBC0C();
        return 0;
    }
    hn->rd_ofs = ofs;
    hn->rd_len = len;
    hn->stat = 2;
    mfci_get_adr_size(hn->fname, &adr, &size);
    len = hn->rd_len;
    if (len > size - hn->rd_ofs) {
        len = size - hn->rd_ofs;
    }
    fn_803CBC0C();
    memcpy(buf, (void *)(adr + hn->rd_ofs), hn->rd_len);
    memset((char *)buf + len, 0, hn->rd_len - len);
    fn_803CBC9C();
    hn->tr_size = hn->rq_sct * hn->sct_len;
    hn->pos += hn->rq_sct;
    hn->stat = 1;
    fn_803CBC0C();
    return hn->rq_sct;
}

/* Position in sectors. */
int fn_803CC474(MfciHn *hn) {
    if (hn == 0) {
        MFCI_ERR("E01100306:handl is null.", 0);
        return 0;
    }
    return hn->pos;
}

/* Seek: `org` 0 = from the start, 1 = from the current position, 2 = from the end. */
int fn_803CC4D4(MfciHn *hn, int ofs, int org) {
    if (hn == 0) {
        MFCI_ERR("E01100305:handl is null.", 0);
        return 0;
    }
    fn_803CBC9C();
    if (org == 0) {
        hn->pos = ofs;
    } else if (org == 2) {
        hn->pos = hn->fsct + ofs;
    } else if (org == 1) {
        hn->pos = hn->pos + ofs;
    }
    hn->pos = (hn->pos < hn->fsct) ? hn->pos : hn->fsct;
    hn->pos = (hn->pos > 0L) ? hn->pos : 0L;
    fn_803CBC0C();
    return hn->pos;
}

/* Close. */
void fn_803CC5C8(MfciHn *hn) {
    if (hn == 0) {
        return;
    }
    fn_803CC15C(hn);
    if (hn->used == 1) {
        hn->used = 0;
        memset(hn, 0, sizeof(MfciHn));
    }
}

static inline MfciHn *mfci_search_free(void) {
    MfciHn *hn = 0;
    int i;
    for (i = 0; i < 40; i++) {
        if (mfci_hn[i].used == 0) {
            hn = &mfci_hn[i];
            break;
        }
    }
    return hn;
}

/* mfCiOpen. */
MfciHn *mfCiOpen(const char *fname, void *dir, int rw) {
    MfciHn *hn;
    long size;
    unsigned long adr;
    if (fname == 0) {
        MFCI_ERR("E01100301:fname is null.(mfCiOpen)", 0);
        return 0;
    }
    if (rw != 0) {
        MFCI_ERR("E01100302:rw is illigal.(mfCiOpen)", 0);
        return 0;
    }
    hn = mfci_search_free();
    if (hn == 0) {
        MFCI_ERR("E01100303:not enough handle resource.(mfCiOpen)", 0);
        return 0;
    }
    strcpy(hn->fname, fname);
    hn->sct_len = 0x800;
    mfci_get_adr_size(hn->fname, &adr, &size);
    hn->fsize = size;
    hn->fsct = (hn->fsize + (hn->sct_len - 1)) / hn->sct_len;
    hn->pos = 0;
    hn->rq_sct = 0;
    hn->tr_size = 0;
    hn->stat = 0;
    hn->used = 1;
    return hn;
}

/* File size. */
long fn_803CC890(const char *fname) {
    return mfci_get_file_size(fname);
}

/* Sets the error callback. */
void fn_803CC99C(MfciErrFunc func, void *obj) {
    lbl_805C00F8 = func;
    lbl_805C00FC = obj;
}

/* Server function: nothing to do for memory files. */
#pragma opt_propagation off
void fn_803CC9B0(void) {
    int i;
    for (i = 0; i < 40; i++) {
    }
}
#pragma opt_propagation reset

// lbl_80568EA0: mfci vtbl
static void *lbl_80568EA0[26] = {
    fn_803CC9B0, fn_803CC99C, fn_803CC890, 0, mfCiOpen, fn_803CC5C8, fn_803CC4D4, fn_803CC474,
    mfCiReqRd, 0, fn_803CC15C, fn_803CC0F8, fn_803CC098, fn_803CC000, fn_803CBFA0, 0,
    0, 0, 0, 0, 0, 0, 0, 0,
    fn_803CBD04, 0,
};

/* The device's interface table. */
void **fn_803CC9BC(void) {
    (void)lbl_805176C0;
    return lbl_80568EA0;
}
