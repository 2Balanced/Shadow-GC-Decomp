/* Sofdec SFX alpha handles (SfxAHn in sfx.c's messages), 0x803D1460..0x803D163C,
 * .bss 0x805C42E8..0x805C4410: a pool of eight handles, each holding the alpha conversion's
 * callbacks and its three alpha levels.
 *
 * Written from the retail code; no string names these functions, so they keep their fn_ names.
 * C, built with cflags_cri_adx (functions in definition order).
 *
 * NonMatching: 7 of 8 functions match. fn_803D1568 (create) is 11 rows off: GC/2.7 forms the pool's
 * address for the count's increment before the handle's constants where retail forms it after
 * them (a scheduling difference); every store order, a reset helper, separate statics and the
 * other compilers left it so. */
#include "CRI/c3.h"

typedef void (*SfxAlphaFunc)(void *dst, int a0, int a1, int a2);
typedef void (*SfxAlphaTermFunc)(int p0, int p1, int p2, void *arg);

typedef struct SfxAHn {
    int used;               /* 0x00 */
    int busy;               /* 0x04 */
    int param0;             /* 0x08 */
    int param1;             /* 0x0C */
    int param2;             /* 0x10 */
    unsigned char alpha0;   /* 0x14 */
    unsigned char alpha1;   /* 0x15 */
    unsigned char alpha2;   /* 0x16 */
    SfxAlphaTermFunc term;  /* 0x18 */
    SfxAlphaFunc func1;     /* 0x1C */
    SfxAlphaFunc func0;     /* 0x20 */
} SfxAHn;

typedef struct SfxAPool {
    int count;              /* 0x00 */
    int max;                /* 0x04 */
    SfxAHn hn[8];           /* 0x08 */
} SfxAPool;

static SfxAPool sfxa_pool;

int fn_803D1460(SfxAHn *hn) {
    return hn->busy;
}

void fn_803D1468(SfxAHn *hn, int unused, void *dst) {
    SfxAlphaFunc func = hn->func0;
    int a0 = hn->alpha0;
    int a1 = hn->alpha1;
    int a2 = hn->alpha2;
    if (func != 0) {
        func(dst, a0, a1, a2);
    }
}

void fn_803D14AC(SfxAHn *hn, int unused, void *dst) {
    SfxAlphaFunc func = hn->func1;
    int a0 = hn->alpha0;
    int a1 = hn->alpha1;
    int a2 = hn->alpha2;
    if (func != 0) {
        func(dst, a0, a1, a2);
    }
}

void fn_803D14F0(SfxAHn *hn, int unused, void *arg) {
    SfxAlphaTermFunc func = hn->term;
    int p0 = hn->param0;
    int p1 = hn->param1;
    int p2 = hn->param2;
    if (func != 0) {
        func(p0, p1, p2, arg);
    }
    hn->busy = 0;
}

/* Destroy. */
void fn_803D1544(SfxAHn *hn) {
    if (hn == 0) {
        return;
    }
    hn->used = 0;
    sfxa_pool.count--;
}

static inline SfxAHn *sfxa_search_free(void) {
    SfxAHn *hn = sfxa_pool.hn;
    int i;
    for (i = 0; i < sfxa_pool.max; i++, hn++) {
        if (hn->used == 0) {
            return hn;
        }
    }
    return 0;
}

/* Create. */
SfxAHn *fn_803D1568(void) {
    SfxAHn *hn = sfxa_search_free();
    if (hn == 0) {
        return hn;
    }
    hn->param0 = 0;
    hn->param1 = 0x1F;
    hn->param2 = 100;
    hn->busy = 1;
    hn->alpha0 = 0;
    hn->alpha1 = 0x7F;
    hn->alpha2 = 0xFF;
    sfxa_pool.count++;
    hn->used = 1;
    return hn;
}

/* Finish. */
void fn_803D15F8(void) {
}

/* Init. */
void fn_803D15FC(void) {
    memset(&sfxa_pool, 0, sizeof(sfxa_pool));
    sfxa_pool.max = 8;
}
