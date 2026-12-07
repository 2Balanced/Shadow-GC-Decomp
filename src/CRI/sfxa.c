/* Sofdec SFX alpha handles (SfxAHn in sfx.c's messages), 0x803D1460..0x803D163C,
 * .bss 0x805C42E8..0x805C4410: a pool of eight handles, each holding the alpha conversion's
 * callbacks and its three alpha levels.
 *
 * Written from the retail code; no string names these functions, so they keep their fn_ names.
 * C, built with cflags_cri_adx (functions in definition order).
 *
 * Matching. fn_803D1568 (create) closed in wave 53: retail's 100 and 255 share r0 because they are
 * one named variable under '#pragma opt_lifetimes off' (one value per name, so the 0xFF load waits
 * for the 100's store in the first scheduling pass) with '#pragma opt_propagation off' keeping the
 * named constants; the other constants are named locals too, declared after it (v, t, w, o, z
 * colour as retail's r0, r5, r6, r7, r8; probes/CRI_sfxa_w53C3b.py, 8 of 261 orders match). */
#include "CRI/c3.h"

typedef struct SfxAPool {
    int count;              /* 0x00 */
    int max;                /* 0x04 */
    SfxAHn hn[8];           /* 0x08 */
} SfxAPool;

// lbl_805C42E8: sfxa pool
static SfxAPool lbl_805C42E8;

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
    lbl_805C42E8.count--;
}

static inline SfxAHn *sfxa_search_free(void) {
    SfxAHn *hn = lbl_805C42E8.hn;
    int i;
    for (i = 0; i < lbl_805C42E8.max; i++, hn++) {
        if (hn->used == 0) {
            return hn;
        }
    }
    return 0;
}

/* Create. */
#pragma opt_lifetimes off
#pragma opt_propagation off
SfxAHn *fn_803D1568(void) {
    SfxAHn *hn = sfxa_search_free();
    int v;
    int t;
    int w;
    int o;
    int z;
    if (hn == 0) {
        return hn;
    }
    z = 0;
    t = 0x1F;
    o = 1;
    w = 0x7F;
    hn->param0 = z;
    hn->param1 = t;
    v = 100;
    hn->param2 = v;
    hn->busy = o;
    hn->alpha0 = z;
    hn->alpha1 = w;
    v = 0xFF;
    hn->alpha2 = v;
    lbl_805C42E8.count++;
    hn->used = o;
    return hn;
}

#pragma opt_lifetimes reset
#pragma opt_propagation reset
/* Finish. */
void fn_803D15F8(void) {
}

/* Init. */
void fn_803D15FC(void) {
    memset(&lbl_805C42E8, 0, sizeof(lbl_805C42E8));
    lbl_805C42E8.max = 8;
}
