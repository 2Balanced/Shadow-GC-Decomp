/* CRI ADX: ADXSJD, the ADX decoder that reads from and writes to stream joints,
 * 0x803B6464-0x803B7808 (rodata 0x805145E0-0x80514668, bss 0x805A64B0-0x805A6F38): sixteen
 * handles of 0xA8 bytes, each wrapping an ADXB decoder (adxb.c); accessors that forward to the
 * decoder while a header has been decoded, the server, the header preparation (adxsjd_decode_prep)
 * and the decode loop, and the init and shutdown. Functions keep their fn_ symbols.
 * NonMatching: fn_803B67C0, fn_803B6C6C, fn_803B6F84, fn_803B707C and fn_803B74C8 (the decode
 * paths) are not written yet. */
#include "CRI/c1.h"

extern void *memset(void *dst, int val, u32 n);
extern void fn_803BC218(void);
extern void fn_803BC1F8(void);
extern void fn_803BBA60(void);
extern void fn_803BB7F8(ADXB adxb);
extern void fn_803BA81C(ADXB adxb);
extern void fn_803B8690(ADXB adxb);
extern void fn_803B86F4(ADXB adxb, s32 n);
extern void fn_803B8764(ADXB adxb, s32 n);
extern void fn_803BA904(ADXB adxb);
extern void fn_803BA950(ADXB adxb);
extern s32 fn_803BA99C(ADXB adxb, s32 ch);
extern s32 fn_803BA9AC(ADXB adxb);
extern s32 fn_803BA9B4(ADXB adxb);
extern s32 fn_803BA9BC(ADXB adxb);
extern s32 fn_803BA9C4(ADXB adxb);
extern s32 fn_803BA9CC(ADXB adxb);
extern s32 fn_803BA9E4(ADXB adxb);
extern s32 fn_803BA9EC(ADXB adxb);
extern s32 fn_803BA9F4(ADXB adxb);
extern s32 fn_803BA9FC(ADXB adxb);
extern s32 fn_803BAA04(ADXB adxb);
extern s32 fn_803BAA70(ADXB adxb);
extern s32 fn_803BAA98(ADXB adxb);
extern s32 fn_803BAAA0(ADXB adxb);

typedef struct AdxsjdObj {
    s8 used;          /* 0x00 */
    s8 stat;          /* 0x01 */
    s8 f02;           /* 0x02 */
    s8 f03;           /* 0x03 */
    ADXB adxb;        /* 0x04 */
    s32 f08;          /* 0x08 */
    u8 pad0c[0x2C - 0x0C];
    s32 f2c;          /* 0x2C */
    s32 f30;          /* 0x30 */
    s32 f34;          /* 0x34 */
    s32 f38;          /* 0x38 */
    s32 f3c;          /* 0x3C */
    s32 f40;          /* 0x40 */
    s32 f44;          /* 0x44 */
    s32 f48;          /* 0x48 */
    s32 f4c;          /* 0x4C */
    u8 pad50[0x58 - 0x50];
    u8 f58[0x98 - 0x58]; /* 0x58 */
    s32 f98;          /* 0x98 */
    s32 f9c;          /* 0x9C */
    s32 fa0;          /* 0xA0 */
    s32 fa4;          /* 0xA4 */
} AdxsjdObj;

volatile s32 lbl_805A64B0 = 0;
s32 lbl_805A64B4 = 0;
AdxsjdObj lbl_805A64B8[16];

void fn_803B6464(AdxsjdObj *sjd) {
    fn_803BA904(sjd->adxb);
}

void fn_803B6488(AdxsjdObj *sjd) {
    fn_803BA950(sjd->adxb);
}

void *fn_803B64AC(AdxsjdObj *sjd) {
    return sjd->f58;
}

s32 fn_803B64B4(AdxsjdObj *sjd, s32 ch) {
    if (fn_803BA9B4(sjd->adxb) > 0 && (sjd->stat == 2 || sjd->stat == 3)) {
        return fn_803BA99C(sjd->adxb, ch);
    }
    return -0x80;
}

s32 fn_803B6524(AdxsjdObj *sjd) {
    if (fn_803BA9B4(sjd->adxb) > 0 && (sjd->stat == 2 || sjd->stat == 3)) {
        return fn_803BA9AC(sjd->adxb);
    }
    return 0;
}

s32 fn_803B6584(AdxsjdObj *sjd) {
    return fn_803BA9BC(sjd->adxb);
}

