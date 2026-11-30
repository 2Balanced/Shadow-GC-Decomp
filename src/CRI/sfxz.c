/* Sofdec SFX Z (depth) handles and the Z conversions (sfxcnv_CnvZbitToCft, sfxcnv_CnvFrmZcmn,
 * SFX_CnvFrmZcmn, SFXZ_SetZclip in its messages, and the ZMFSIZE/ZMFDATA/ZMHDR/ZMVFRM tags),
 * 0x803D163C..0x803D27DC (9 functions), .rodata 0x80518058..0x80518198, .bss
 * 0x805C4410..0x805C4680. 0x803D2710 creates a SfxZHn; the file ends with its finish (0x803D2790)
 * and init (0x803D2794).
 *
 * Written from the retail code; the messages name functions that are expanded into others, so
 * the functions keep their fn_ names. C, built with cflags_cri_adx (functions in definition order).
 *
 * NonMatching: only the handle pool is written (create, destroy, finish, init). The header reader
 * fn_803D2614, the Z-information reader fn_803D1ACC and the three float conversions
 * (fn_803D163C, fn_803D1C04, fn_803D22F4) are not: they reach their tags, formats and float
 * constants from one pooled .rodata base, so they can only match once every function that adds to
 * the pool is written in its order. */
#include "CRI/c3.h"

typedef struct SfxZHn {
    int used;               /* 0x00 */
    int field_04;           /* 0x04 */
    int hdr_set;            /* 0x08 */
    char *hdr;              /* 0x0C */
    int hdr_len;            /* 0x10 */
    char pad_14[4];         /* 0x14 */
    int zhdr_set;           /* 0x18 */
    char *zhdr;             /* 0x1C */
    int zhdr_len;           /* 0x20 */
    char pad_24[4];         /* 0x24 */
    int zfrm_set;           /* 0x28 */
    char *zfrm;             /* 0x2C */
    int zfrm_len;           /* 0x30 */
    char pad_34[8];         /* 0x34 */
    float zmin;             /* 0x3C */
    float zmax;             /* 0x40 */
    int field_44;           /* 0x44 */
    int field_48;           /* 0x48 */
} SfxZHn;

typedef struct SfxZPool {
    int count;              /* 0x00 */
    int field_04;           /* 0x04 */
    int max;                /* 0x08 */
    SfxZHn hn[8];           /* 0x0C */
} SfxZPool;

static SfxZPool sfxz_pool;

/* Destroy. */
void fn_803D26EC(SfxZHn *hn) {
    if (hn == 0) {
        return;
    }
    hn->used = 0;
    sfxz_pool.count--;
}

static inline SfxZHn *sfxz_search_free(void) {
    SfxZHn *hn = sfxz_pool.hn;
    int i;
    for (i = 0; i < sfxz_pool.max; i++, hn++) {
        if (hn->used == 0) {
            return hn;
        }
    }
    return 0;
}

/* Create. */
SfxZHn *fn_803D2710(void) {
    SfxZHn *hn = sfxz_search_free();
    if (hn == 0) {
        return hn;
    }
    hn->zmin = 0.0f;
    hn->zmax = 0.0f;
    hn->field_44 = 0;
    hn->field_48 = 0;
    hn->field_04 = 0;
    sfxz_pool.count++;
    hn->used = 1;
    return hn;
}

/* Finish. */
void fn_803D2790(void) {
}

/* Init. */
void fn_803D2794(void) {
    memset(&sfxz_pool, 0, sizeof(sfxz_pool));
    sfxz_pool.max = 8;
    sfxz_pool.field_04 = 0;
}
