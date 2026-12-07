/* CRI AXRNA's RNARES resources: 32 slots of 4096 samples (0x2000 bytes) in a 256 KB A-RAM block,
 * one per channel of an RNA handle, 0x803CF394..0x803CF7C4 (6 functions), .rodata
 * 0x80517D58..0x80517DA8 (its two messages), .bss 0x805C3C50..0x805C3DE8.
 *
 * A translation unit of its own (wave 47 split it from the end of CRI/axrna.c): its functions
 * address .bss from a pooled base at 0x805C3C50 (axrna.c's is 0x805C1CB8), its .bss and .rodata
 * start 8-byte aligned after 4 bytes of padding (0x805C3C4C, 0x80517D54), and axrna.c calls the
 * one-line fn_803CF394 and fn_803CF3AC out of line where GC/2.7 would expand them within one
 * unit (fn_803CF4E0 here does expand fn_803CF3C4).
 *
 * Written from the retail code; no string names these functions, so they keep their fn_ names.
 * C, built with cflags_cri_adx. The counters are zero-initialised, which puts them ahead of the
 * slots in .bss, as retail has them. */
#include "CRI/c3.h"

#define AXRNA_MAX_RES 32

unsigned long fn_80381A78(unsigned long len);  /* ARAlloc */
unsigned long fn_80381AE0(unsigned long *len); /* ARFree */

// lbl_805C3C50: axrna res cnt
static unsigned long lbl_805C3C50 = 0;
// lbl_805C3C54: axrna res ext
static unsigned long lbl_805C3C54 = 0; /* nonzero when the A-RAM block was given (never here) */
// lbl_805C3C58: axrna res num
static unsigned long lbl_805C3C58 = 0;
// lbl_805C3C5C: axrna res size
static unsigned long lbl_805C3C5C = 0;
// lbl_805C3C60: axrna res aram
static unsigned long lbl_805C3C60 = 0;
// lbl_805C3C64: axrna res
static AxrnaRes lbl_805C3C64[AXRNA_MAX_RES];

/* RNARES: size in samples. */
unsigned long fn_803CF394(AxrnaRes *res) {
    if (res == 0) {
        return 0;
    }
    return res->size;
}

/* RNARES: A-RAM address in samples. */
unsigned long fn_803CF3AC(AxrnaRes *res) {
    if (res == 0) {
        return 0;
    }
    return res->adr;
}

/* RNARES: destroy. */
void fn_803CF3C4(AxrnaRes *res) {
    if (res == 0) {
        return;
    }
    res->used = 0;
}

/* RNARES: create. */
AxrnaRes *fn_803CF3D8(void) {
    int i;
    AxrnaRes *res;
    for (i = 0; i < AXRNA_MAX_RES; i++) {
        if (lbl_805C3C64[i].used == 0) {
            break;
        }
    }
    if (i == AXRNA_MAX_RES) {
        fn_803CDAC4("E1070313:Not enough RNARES handle.\n");
        return 0;
    }
    res = &lbl_805C3C64[i];
    res->used = 1;
    return res;}


/* RNARES: finish. */
void fn_803CF4E0(void) {
    int i;
    unsigned long len;
    if (--lbl_805C3C50 != 0) {
        return;
    }
    for (i = 0; i < AXRNA_MAX_RES; i++) {
        if (lbl_805C3C64[i].used == 1) {
            fn_803CF3C4(&lbl_805C3C64[i]);
        }
    }
    memset(lbl_805C3C64, 0, sizeof(lbl_805C3C64));
    if (lbl_805C3C54 == 0) {
        fn_80381AE0(&len);
        if (len != lbl_805C3C5C) {
            fn_803CDAC4("E1090601:Free area other than ADX buffer.\n");
        }
        lbl_805C3C58 = 0;
        lbl_805C3C5C = 0;
        lbl_805C3C60 = 0;
    }
}

/* RNARES: init (allocates 256 KB of A-RAM unless one was given). */
#pragma opt_strength_reduction off
void fn_803CF64C(void) {
    unsigned long num;
    unsigned long i;
    AxrnaRes *res;
    if (lbl_805C3C50 == 0) {
        if (lbl_805C3C54 == 0) {
            lbl_805C3C58 = AXRNA_MAX_RES;
            lbl_805C3C5C = 0x40000;
            lbl_805C3C60 = fn_80381A78(0x40000);
        }
        memset(lbl_805C3C64, 0, sizeof(lbl_805C3C64));
        num = lbl_805C3C58;
        for (i = 0, res = lbl_805C3C64; i < num; i++, res++) {
            res->adr = (lbl_805C3C60 + i * 0x2000) >> 1;
            res->size = 0x1000;
        }
    }
    lbl_805C3C50++;
}
#pragma opt_strength_reduction reset

