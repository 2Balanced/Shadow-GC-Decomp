/* CRI GCCI Ver.1.09: the DVD device of CRI's file system (gcCiOpen, gcCiReqRd and gcCiGetFileSize in
 * its messages), 0x803CCA88..0x803CDAC4 (16 functions), .rodata 0x80517928..0x80517B60, .data
 * 0x80568F08..0x80568F78 (the interface table and the synchronous-read switch), .bss
 * 0x805C0AF8..0x805C1BB0. The same interface as mfci.c, over DVDOpen/DVDReadAsyncPrio/DVDCancel:
 * a handle wraps a DVDFileInfo, reads are queued asynchronously (or synchronously when the switch
 * set by fn_803CDAB8 is on) and the server function polls the command blocks. Wave 46 moved the
 * start from 0x803CC9D0/0x805C0AF0: the function and two words there are CRI/cri_val.c's (every
 * function here addresses .bss from one pooled base at 0x805C0AF8).
 *
 * Written from the retail code; only the messages name functions (gcCiOpen, gcCiReqRd,
 * gcCiGetFileSize), the other functions keep their fn_ names. C, built with cflags_cri_adx
 * (functions in definition order, automatic inlining). Data layout: the root directory is a
 * global defined at the end (retail reaches it with its own address, not through the pooled
 * base), the switch a global defined in .data after the table, and a stand-in puts the statics in
 * retail's order. Retail expands Stop (fn_803CCC94) into Close; GC/2.7 does not expand a function
 * of that size by itself, so its body is also kept as the inline gcci_stop.
 *
 * Matching (wave 51). The per-handle server step (gcci_exec_hn, expanded in gcCiReqRd and
 * fn_803CD8D4) declares its overflow as a size_t ahead of the length: with a long, passing it to
 * memset's size_t parameter left a conversion copy that the allocator deleted, so the overflow
 * block was scheduled a second time after allocation and the subtraction moved ahead of the
 * hn->buf load (tools/schedtrace.py); declared first, the overflow is numbered below the length
 * and the length takes retail's r28 (tools/autowant.py --colsim). */
#include "CRI/c3.h"
#include <dolphin/dvd.h>

typedef void (*GcciErrFunc)(void *obj, const char *msg, void *hn);

typedef struct GcciHn {
    char used;              /* 0x00 */
    char pad1;
    char stat;              /* 0x02: 0 stop, 1 done, 2 reading, 3 error */
    char pad3;
    long pad4;
    void *buf;              /* 0x08 */
    long dstat;             /* 0x0C: the command block's state */
    long sct_len;           /* 0x10 */
    long fsize;             /* 0x14 */
    long fsct;              /* 0x18 */
    long pos;               /* 0x1C */
    long tr_size;           /* 0x20 */
    long rq_sct;            /* 0x24 */
    DVDFileInfo finfo;      /* 0x28 */
} GcciHn;

typedef struct GcciStat {
    long dstat;             /* the last command-block state seen */
    char stat;              /* the last handle state set */
    long cancel;            /* inside DVDCancel */
} GcciStat;

s32 fn_8037C548(DVDCommandBlock *block); /* DVD: command block state */

// lbl_80517928: gcci build
static const char lbl_80517928[] = "\nGCCI Ver.1.09 Build:Feb 28 2005 15:48:31\n";

// lbl_805C0AF8: gcci stat
static GcciStat lbl_805C0AF8;
// lbl_805C0B04: gcci err obj
static void *lbl_805C0B04;
// lbl_805C0B08: gcci err func
static GcciErrFunc lbl_805C0B08;
// lbl_805C0B0C: gcci hn
static GcciHn lbl_805C0B0C[40];
// lbl_805C1AAC: gcci build ptr
static const char *volatile lbl_805C1AAC;
// lbl_805C1AB0: gcci root
extern char lbl_805C1AB0[256];
// lbl_80568F70: gcci sync
extern long lbl_80568F70;

#define GCCI_ERR(msg, hn)                                                                       \
    if (lbl_805C0B08 != 0) {                                                                   \
        lbl_805C0B08(lbl_805C0B04, (msg), (hn));                                               \
    }

#define GCCI_SET_STAT(hn, s)                                                                    \
    (hn)->stat = (s);                                                                           \
    lbl_805C0AF8.stat = (s);

/* OSTicksToMilliseconds(OSGetTick()), with the timer clock read from the boot info. */
#define GCCI_MS() (OSGetTick() / ((*(u32 *)0x800000F8 / 4) / 1000))

/* The command block has ended or been cancelled. */
static inline int gcci_is_end(GcciHn *hn) {
    int ret = 0;
    if (hn->dstat == DVD_STATE_END || hn->dstat == 10) {
        ret = 1;
    }
    return ret;
}

