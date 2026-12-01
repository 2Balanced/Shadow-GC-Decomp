/* CRI ADX: ADXSTM, the stream reader that fills a stream joint from a file system handle,
 * 0x803BF880-0x803C0A90 (rodata 0x805150A8-0x805150D8, data 0x80568C48-0x80568C58, bss
 * 0x805AA608-0x805AB520): forty handles of 0x60 bytes, their server, and the state machine
 * (adxstmf_stat_exec, named by its own message). The stop sequence and the end of a stop are
 * helpers expanded where retail has them; the server loop is a helper of its own (written in
 * place GC/2.7 swaps the counter's and the table pointer's saved registers). The two wrappers
 * fn_803C0744 and fn_803C09D8 are compiled with '#pragma dont_inline on': retail calls the destroy
 * and the create from them, which GC/2.7's automatic inlining would expand. Other functions keep
 * their fn_ symbols. The flag bytes are plain char: GC/2.7 compares them with cmpwi and no extsb.
 * Matching (wave 47): the create's handle search keeps a second counter j and forms the handle
 * as a byte offset j * sizeof(AdxStmObj) (an unsigned product, which GC/2.7 strength-reduces to
 * retail's running offset beside the table base), stepping j before i. */
#include "CRI/c1.h"

extern void *memset(void *dst, int val, u32 n);
extern void fn_803BC218(void);
extern void fn_803BC1F8(void);
extern void fn_803BD190(void);
extern void fn_803C7130(void);
extern void cvFsStopTr(void *fs);
extern void fn_803CBC9C(void);
extern void fn_803CBC0C(void);
extern s32 fn_803CAF68(s32 *lock);
extern void fn_803BD01C(const char *msg1, const char *msg2);
extern void fn_803CAEE4(SjChunk *src, s32 len, SjChunk *head, SjChunk *rest);
extern void *cvFsOpen(const char *fname, void *dir, s32 mode);
extern void cvFsClose(void *fs);
extern s32 cvFsSeek(void *fs, s32 ofs, s32 whence);
extern s32 cvFsTell(void *fs);
extern s32 cvFsGetFileSize(const char *fname);
extern s32 cvFsGetStat(void *fs);
extern s32 cvFsReqRd(void *fs, s32 nsct, void *buf);

#define ADXSTM_MIN(a, b) (((a) < (b)) ? (a) : (b))

typedef struct AdxStmObj {
    char used;          /* 0x00 */
    char stat;          /* 0x01 */
    char f02;           /* 0x02 */
    u8 f03;           /* 0x03 */
    SJ sj;            /* 0x04 */
    void *fs;         /* 0x08 */
    s32 f0c;          /* 0x0C */
    s32 f10;          /* 0x10 */
    s32 f14;          /* 0x14 */
    s32 f18;          /* 0x18 */
    s32 f1c;          /* 0x1C */
    s32 f20;          /* 0x20 */
    SjChunk ck;       /* 0x24: the chunk being read */
    s32 f2c;          /* 0x2C */
    s32 f30;          /* 0x30 */
    s32 f34;          /* 0x34 */
    void (*f38)(s32 obj); /* 0x38 */
    s32 f3c;          /* 0x3C */
    s32 f40;          /* 0x40 */
    char f44;         /* 0x44 */
    s8 f45;           /* 0x45 */
    s8 f46;           /* 0x46 */
    char f47;           /* 0x47 */
    char f48;           /* 0x48 */
    char f49;           /* 0x49 */
    u8 pad4a[2];
    s32 f4c;          /* 0x4C */
    char *f50;        /* 0x50: file name */
    void *f54;          /* 0x54 */
    s32 f58;          /* 0x58 */
    u32 f5c;          /* 0x5C */
} AdxStmObj;

s32 lbl_805AA608 = 0;
s32 lbl_805AA60C = 0;
s32 lbl_805AA610 = 0;
s32 lbl_805AA614 = 0;
s32 lbl_805AA618 = 0;
AdxStmObj lbl_805AA61C[40];

/* The handle ranges: the small reads, then the start and count of the large ones. */
s32 lbl_80568C48[4] = {24, 24, 16, 0};

static void adxstm_stop(AdxStmObj *stm) {
    if (stm->stat == 2 && stm->f02 == 1) {
        stm->f48 = 1;
        if (stm->f47 == 1) {
            stm->f47 = 0;
        }
    } else {
        stm->stat = 1;
    }
}

