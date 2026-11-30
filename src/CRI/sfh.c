/* CRI SFH ("CRI SFH/GC Ver.1.19 Build:Feb 28 2005 19:36:31"), 0x80401744..0x804021BC: the end of the
 * Sofdec stream header module: the two functions that check the stream's "SofdecStream" / "Ver."
 * header (fn_80401744, fn_80401D54), the private-stream field reader fn_80401918 and the PES
 * field reader fn_80401C64, then the header-handle pool (fn_80401FC0 free, fn_80401FEC alloc) and
 * the module's Finish/Init pair (fn_80402058, fn_80402088 with the banner).
 *
 * File boundaries: the SFH information file before it (src/CRI/sfh_info.c, agent c7) ends at
 * 0x80401744, where the users of the strings after the banner begin. .rodata: the banner, "Ver."
 * and "SofdecStream" (0x80518B98..0x80518BF0); .bss: the module record (init count, pool size,
 * pool use, pool, version pointer; 0x805DD6D0..0x805DD6E8). The timer file follows at
 * 0x804021BC (nothing there touches SFH's data).
 *
 * C, built with cflags_cri_sf: definition order.  The header checks are the inline helpers of
 * CRI/c7.h shared with src/CRI/sfh_info.c (wave 46: switched from CRI/c8.h, which nothing here
 * needs).  fn_80401744 is retail's out-of-line copy of the version reader fn_80401D54 expands
 * (SfhGetVer); the number reader is an inline of its own, a test-at-top loop.
 *
 * Status (wave 46): fn_80401C64, fn_80401D54, fn_80401FC0 and fn_80402058 match.  The init count
 * and the pool record are two statics (fn_80401FC0 and fn_80402058 address the record from its
 * own symbol), but fn_80402088 reaches both from the count's base, which GC/2.7 gives only when
 * they are one structure (and then fn_80401FC0/fn_80402058 lose their own base): 83%.
 * fn_80401FEC is a register pair off, fn_80401744 keeps the first number in r3 and copies it
 * (retail) where GC/2.7 coalesces it, fn_80401918 is 94%. */
#define CRI_SFH_INLINES
#include "CRI/c7.h"

extern void *memset(void *dst, int c, u32 n);
extern void *memcpy(void *dst, const void *src, u32 n);
extern char *fn_803AC6C0(const char *s, const char *sub);      /* strstr */
extern s32 fn_803A8DA8(const void *a, const void *b, u32 n);   /* memcmp */

/* A header handle of the pool (16 bytes). */
typedef struct SfhHdl {
    s32 used;
    s32 a;
    s32 b;
    s32 c;
} SfhHdl;

const char lbl_80518B98[] = "\nCRI SFH/GC Ver.1.19 Build:Feb 28 2005 19:36:31\n";

/* The header-handle pool: its size, the handles in use, the handles. */
typedef struct SfhPool {
    s32 max;
    s32 used;
    SfhHdl *hdl;
} SfhPool;

/* The module record after the init count: the pool, the version string. */
typedef struct SfhLib {
    SfhPool pool;
    const char *ver;
    s32 f_10;
} SfhLib;

static s32 lbl_805DD6D0;
static SfhLib lbl_805DD6D4;

/* Copies the header's version string (state checked only). */
static inline s32 SfhVerString(SfhInfo *sh, char *buf, char *str) {
    if (!SfhStateOk(sh)) {
        return 0;
    }
    memset(buf, 0, 0x21);
    memcpy(buf, str, 0x20);
    return 1;
}

static inline s32 SfhIsDigit(s32 c) {
    s32 r = 0;

    if (c >= '0' && c <= '9') {
        r = 1;
    }
    return r;
}

/* Reads a decimal number, stopping at '.', ' ', the end or any other non-digit. */
static inline s32 SfhReadNum(char **pp) {
    char *p = *pp;
    s32 n = 0;
    s32 c;

    for (;;) {
        c = *p;
        if (c == '.' || c == ' ' || c == '\0') {
            break;
        }
        if (!SfhIsDigit(c)) {
            break;
        }
        n = n * 10 + (c - '0');
        p++;
    }
    *pp = p;
    return n;
}

/* Reads "Ver.x.y" out of a string. */
static inline s32 SfhParseVer(char *buf, s32 *maj, s32 *min) {
    char *p;

    p = fn_803AC6C0(buf, "Ver.");
    if (p == NULL) {
        return 0;
    }
    p += 4;
    *maj = SfhReadNum(&p);
    p++;
    *min = SfhReadNum(&p);
    return 1;
}