/* Stand-in, not in the game (nothing calls it and the linker drops it). GC/2.7 lays .bss out in
 * the order the variables are first used, and retail has them in the order they are declared
 * here, which the first functions do not use them in; the uses below put them back in place. */
void gcci_bss_order(void) {
    lbl_805C0AF8.dstat = 0;
    lbl_805C0B04 = 0;
    lbl_805C0B08 = 0;
    lbl_805C0B0C[0].used = 0;
    lbl_805C1AAC = 0;
}

/* The asynchronous read's callback. */
void fn_803CCA88(s32 result, DVDFileInfo *finfo) {
}

/* Number of bytes transferred. */
long fn_803CCA8C(GcciHn *hn) {
    if (hn == 0) {
        GCCI_ERR("E0092912:handl is null.", 0);
        return 0;
    }
    return hn->tr_size;
}

/* Sets the sector length. */
void fn_803CCAEC(GcciHn *hn, long sct_len) {
    long ofs;
    if (hn == 0) {
        GCCI_ERR("E0040302:handl is null.", 0);
        return;
    }
    if (hn->sct_len % 32 != 0) {
        GCCI_ERR("E0040303:invalidate size.", 0);
        return;
    }
    ofs = hn->pos * hn->sct_len;
    hn->sct_len = sct_len;
    hn->fsct = (hn->fsize + (hn->sct_len - 1)) / hn->sct_len;
    hn->pos = ofs / hn->sct_len;
    hn->tr_size = hn->rq_sct * sct_len;
}

/* Sector length. */
long fn_803CCBD0(GcciHn *hn) {
    if (hn == 0) {
        GCCI_ERR("E0040301:handl is null.", 0);
        return 0;
    }
    return hn->sct_len;
}

/* Status. */
long fn_803CCC30(GcciHn *hn) {
    if (hn == 0) {
        GCCI_ERR("E0092912:handl is null.", 0);
        return 0;
    }
    return hn->stat;
}

/* Stops the transfer: cancels the command and waits up to two seconds for it to end. */
static inline void gcci_stop(void *obj) {
    GcciHn *hn = obj;
    unsigned long start;
    unsigned long now;
    unsigned long dt;
    s32 ret;
    if (hn == 0) {
        GCCI_ERR("E0092912:handl is null.", 0);
        return;
    }
    if (hn->stat == 1 || hn->stat == 0) {
        return;
    }
    fn_8037C548(&hn->finfo.cb);
    DVDGetDriveStatus();
    lbl_805C0AF8.cancel = 1;
    ret = fn_8037C91C(&hn->finfo.cb);
    lbl_805C0AF8.cancel = 0;
    if (ret < 0) {
        GCCI_ERR("E0092917:DVDCancel failed.", hn);
        return;
    }
    start = GCCI_MS();
    while (!gcci_is_end(hn)) {
        hn->dstat = fn_8037C548(&hn->finfo.cb);
        lbl_805C0AF8.dstat = hn->dstat;
        now = GCCI_MS();
        if (now >= start) {
            dt = now - start;
        } else {
            dt = 0xFFFFFFFF - start + now;
        }
        if (dt > 2000) {
            GCCI_ERR("E0092918:DVDCancel time out.", hn);
            break;
        }
    }
    GCCI_SET_STAT(hn, 0);
    fn_8037C548(&hn->finfo.cb);
    DVDGetDriveStatus();
}

/* Stop (the same body as gcci_stop). */
void fn_803CCC94(void *obj) {
    GcciHn *hn = obj;
    unsigned long start;
    unsigned long now;
    unsigned long dt;
    s32 ret;
    if (hn == 0) {
        GCCI_ERR("E0092912:handl is null.", 0);
        return;
    }
    if (hn->stat == 1 || hn->stat == 0) {
        return;
    }
    fn_8037C548(&hn->finfo.cb);
    DVDGetDriveStatus();
    lbl_805C0AF8.cancel = 1;
    ret = fn_8037C91C(&hn->finfo.cb);
    lbl_805C0AF8.cancel = 0;
    if (ret < 0) {
        GCCI_ERR("E0092917:DVDCancel failed.", hn);
        return;
    }
    start = GCCI_MS();
    while (!gcci_is_end(hn)) {
        hn->dstat = fn_8037C548(&hn->finfo.cb);
        lbl_805C0AF8.dstat = hn->dstat;
        now = GCCI_MS();
        if (now >= start) {
            dt = now - start;
        } else {
            dt = 0xFFFFFFFF - start + now;
        }
        if (dt > 2000) {
            GCCI_ERR("E0092918:DVDCancel time out.", hn);
            break;
        }
    }
    GCCI_SET_STAT(hn, 0);
    fn_8037C548(&hn->finfo.cb);
    DVDGetDriveStatus();
}