void fn_803BF880(AdxStmObj *stm, SJ sj) {
    stm->sj = sj;
    fn_803BC218();
    stm->f40 = sj->vtbl->f24(sj, 0) + sj->vtbl->f24(sj, 1);
    fn_803BC1F8();
    stm->f1c = stm->f18 = stm->f40;
}

void fn_803BF910(AdxStmObj *stm, u8 v) {
    stm->f44 = v;
}

s32 fn_803BF918(AdxStmObj *stm, s32 v) {
    stm->f2c = v;
    return 1;
}

s32 fn_803BF924(AdxStmObj *stm, s32 a, s32 b) {
    stm->f1c = a;
    stm->f18 = b;
    return 1;
}

void fn_803BF934(void) {
    fn_803C7130();
}

void adxstmf_stat_exec(AdxStmObj *stm);

/* The server loop over the handles, a helper of its own: written in place, GC/2.7 swaps the
 * counter's and the table pointer's saved registers. */
static void adxstm_exec_all(void) {
    s32 i;

    for (i = 0; i < 40; i++) {
        if (lbl_805AA61C[i].used == 1) {
            adxstmf_stat_exec(&lbl_805AA61C[i]);
        }
    }
}

void fn_803BF954(void) {
    if (fn_803CAF68(&lbl_805AA610) != 0) {
        adxstm_exec_all();
        lbl_805AA610 = 0;
    }
}

void fn_803BFBD4(AdxStmObj *stm);

void adxstmf_stat_exec(AdxStmObj *stm) {
    void *fs;
    s32 nsct;
    s32 size;

    if (stm->f02 == 0) {
        if (stm->f48 == 1) {
            stm->f48 = 0;
            if (stm->f47 == 0) {
                stm->stat = 1;
            }
        }
        if (stm->f46 == 1) {
            fs = stm->fs;
            if (fs != NULL) {
                stm->fs = NULL;
                cvFsClose(fs);
            }
            stm->f46 = 0;
            stm->f49 = 0;
        }
        fn_803CBC9C();
        if (stm->f45 == 1) {
            stm->f49 = 1;
            fn_803CBC0C();
            if (stm->fs == NULL) {
                if ((stm->fs = cvFsOpen(stm->f50, stm->f54, 0)) == NULL) {
                    fn_803BD01C("E02110501 adxstmf_stat_exec: can't open ", stm->f50);
                    stm->stat = 4;
                    stm->f49 = 0;
                    stm->f45 = 0;
                    return;
                }
                cvFsSeek(stm->fs, 0, 2);
                nsct = cvFsTell(stm->fs);
                if (stm->f54 == NULL) {
                    size = cvFsGetFileSize(stm->f50);
                } else {
                    size = nsct << 11;
                }
                cvFsSeek(stm->fs, 0, 0);
                if (stm->f10 == 0x7FFFF800) {
                    stm->f10 = size;
                    stm->f14 = nsct;
                }
                if (stm->f0c > nsct) {
                    stm->f0c = nsct;
                }
                if (stm->f14 + stm->f0c > nsct) {
                    stm->f14 = nsct - stm->f0c;
                    stm->f10 = stm->f14 << 11;
                }
                stm->f58 = 0;
                if (stm->f58 > stm->f14) {
                    stm->f58 = stm->f14;
                }
                stm->f45 = 0;
            }
        } else {
            fn_803CBC0C();
        }
        if (stm->f47 == 1) {
            stm->f47 = 0;
        }
    }
    if (stm->stat == 2 && stm->f49 == 1) {
        fn_803BFBD4(stm);
    }
}

/* A failed read: counted, and the stream fails after too many in a row. */
static void adxstm_rd_error(AdxStmObj *stm) {
    if (lbl_805AA614 >= 0 && stm->f4c > lbl_805AA614) {
        stm->stat = 4;
    } else if (stm->f4c < 0x7FFFFFFF) {
        stm->f4c++;
    }
}

