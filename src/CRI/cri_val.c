/* A table of named numbers, 0x803CC9D0..0x803CCA88 with .bss 0x805C0AF0..0x805C0AF8 (wave 46,
 * share c2): a translation unit of its own between MFCI and GCCI. GCCI's functions address their
 * .bss from one pooled base at 0x805C0AF8, so the two words at 0x805C0AF0 (the count and the
 * table) are not GCCI's; this file has no strings or other data. SFTMR asks it for "TMR_CH". The
 * table is set by nothing the game links, so the lookup returns -1 in the game.
 *
 * Written from the retail code. The count is declared with an initialiser: GC/2.7 puts .bss
 * variables initialised to zero ahead of the others, which gives retail's order (the count before
 * the table, though the lookup reads the table first). C, built with cflags_cri_adx. */
#include "CRI/c3.h"

typedef struct CriVal {
    char name[12];
    long val;
} CriVal;

// lbl_805C0AF0: cri nval
static long lbl_805C0AF0 = 0;
// lbl_805C0AF4: cri val
static CriVal *lbl_805C0AF4;

static inline CriVal *cri_search_val(const char *name) {
    CriVal *v = lbl_805C0AF4;
    int i;
    if (name[0] == '\0') {
        return 0;
    }
    for (i = 0; i < lbl_805C0AF0; i++, v++) {
        if (strncmp(v->name, name, 12) == 0) {
            return v;
        }
    }
    return 0;
}

/* Looks a named number up: 0 and the number, -1 without a table, -3 if the name is not in it. */
long fn_803CC9D0(const char *name, long *val) {
    CriVal *v;
    if (lbl_805C0AF4 == 0) {
        return -1;
    }
    v = cri_search_val(name);
    if (v == 0) {
        return -3;
    }
    *val = v->val;
    return 0;
}
