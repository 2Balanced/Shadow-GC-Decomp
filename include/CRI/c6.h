/* CRI Sofdec SFD library, shared types of the files 0x803ED5D8-0x803F90A8 (wave 45, agent c6).
 * Private to this share: the types are unified with the other CRI shares later. Field names are
 * descriptive (offsets in the names) where the binary does not name them. */
#ifndef CRI_C6_H
#define CRI_C6_H

#include <dolphin/types.h>

/* A transfer module's entry table (14 entries; the tables at 0x80518560, 0x805185C0, 0x80518650,
 * 0x80518688 and 0x805186D0 are referenced from MWSFD's transfer lists). */
typedef struct SfdTrnIf {
    void *fn[14];
} SfdTrnIf;

/* The SFD handle; only the fields this share reads are named. */
typedef struct SfdHn SfdHn;

/* Stream joints (SJ): C "interfaces", a pointer to a function table at +0 (moved here from
 * CRI/sfd_sj.c in wave 46 for CRI/sfd_adx.c). */
typedef struct SfdChunk {
    u8 *data;
    s32 len;
} SfdChunk;

typedef struct SfdSj SfdSj;
typedef struct SfdSjIf {
    void *x00;
    void *x04;
    void *x08;
    void (*destroy)(SfdSj *sj);                                 /* 0x0C */
    void *(*getuuid)(SfdSj *sj);                                /* 0x10 */
    void *x14;
    void (*getchunk)(SfdSj *sj, s32 id, s32 n, SfdChunk *ck);   /* 0x18 */
    void (*ungetchunk)(SfdSj *sj, s32 id, SfdChunk *ck);        /* 0x1C */
    void (*putchunk)(SfdSj *sj, s32 id, SfdChunk *ck);          /* 0x20 */
    s32 (*getnum)(SfdSj *sj, s32 id);                           /* 0x24 */
} SfdSjIf;
struct SfdSj {
    SfdSjIf *vt;
};

typedef struct SfdSjInfo {
    SfdChunk c1;
    SfdChunk c2;
    s32 x10;
    s32 x14;
    s32 x18;
} SfdSjInfo;

/* Library error setter (0x803F1478): records `code` in the handle (or the library work when
 * `hn` is null), calls the error callback and returns `code`. */
s32 fn_803F1478(void *hn, s32 code);

#endif
