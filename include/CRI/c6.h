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

/* Library error setter (0x803F1478): records `code` in the handle (or the library work when
 * `hn` is null), calls the error callback and returns `code`. */
s32 fn_803F1478(void *hn, s32 code);

#endif
