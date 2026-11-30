/* CRI Sofdec (SFH): readers of a parsed Sofdec stream header, 0x803FF848..0x80401744
 * (wave 45, c7).  .text 0x803FF848..0x80401744, .data 0x80569CD0..0x80569CF8 (fn_804004C0's
 * switch table).
 *
 * About forty small functions, called from SFD's header reader fn_803F094C (and a few from
 * 0x804026E8), each checking the header (state and version), finding the stream entry with a
 * given stream id among the 26 entries of 0x40 bytes at +0x180 of the header data, classifying
 * the id (0xC0-0xDF audio, 0xE0-0xEF video, 0xBD/0xBF private) and returning one field.  The
 * checks are inline helpers expanded in every function.  This file runs past the share's end
 * (0x80400338): it ends at 0x80401744, where the functions that use the "Ver." and
 * "SofdecStream" strings after the "CRI SFH/GC Ver.1.19" banner begin.  It has no .rodata;
 * whether it belongs to SFH (the header library) or to SFD is not settled by the binary (its
 * callers are SFD's; its subject is SFH's), so it is named after the header it reads.  Deferred
 * inlining: definitions in reverse address order.  Built with cflags_cri_sfd.
 *
 * Status: only fn_803FF848 is written so far. */
#include "CRI/c7.h"

/* One stream entry of the header (0x40 bytes). */
typedef struct SfhEnt {
    u8 pad_00[0x18];
    u8 id;                  /* +0x18: the stream id */
    u8 pad_19[0x7];
    u8 f_20;
    u8 pad_21[0x6];
    u8 f_27;
    u8 pad_28[0x18];
} SfhEnt;

typedef struct SfhData {
    u8 pad_000[0x180];
    SfhEnt ent[26];
} SfhData;

typedef struct SfhInfo {
    s32 state;
    SfhData *data;
    s32 f_08;
    s32 ver;
} SfhInfo;

static inline s32 SfhReady(SfhInfo *sh) {
    s32 ok;

    if (sh->state >= 2 || sh->state < -1) {
        ok = 1;
    } else {
        ok = 0;
    }
    if (!ok) {
        return 0;
    }
    ok = 0;
    if (sh->ver == 107 || sh->ver >= 110) {
        ok = 1;
    }
    if (!ok) {
        return 0;
    }
    return 1;
}

static inline SfhEnt *SfhFind(SfhData *data, u8 id) {
    s32 i;

    for (i = 0; i < 26; i++) {
        if (data->ent[i].id == id) {
            return &data->ent[i];
        }
    }
    return NULL;
}

static inline s32 SfhKind(u8 id) {
    if (id >= 0xC0 && id <= 0xDF) {
        return 0xC0;
    }
    if (id >= 0xE0 && id <= 0xEF) {
        return 0xE0;
    }
    if (id == 0xBD || id == 0xBF) {
        return 0xBD;
    }
    return 0;
}

static inline s32 SfhIsVideo1(SfhEnt *e, u8 id) {
    if (SfhKind(id) != 0xE0) {
        return 0;
    }
    if (e->f_20 > 1) {
        return 0;
    }
    if (e->f_20 == 0) {
        return 0;
    }
    return 1;
}

s32 fn_803FF848(SfhInfo *sh, u8 id, s32 *out) {
    SfhData *data;
    SfhEnt *e;

    *out = -1;
    data = sh->data;
    if (!SfhReady(sh)) {
        return 0;
    }
    e = SfhFind(data, id);
    if (e == NULL) {
        return 0;
    }
    if (!SfhIsVideo1(e, id)) {
        return 0;
    }
    if (sh->ver < 210) {
        return 0;
    }
    *out = e->f_27;
    return 1;
}
