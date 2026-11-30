/* CRI ADX: ADXSTM, the stream reader that fills a stream joint from a file system handle,
 * 0x803BF880-0x803C0A90 (rodata 0x805150A8-0x805150D8, data 0x80568C48-0x80568C58, bss
 * 0x805AA608-0x805AB520): forty handles of 0x60 bytes, their server, and the state machine
 * (adxstmf_stat_exec, named by its own message). The stop sequence is a helper expanded in three
 * functions. Functions keep their fn_ symbols.
 * NonMatching: fn_803BF9D0, fn_803BFBD4, fn_803C02A0, fn_803C0548 and fn_803C0764 (the reading
 * paths, the create and the destroy) are not written yet; fn_803BF954 is 2 rows off (retail
 * computes the table address straight into the saved register; every loop form tried copies it
 * through r0). The flag bytes are plain char: GC/2.7 compares them with cmpwi and no extsb. */
#include "CRI/c1.h"

extern void *memset(void *dst, int val, u32 n);
extern void fn_803BC218(void);
extern void fn_803BC1F8(void);
extern void fn_803BD190(void);
extern void fn_803C7130(void);
extern void fn_803C7198(void *fs);
extern void fn_803CBC9C(void);
extern void fn_803CBC0C(void);
extern s32 fn_803CAF68(s32 *lock);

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
    void *f24;        /* 0x24 */
    s32 f28;          /* 0x28 */
    s32 f2c;          /* 0x2C */
    s32 f30;          /* 0x30 */
    s32 f34;          /* 0x34 */
    s32 f38;          /* 0x38 */
    s32 f3c;          /* 0x3C */
    s32 f40;          /* 0x40 */
    u8 f44;           /* 0x44 */
    s8 f45;           /* 0x45 */
    s8 f46;           /* 0x46 */
    char f47;           /* 0x47 */
    char f48;           /* 0x48 */
    char f49;           /* 0x49 */
    u8 pad4a[2];
    s32 f4c;          /* 0x4C */
    s32 f50;          /* 0x50 */
    s32 f54;          /* 0x54 */
    s32 f58;          /* 0x58 */
    s32 f5c;          /* 0x5C */
} AdxStmObj;

s32 lbl_805AA608 = 0;
s32 lbl_805AA60C = 0;
s32 lbl_805AA610 = 0;
s32 lbl_805AA614 = 0;
s32 lbl_805AA618 = 0;
AdxStmObj lbl_805AA61C[40];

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

void fn_803BF9D0(AdxStmObj *stm);

void fn_803BF954(void) {
    s32 i;
    AdxStmObj *stm;

    if (fn_803CAF68(&lbl_805AA610) != 0) {
        stm = lbl_805AA61C;
        for (i = 0; i < 40; i++, stm++) {
            if (stm->used == 1) {
                fn_803BF9D0(stm);
            }
        }
        lbl_805AA610 = 0;
    }
}

void fn_803BFFF0(AdxStmObj *stm, s32 v) {
    if (v >= 0) {
        stm->f30 = v;
    } else {
        stm->f30 = stm->f14;
    }
}

void fn_803C000C(AdxStmObj *stm, s32 a, s32 b) {
    stm->f38 = a;
    stm->f3c = b;
}

void fn_803C0018(AdxStmObj *stm) {
    if (stm->fs != NULL && stm->f46 == 0) {
        fn_803C7198(stm->fs);
    }
    fn_803CBC9C();
    stm->stat = 1;
    stm->f02 = 0;
    stm->f24 = NULL;
    fn_803CBC0C();
    fn_803CBC9C();
    adxstm_stop(stm);
    fn_803CBC0C();
    do {
        fn_803BD190();
    } while (stm->stat != 1 || stm->f24 != NULL);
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
    stm->f24 = NULL;
    stm->f28 = 0;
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
    stm->f24 = NULL;
    stm->f28 = 0;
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

void fn_803C03E4(AdxStmObj *stm) {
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

void fn_803C0478(AdxStmObj *stm, s32 a, s32 b, s32 c, s32 d) {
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

void fn_803C04E8(AdxStmObj *stm, s32 a, s32 b, s32 c, s32 d) {
    fn_803CBC9C();
    stm->f0c = c;
    stm->f10 = d << 11;
    stm->f14 = d;
    stm->f50 = a;
    stm->f54 = b;
    stm->f45 = 1;
    fn_803CBC0C();
}

void fn_803C0548(AdxStmObj *stm);

void fn_803C0744(AdxStmObj *stm) {
    fn_803C0548(stm);
}

void fn_803C0764(AdxStmObj *stm);

void fn_803C09D8(AdxStmObj *stm) {
    fn_803C0764(stm);
}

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
