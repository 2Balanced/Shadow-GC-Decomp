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
 * Status: Matching (wave 47, agent c8).
 * - .bss: the init count, the pool and the version record are three statics. A function that
 *   reaches three objects of a section gets the section's pooled base (fn_80402088 addresses the
 *   count, the pool and the version pointer from the count's symbol); with two or fewer each is
 *   addressed alone (fn_80401FC0, fn_80402058). The count is zero-initialised so it is laid out
 *   ahead of the pool, which is used first. The record behind the version pointer has a word
 *   nothing linked uses (the .bss ends at 0x805DD6E8).
 * - fn_80402088's clearing loop is an inline function: its counter, a local of an expanded
 *   inline, is coloured ahead of the loop pointers (r6 against r8).
 * - fn_80401744 is SfhGetVer written out (not a call of the inline): retail keeps the number
 *   reader's result apart from the caller's local (mr r31,r3). The reader declares its character
 *   before the number, since an inline's locals are coloured in reverse declaration order.
 * - fn_80401918 reads the version once through a volatile pointer: retail reloads it in the
 *   inlined readiness test, which GC/2.7 otherwise takes from the first read; the id widened into
 *   a u32 local after that test takes r0 ahead of every temporary, as in retail. */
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

/* The module's version record: the banner pointer and a word nothing linked uses. */
typedef struct SfhVer {
    const char *ver;
    s32 f_04;
} SfhVer;

static s32 lbl_805DD6D0 = 0;
static SfhPool lbl_805DD6D4;
static SfhVer lbl_805DD6E0;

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
    s32 c;
    s32 n = 0;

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
    SfhData *data;
    s32 smaj;
    char *str;
    s32 smin;
    s32 hmaj;
    s32 hmin;
    char buf[0x21];

    *maj = 0;
    *min = 0;
    data = sh->data;
    str = data->ver_str;
    buf[0] = '\0';
    if (!SfhVerString(sh, buf, str)) {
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
    u32 uid;

    if (((volatile SfhInfo *)sh)->ver < 110) {
        return 0;
    }
    uid = id;
    switch (SfhKind(uid)) {
    case 0xC0:
        e = SfhFind(sh, uid);
        if (e == NULL) {
            return 0;
        }
        *out = SfhIsAudio1(e, uid);
        break;
    case 0xE0:
        e = SfhFind(sh, uid);
        if (e == NULL) {
            return 0;
        }
        *out = SfhIsVideo1(e, uid);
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
    lbl_805DD6D4.used--;
}

SfhHdl *fn_80401FEC(s32 a, s32 b) {
    SfhHdl *h = NULL;
    SfhHdl *hdl;
    s32 max;
    s32 i;

    max = lbl_805DD6D4.max;
    hdl = lbl_805DD6D4.hdl;

    if (lbl_805DD6D4.used >= max) {
        return NULL;
    }
    for (i = 0; i < max; i++) {
        h = &hdl[i];
        if (h->used == 0) {
            break;
        }
    }
    h->used = 1;
    h->a = a;
    h->b = b;
    lbl_805DD6D4.used++;
    return h;
}

void fn_80402058(void) {
    if (--lbl_805DD6D0 > 0) {
        return;
    }
    lbl_805DD6D4.max = 0;
    lbl_805DD6D4.used = 0;
    lbl_805DD6D4.hdl = NULL;
}

static inline void SfhPoolClear(SfhHdl *pool, s32 n) {
    s32 i;
    for (i = 0; i < n; i++) {
        pool[i].used = 0;
        pool[i].a = 0;
        pool[i].b = 0;
        pool[i].c = 0;
    }
}

void fn_80402088(s32 n, SfhHdl *pool) {
    if (lbl_805DD6D0 > 0) {
        return;
    }
    lbl_805DD6D0++;
    lbl_805DD6E0.ver = lbl_80518B98;
    SfhPoolClear(pool, n);
    lbl_805DD6D4.max = n;
    lbl_805DD6D4.used = 0;
    lbl_805DD6D4.hdl = pool;
}