s32 fn_803B65A8(AdxsjdObj *sjd) {
    return fn_803BA9C4(sjd->adxb);
}

s32 fn_803B65CC(AdxsjdObj *sjd) {
    if (sjd == NULL) {
        return 0;
    }
    return fn_803BA9CC(sjd->adxb);
}

s32 fn_803B6600(AdxsjdObj *sjd) {
    return fn_803BA9E4(sjd->adxb);
}

s32 fn_803B6624(AdxsjdObj *sjd) {
    return fn_803BA9EC(sjd->adxb);
}

s32 fn_803B6648(AdxsjdObj *sjd) {
    return fn_803BA9F4(sjd->adxb);
}

s32 fn_803B666C(AdxsjdObj *sjd) {
    return fn_803BA9FC(sjd->adxb);
}

s32 fn_803B6690(AdxsjdObj *sjd) {
    return fn_803BAA04(sjd->adxb);
}

s32 fn_803B66B4(AdxsjdObj *sjd) {
    return fn_803BAA70(sjd->adxb);
}

s32 fn_803B66D8(AdxsjdObj *sjd) {
    return fn_803BAA98(sjd->adxb);
}

s32 fn_803B66FC(AdxsjdObj *sjd) {
    return fn_803BAAA0(sjd->adxb);
}

void fn_803B6720(AdxsjdObj *sjd, s32 v) {
    sjd->f44 = v;
}

void fn_803B6728(AdxsjdObj *sjd, s32 v) {
    sjd->f40 = v;
}

void fn_803B6730(AdxsjdObj *sjd, s32 v) {
    sjd->f3c = v;
}

void fn_803B6738(AdxsjdObj *sjd, s32 a, s32 b) {
    sjd->f48 = a;
    sjd->f4c = b;
}

void fn_803B6744(AdxsjdObj *sjd, s32 v) {
    sjd->f9c = v;
}

void fn_803B674C(AdxsjdObj *sjd, s32 v) {
    sjd->f34 = v;
}

s32 fn_803B6754(AdxsjdObj *sjd) {
    return sjd->f2c;
}

s32 fn_803B675C(AdxsjdObj *sjd) {
    return sjd->f30;
}

void fn_803B67C0(AdxsjdObj *sjd);

void fn_803B6764(void) {
    s32 i;

    for (i = 0; i < 16; i++) {
        if (lbl_805A64B8[i].used == 1) {
            fn_803B67C0(&lbl_805A64B8[i]);
        }
    }
}

void fn_803B736C(AdxsjdObj *sjd) {
    fn_803BA81C(sjd->adxb);
    sjd->stat = 0;
}

void fn_803B73A4(AdxsjdObj *sjd) {
    sjd->f98 = 0;
    sjd->f2c = 0;
    sjd->f30 = 0;
    sjd->f34 = 0;
    sjd->f38 = 0x7FFFFFFF;
    sjd->f3c = -1;
    sjd->f40 = 0;
    sjd->f44 = 0;
    sjd->f03 = 0;
    sjd->fa0 = 0;
    sjd->fa4 = 0;
    sjd->stat = 1;
}

void fn_803B73EC(AdxsjdObj *sjd) {
    fn_803B8690(sjd->adxb);
}

void fn_803B7410(AdxsjdObj *sjd, s32 n) {
    sjd->f38 = n;
    fn_803B86F4(sjd->adxb, n);
}

void fn_803B7438(AdxsjdObj *sjd, s32 n) {
    sjd->f08 = n;
    fn_803B8764(sjd->adxb, n);
}

s32 fn_803B7460(AdxsjdObj *sjd) {
    return sjd->stat;
}

void fn_803B746C(AdxsjdObj *sjd) {
    if (sjd != NULL) {
        if (sjd->adxb != NULL) {
            ADXB adxb = sjd->adxb;
            sjd->adxb = NULL;
            fn_803BB7F8(adxb);
        }
        fn_803BC218();
        memset(sjd, 0, sizeof(AdxsjdObj));
        fn_803BC1F8();
    }
}

void fn_803B7760(void) {
    lbl_805A64B0--;
    if (lbl_805A64B0 == 0) {
        memset(lbl_805A64B8, 0, sizeof(lbl_805A64B8));
    }
}

void fn_803B77B0(void) {
    if (lbl_805A64B0 == 0) {
        fn_803BBA60();
        memset(lbl_805A64B8, 0, sizeof(lbl_805A64B8));
    }
    lbl_805A64B0++;
}