static inline int gcci_is_idle(GcciHn *hn) {
    int ret = 0;
    if (hn->stat == 1 || hn->stat == 0) {
        ret = 1;
    }
    return ret;
}

static inline int gcci_is_reading(void) {
    int i;
    for (i = 0; i < 40; i++) {
        if (lbl_805C0B0C[i].used == 1 && lbl_805C0B0C[i].stat == 2) {
            return 1;
        }
    }
    return 0;
}

/* One step of the server for one handle: polls its command block. */
static inline void gcci_exec_hn(GcciHn *hn) {
    size_t over;
    long len;
    char *p;
    if (hn->used == 1 && hn->stat == 2) {
        hn->dstat = fn_8037C548(&hn->finfo.cb);
        lbl_805C0AF8.dstat = hn->dstat;
        switch (hn->dstat) {
        case DVD_STATE_FATAL_ERROR:
            GCCI_SET_STAT(hn, 3);
            break;
        case DVD_STATE_END:
            len = hn->rq_sct * hn->sct_len;
            DCInvalidateRange(hn->buf, len);
            hn->tr_size = len;
            hn->pos += hn->rq_sct;
            if (hn->pos * hn->sct_len > hn->fsize) {
                over = hn->pos * hn->sct_len - hn->fsize;
                p = (char *)hn->buf + hn->tr_size - over;
                memset(p, 0, over);
                DCStoreRange(p, over);
            }
            GCCI_SET_STAT(hn, 1);
            break;
        case 10:
            len = fn_8037A44C(&hn->finfo);
            DCInvalidateRange(hn->buf, len);
            hn->tr_size = hn->sct_len * (len / hn->sct_len);
            hn->pos = hn->pos + len / hn->sct_len;
            GCCI_SET_STAT(hn, 0);
            break;
        }
    }
}

/* One step of the server: polls every handle that reads. */
static inline void gcci_exec_all(void) {
    int i;
    for (i = 0; i < 40; i++) {
        gcci_exec_hn(&lbl_805C0B0C[i]);
    }
}

/* gcCiReqRd: reads up to `nsct` sectors into `buf`. */
long gcCiReqRd(void *obj, long nsct, void *buf) {
    GcciHn *hn = obj;
    int i;
    long ofs;
    long len;
    if (hn == 0) {
        GCCI_ERR("E0092912:handl is null.", 0);
        return 0;
    }
    if (nsct < 0) {
        GCCI_ERR("E0092913:nsct < 0.(gcCiReqRd)", hn);
        return 0;
    }
    if (buf == 0) {
        GCCI_ERR("E0092914:buf is null.(gcCiReqRd)", hn);
        return 0;
    }
    if (!gcci_is_idle(hn)) {
        return 0;
    }
    if (!gcci_is_end(hn)) {
        return 0;
    }
    if (gcci_is_reading()) {
        return 0;
    }
    if (nsct == 0) {
        GCCI_SET_STAT(hn, 1);
        return 0;
    }
    hn->tr_size = 0;
    hn->buf = buf;
    hn->rq_sct = nsct;
    gcci_exec_all();
    ofs = hn->pos * hn->sct_len;
    len = hn->rq_sct * hn->sct_len;
    if (ofs + len > hn->fsize) {
        len = hn->fsize - ofs;
        if (len < 0) {
            GCCI_SET_STAT(hn, 1);
            return nsct;
        }
    }
    len = (len + 31) & ~31;
    DCInvalidateRange(buf, len);
    if (lbl_80568F70 == 0) {
        i = fn_8037A0BC(&hn->finfo, buf, len, ofs, fn_803CCA88, 2);
    } else {
        i = fn_8037A1AC(&hn->finfo, buf, len, ofs, 2);
    }
    if (i == 0) {
        return 0;
    }
    GCCI_SET_STAT(hn, 2);
    return hn->rq_sct;
}

/* Position in sectors. */
long fn_803CD25C(GcciHn *hn) {
    if (hn == 0) {
        GCCI_ERR("E0092912:handl is null.", 0);
        return 0;
    }
    return hn->pos;
}

/* Seek: `org` 0 = from the start, 1 = from the current position, 2 = from the end. */
long fn_803CD2BC(GcciHn *hn, long ofs, long org) {
    if (hn == 0) {
        GCCI_ERR("E0092912:handl is null.", 0);
        return 0;
    }
    if (org == 0) {
        hn->pos = ofs;
    } else if (org == 2) {
        hn->pos = hn->fsct + ofs;
    } else if (org == 1) {
        hn->pos = hn->pos + ofs;
    }
    hn->pos = (hn->pos < hn->fsct) ? hn->pos : hn->fsct;
    hn->pos = (hn->pos > 0) ? hn->pos : 0;
    return hn->pos;
}