void fn_803BFBD4(AdxStmObj *stm) {
    SJ sj = stm->sj;
    SjChunk head;
    SjChunk rest;
    SjChunk ck;
    s32 stat;
    s32 n;
    s32 t;
    s32 u;

    stat = cvFsGetStat(stm->fs);
    fn_803CBC9C();
    if (stm->f02 == 1) {
        if (stat == 1) {
            stm->f02 = 0;
            fn_803CBC0C();
            n = stm->f20 << 11;
            fn_803CAEE4(&stm->ck, n, &head, &rest);
            sj->vtbl->f20(sj, 1, &head);
            sj->vtbl->f1c(sj, 0, &rest);
            stm->f58 += stm->f20;
            stm->f34 += n;
            stm->ck.data = NULL;
            stm->ck.len = 0;
            n = stm->f14;
            if (stm->f58 == stm->f30 && stm->f38 != NULL) {
                stm->f38(stm->f3c);
            }
            if (stm->f58 >= n) {
                stm->stat = 3;
            } else if ((u32)stm->f34 >> 11 >= stm->f5c && stm->f5c < 0xFFFFF) {
                stm->stat = 3;
            }
            stm->f4c = 0;
        } else if (stat == 3) {
            stm->f02 = 0;
            fn_803CBC0C();
            sj->vtbl->f1c(sj, 0, &stm->ck);
            stm->ck.data = NULL;
            stm->ck.len = 0;
            adxstm_rd_error(stm);
        } else {
            fn_803CBC0C();
        }
        return;
    }
    stm->f02 = 1;
    stm->ck.data = NULL;
    stm->ck.len = 0;
    fn_803CBC0C();
    if (stm->f44 == 1 || stm->f48 == 1) {
        stm->f02 = 0;
        return;
    }
    if (stm->f14 == 0) {
        stm->f02 = 0;
        stm->f20 = 0;
        stm->stat = 3;
        return;
    }
    if (sj == NULL || sj->vtbl == NULL) {
        stm->f02 = 0;
        lbl_805AA618++;
        return;
    }
    if (stm->f40 - sj->vtbl->f24(sj, 0) >= stm->f1c) {
        stm->f02 = 0;
        return;
    }
    sj->vtbl->f18(sj, 0, stm->f18, &ck);
    n = ck.len / 2048;
    if (n < stm->f30 - stm->f58) {
        t = n;
    } else {
        t = stm->f30 - stm->f58;
    }
    u = stm->f14 - stm->f58;
    if (t < u) {
        u = t;
    }
    n = stm->f2c;
    if (u < n) {
        n = u;
    }
    cvFsSeek(stm->fs, stm->f0c + stm->f58, 0);
    if (stm->f5c != 0xFFFFF) {
        t = stm->f5c - stm->f34 / 2048;
        if (n < t) {
            t = n;
        }
        n = t;
    }
    stm->f20 = cvFsReqRd(stm->fs, n, ck.data);
    stm->ck.data = ck.data;
    stm->ck.len = ck.len;
    if (stm->f20 <= 0) {
        sj->vtbl->f1c(sj, 0, &stm->ck);
        stm->ck.data = NULL;
        stm->ck.len = 0;
        stm->f02 = 0;
        if (cvFsGetStat(stm->fs) == 3) {
            adxstm_rd_error(stm);
        }
    }
}

void fn_803BFFF0(AdxStmObj *stm, s32 v) {
    if (v >= 0) {
        stm->f30 = v;
    } else {
        stm->f30 = stm->f14;
    }
}

void fn_803C000C(AdxStmObj *stm, void (*a)(s32 obj), s32 b) {
    stm->f38 = a;
    stm->f3c = b;
}

void fn_803C0018(AdxStmObj *stm) {
    if (stm->fs != NULL && stm->f46 == 0) {
        cvFsStopTr(stm->fs);
    }
    fn_803CBC9C();
    stm->stat = 1;
    stm->f02 = 0;
    stm->ck.data = NULL;
    fn_803CBC0C();
    fn_803CBC9C();
    adxstm_stop(stm);
    fn_803CBC0C();
    do {
        fn_803BD190();
    } while (stm->stat != 1 || stm->ck.data != NULL);
}

void fn_803C00DC(AdxStmObj *stm) {
    fn_803CBC9C();
    adxstm_stop(stm);
    fn_803CBC0C();
}

s32 fn_803C014C(AdxStmObj *stm, s32 n) {
    fn_803BC218();
    stm->f34 = 0;
    stm->f4c = 0;
    if (stm->f14 == 0) {
        stm->stat = 3;
    } else {
        stm->stat = 2;
    }
    stm->f02 = 0;
    stm->ck.data = NULL;
    stm->ck.len = 0;
    stm->f47 = 1;
    stm->f5c = n;
    fn_803BC1F8();
    return 1;
}

s32 fn_803C01D4(AdxStmObj *stm) {
    fn_803BC218();
    stm->f34 = 0;
    stm->f4c = 0;
    if (stm->f14 == 0) {
        stm->stat = 3;
    } else {
        stm->stat = 2;
    }
    stm->f02 = 0;
    stm->ck.data = NULL;
    stm->ck.len = 0;
    stm->f47 = 1;
    stm->f5c = 0xFFFFF;
    fn_803BC1F8();
    return 1;
}