static inline s32 SfhGetVer(SfhInfo *sh, s32 *maj, s32 *min) {
    char buf[0x21];
    SfhData *data;
    s32 hmaj;
    s32 hmin;
    s32 smaj;
    s32 smin;

    *maj = 0;
    *min = 0;
    data = sh->data;
    buf[0] = '\0';
    if (!SfhVerString(sh, buf, data->ver_str)) {
        return 0;
    }
    hmaj = data->ver_maj;
    hmin = data->ver_min;
    if (!SfhParseVer(buf, &smaj, &smin)) {
        return 0;
    }
    if (hmaj * 100 + hmin >= smaj * 100 + smin) {
        *maj = hmaj;
        *min = hmin;
    } else {
        *maj = smaj;
        *min = smin;
    }
    return 1;
}

s32 fn_80401744(SfhInfo *sh, s32 *maj, s32 *min) {
    return SfhGetVer(sh, maj, min);
}

static inline s32 SfhIsAudio1(SfhEnt *e, u8 id) {
    if (SfhKind(id) != 0xC0) {
        return 0;
    }
    if (e->u.v.f_20 > 1) {
        return 0;
    }
    if (e->u.v.f_20 == 0) {
        return 0;
    }
    return 1;
}

s32 fn_80401918(SfhInfo *sh, u8 id, s32 *out) {
    SfhEnt *e;

    if (sh->ver < 110) {
        return 0;
    }
    switch (SfhKind(id)) {
    case 0xC0:
        e = SfhFind(sh, id);
        if (e == NULL) {
            return 0;
        }
        *out = SfhIsAudio1(e, id);
        break;
    case 0xE0:
        e = SfhFind(sh, id);
        if (e == NULL) {
            return 0;
        }
        *out = SfhIsVideo1(e, id);
        break;
    default:
        return 0;
    }
    return 1;
}

s32 fn_80401C64(SfhInfo *sh, u8 id, s32 *out) {
    SfhData *data;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    if (SfhFind0(data, id) != NULL) {
        *out = 1;
    } else {
        *out = 0;
    }
    return 1;
}

static inline s32 SfhIsEmpty(SfhInfo *sh) {
    return sh->state == 0;
}

s32 fn_80401D54(SfhInfo *sh, s32 *ok) {
    char *magic;
    s32 maj;
    s32 min;

    *ok = 0;
    magic = sh->data->magic;
    if (SfhIsEmpty(sh) == 1) {
        return 0;
    }
    if (sh->size < 0x800) {
        sh->state = -1;
        return 0;
    }
    if (fn_803A8DA8(magic, "SofdecStream            ", 0x18) != 0) {
        sh->state = -1;
        return 0;
    }
    sh->state = 2;
    if (!SfhGetVer(sh, &maj, &min)) {
        return 0;
    }
    sh->ver = maj * 100 + min;
    *ok = 1;
    return 1;
}

void fn_80401FC0(SfhHdl *h) {
    h->used = 0;
    h->a = 0;
    h->b = 0;
    h->c = 0;
    lbl_805DD6D4.pool.used--;
}

SfhHdl *fn_80401FEC(s32 a, s32 b) {
    SfhHdl *h = NULL;
    SfhHdl *p;
    s32 max;
    s32 i;

    max = lbl_805DD6D4.pool.max;
    p = lbl_805DD6D4.pool.hdl;

    if (lbl_805DD6D4.pool.used >= max) {
        return NULL;
    }
    for (i = 0; i < max; i++, p++) {
        h = p;
        if (p->used == 0) {
            break;
        }
    }
    h->used = 1;
    h->a = a;
    h->b = b;
    lbl_805DD6D4.pool.used++;
    return h;
}

void fn_80402058(void) {
    if (--lbl_805DD6D0 > 0) {
        return;
    }
    lbl_805DD6D4.pool.max = 0;
    lbl_805DD6D4.pool.used = 0;
    lbl_805DD6D4.pool.hdl = NULL;
}

void fn_80402088(s32 n, SfhHdl *pool) {
    s32 i;

    if (lbl_805DD6D0 > 0) {
        return;
    }
    lbl_805DD6D0++;
    lbl_805DD6D4.ver = lbl_80518B98;
    for (i = 0; i < n; i++) {
        pool[i].used = 0;
        pool[i].a = 0;
        pool[i].b = 0;
        pool[i].c = 0;
    }
    lbl_805DD6D4.pool.max = n;
    lbl_805DD6D4.pool.used = 0;
    lbl_805DD6D4.pool.hdl = pool;
}
