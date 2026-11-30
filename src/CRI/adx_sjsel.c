/* CRI ADX: a small object that clears and restarts the stream joints of an ADXT handle,
 * 0x803BBFE0-0x803BC1F0 (no data of its own). Up to two input and two output stream joints and a
 * per-channel counter; the ADXT API (adxt.c) drives it. Destroy takes the ADX lock (adx_crs.c).
 * Functions keep their fn_ symbols. */
#include "CRI/c1.h"

extern void *memset(void *dst, int val, u32 n);
extern void fn_803BC218(void);
extern void fn_803BC1F8(void);

typedef struct AdxSjObj {
    s8 used;      /* 0x00 */
    s8 stat;      /* 0x01 */
    s8 nch;       /* 0x02 */
    s8 f03;       /* 0x03 */
    SJ sjin[2];   /* 0x04 */
    SJ sjout[2];  /* 0x0C */
    s32 f14[3];   /* 0x14 */
    s32 f20;      /* 0x20 */
    s32 f24;      /* 0x24 */
    s32 f28;      /* 0x28 */
    s32 f2c;      /* 0x2C */
} AdxSjObj;

void fn_803BBFE0(AdxSjObj *obj, s32 v) {
    obj->f20 = v;
}

void fn_803BBFE8(AdxSjObj *obj) {
    obj->stat = 0;
}

void fn_803BBFF4(AdxSjObj *obj) {
    SjChunk ck;
    SJ sj;
    s32 i;

    for (i = 0; i < obj->nch; i++) {
        obj->f14[i] = 0;
    }
    obj->f2c = 0;
    for (i = 0; i < obj->nch; i++) {
        sj = obj->sjin[i];
        sj->vtbl->f14(sj);
        sj->vtbl->f18(sj, 0, sj->vtbl->f24(sj, 0), &ck);
        memset(ck.data, 0, ck.len);
        sj->vtbl->f1c(sj, 0, &ck);
    }
    for (i = 0; i < obj->nch; i++) {
        sj = obj->sjout[i];
        sj->vtbl->f14(sj);
        sj->vtbl->f18(sj, 0, sj->vtbl->f24(sj, 0), &ck);
        memset(ck.data, 0, ck.len);
        sj->vtbl->f1c(sj, 0, &ck);
    }
    obj->stat = 2;
}

void fn_803BC1AC(AdxSjObj *obj) {
    if (obj != NULL) {
        fn_803BC218();
        memset(obj, 0, sizeof(AdxSjObj));
        fn_803BC1F8();
    }
}