s32 fn_803C0258(AdxStmObj *stm) {
    if (stm->fs != NULL) {
        return stm->f58;
    }
    return 0;
}

s32 fn_803C0274(AdxStmObj *stm, s32 n) {
    stm->f58 = n;
    if (stm->f58 > stm->f14) {
        stm->f58 = stm->f14;
    }
    return stm->f58;
}

s32 fn_803C0294(AdxStmObj *stm) {
    return stm->stat;
}

/* The end of a stop: closes the file at the next server pass and cancels a pending open. */
static void adxstm_term(AdxStmObj *stm) {
    fn_803CBC9C();
    adxstm_stop(stm);
    fn_803CBC0C();
    fn_803CBC9C();
    if (stm->f49 == 1) {
        stm->f46 = 1;
    }
    stm->f45 = 0;
    fn_803CBC0C();
}

void fn_803C02A0(AdxStmObj *stm) {
    fn_803C0018(stm);
    adxstm_term(stm);
    for (;;) {
        if (stm->f49 == 0) {
            break;
        }
        fn_803BD190();
    }
}

void fn_803C03E4(AdxStmObj *stm) {
    adxstm_term(stm);
}

void fn_803C0478(AdxStmObj *stm, char *a, void *b, s32 c, s32 d) {
    fn_803CBC9C();
    stm->f0c = c;
    stm->f10 = d << 11;
    stm->f14 = d;
    stm->f50 = a;
    stm->f54 = b;
    stm->f45 = 1;
    fn_803CBC0C();
    do {
        fn_803BD190();
    } while (stm->f45 != 0);
}

void fn_803C04E8(AdxStmObj *stm, char *a, void *b, s32 c, s32 d) {
    fn_803CBC9C();
    stm->f0c = c;
    stm->f10 = d << 11;
    stm->f14 = d;
    stm->f50 = a;
    stm->f54 = b;
    stm->f45 = 1;
    fn_803CBC0C();
}

void fn_803C0548(AdxStmObj *stm) {
    if (stm != NULL) {
        fn_803C0018(stm);
        fn_803C02A0(stm);
        stm->used = 0;
        memset(stm, 0, sizeof(AdxStmObj));
    }
}

/* Retail calls the destroy and the create from these two entry points; GC/2.7's automatic
 * inlining would expand them, so inlining is off for the two wrappers. */
#pragma dont_inline on
void fn_803C0744(AdxStmObj *stm) {
    fn_803C0548(stm);
}
#pragma dont_inline reset

static AdxStmObj *adxstm_alloc(SJ sj, s32 start, s32 num, s32 small) {
    AdxStmObj *stm = NULL;
    s32 i;
    s32 j;

    for (i = 0, j = start; i < num; j++, i++) {
        stm = (AdxStmObj *)((char *)lbl_805AA61C + j * sizeof(AdxStmObj));
        if (stm->used == 0) {
            break;
        }
    }
    if (i == num) {
        return NULL;
    }
    fn_803BC218();
    stm->stat = 1;
    stm->f02 = 0;
    stm->sj = sj;
    stm->fs = NULL;
    stm->f0c = 0;
    stm->f10 = 0;
    stm->f14 = 0;
    stm->f2c = 0x200;
    stm->f58 = 0;
    stm->f5c = 0xFFFFF;
    stm->f30 = stm->f14;
    if (stm->sj != NULL) {
        stm->f40 = sj->vtbl->f24(sj, 0) + sj->vtbl->f24(sj, 1);
        stm->f1c = stm->f18 = stm->f40;
    }
    stm->f44 = 0;
    stm->used = 1;
    fn_803BC1F8();
    stm->f03 = small;
    return stm;
}

AdxStmObj *fn_803C0764(SJ sj, s32 n) {
    s32 *tbl = lbl_80568C48;

    if (n < 0x100) {
        return adxstm_alloc(sj, lbl_805AA60C, tbl[0], 1);
    }
    return adxstm_alloc(sj, tbl[1], tbl[2], 0);
}

#pragma dont_inline on
AdxStmObj *fn_803C09D8(SJ sj, s32 n) {
    return fn_803C0764(sj, n);
}
#pragma dont_inline reset

void fn_803C09F8(void) {
    if (--lbl_805AA608 == 0) {
        memset(lbl_805AA61C, 0, sizeof(lbl_805AA61C));
    }
}

s32 fn_803C0A40(void) {
    if (++lbl_805AA608 == 1) {
        memset(lbl_805AA61C, 0, sizeof(lbl_805AA61C));
    }
    return 1;
}