/* Close. */
void fn_803CD388(void *obj) {
    GcciHn *hn = obj;
    if (hn == 0) {
        return;
    }
    gcci_stop(obj);
    fn_80379D20(&hn->finfo);
    hn->used = 0;
    memset(hn, 0, sizeof(GcciHn));
}

static inline GcciHn *gcci_search_free(void) {
    GcciHn *hn = 0;
    int i;
    for (i = 0; i < 40; i++) {
        if (lbl_805C0B0C[i].used == 0) {
            hn = &lbl_805C0B0C[i];
            break;
        }
    }
    return hn;
}

/* The root directory and the name, with backslashes turned into slashes. */
static inline void gcci_make_path(char *path, const char *fname) {
    unsigned long n;
    unsigned long i;
    strcpy(path, lbl_805C1AB0);
    strcat(path, fname);
    n = strlen(path);
    for (i = 0; i < n; i++) {
        if (path[i] == '\\') {
            path[i] = '/';
        }
    }
}

/* gcCiOpen. */
GcciHn *gcCiOpen(const char *fname, void *dir, long rw) {
    GcciHn *hn;
    char path[260];
    unsigned long size;
    if (fname == 0) {
        GCCI_ERR("E0092908:fname is null.(gcCiOpen)", 0);
        return 0;
    }
    if (rw != 0) {
        GCCI_ERR("E0092909:rw is illigal.(gcCiOpen)", 0);
        return 0;
    }
    hn = gcci_search_free();
    if (hn == 0) {
        GCCI_ERR("E0092910:not enough handle resource.(gcCiOpen)", 0);
        return 0;
    }
    gcci_make_path(path, fname);
    if (!fn_80379C58(path, &hn->finfo)) {
        GCCI_ERR("E0092911:DVDOpen fail.(gcCiOpen)", 0);
        memset(hn, 0, sizeof(GcciHn));
        return 0;
    }
    hn->sct_len = 0x800;
    size = hn->finfo.length;
    if (size & 0x80000000) {
        size = 0x7FFFFFFF;
    }
    hn->fsize = size;
    hn->fsct = (hn->fsize + (hn->sct_len - 1)) / hn->sct_len;
    hn->pos = 0;
    hn->buf = 0;
    hn->rq_sct = 0;
    hn->tr_size = 0;
    hn->stat = 0;
    hn->used = 1;
    return hn;
}

/* gcCiGetFileSize. */
long gcCiGetFileSize(const char *fname) {
    DVDFileInfo finfo;
    char path[260];
    unsigned long size;
    if (fname == 0) {
        GCCI_ERR("E0092901:fname is null.(gcCiGetFileSize)", 0);
        return 0;
    }
    gcci_make_path(path, fname);
    if (!fn_80379C58(path, &finfo)) {
        GCCI_ERR("E0040201:can't open a file.(gcCiGetFileSize)", 0);
        return 0;
    }
    size = finfo.length;
    if (size & 0x80000000) {
        size = 0x7FFFFFFF;
    }
    if (!fn_80379D20(&finfo)) {
        GCCI_ERR("E0040202:can't close a file.(gcCiGetFileSize)", 0);
        return 0;
    }
    return size;
}

/* Sets the error callback. */
void fn_803CD8C0(GcciErrFunc func, void *obj) {
    lbl_805C0B08 = func;
    lbl_805C0B04 = obj;
}

/* Server function: polls every handle that reads. */
void fn_803CD8D4(void) {
    int i;
    for (i = 0; i < 40; i++) {
        gcci_exec_hn(&lbl_805C0B0C[i]);
    }
}

// lbl_80568F08: gcci vtbl
static void *lbl_80568F08[26] = {
    fn_803CD8D4, fn_803CD8C0, gcCiGetFileSize, 0, gcCiOpen, fn_803CD388, fn_803CD2BC, fn_803CD25C,
    gcCiReqRd, 0, fn_803CCC94, fn_803CCC30, fn_803CCBD0, fn_803CCAEC, fn_803CCA8C, 0,
    0, 0, 0, 0, 0, 0, 0, 0,
    0, 0,
};


#pragma explicit_zero_data on
long lbl_80568F70 = 0;
#pragma explicit_zero_data reset

/* Initialises the device and returns its interface table. */
void **fn_803CDA4C(void) {
    lbl_805C1AAC = lbl_805C1AAC;
    memset(lbl_805C1AB0, 0, sizeof(lbl_805C1AB0));
    lbl_805C0B08 = 0;
    lbl_805C0B04 = 0;
    memset(&lbl_805C0AF8, 0, sizeof(lbl_805C0AF8));
    return lbl_80568F08;
}

/* Switches between asynchronous (0) and synchronous reads. */
void fn_803CDAB8(long a, long b, long c, long sync) {
    lbl_80568F70 = sync;
}

/* The root directory of the names opened. */
char lbl_805C1AB0[256];
