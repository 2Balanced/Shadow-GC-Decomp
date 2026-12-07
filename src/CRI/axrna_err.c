/* CRI AXRNA's error and lock helpers, 0x803CDAC4..0x803CDB70 (4 functions), .bss
 * 0x805C1BB0..0x805C1CB8 (the callback, its object and a 256-byte message buffer); no .rodata or
 * .data. The error function copies a message and hands it to the callback that axrna.c's
 * fn_803CF374 sets; the lock pair wraps the SVM lock for axrna.c and rnares.c.
 *
 * A translation unit of its own (wave 47 split it from the head of CRI/axrna.c): its function
 * addresses its .bss from a pooled base at 0x805C1BB0, axrna.c's from 0x805C1CB8 (offsets fixed
 * at compile time, so the two cannot share a unit), and axrna.c calls fn_803CDB1C out of line,
 * which GC/2.7's automatic inlining would expand within one unit.
 *
 * Written from the retail code; no string names these functions, so they keep their fn_ names.
 * C, built with cflags_cri_adx. The two pointers are zero-initialised, which puts them ahead of
 * the buffer in .bss, as retail has them. */
#include "CRI/c3.h"

void fn_803C8D94(void); /* SVM: unlock */
void fn_803C8DE0(void); /* SVM: lock */

// lbl_805C1BB0: axrna err func
static AxrnaErrFunc lbl_805C1BB0 = 0;
// lbl_805C1BB4: axrna err obj
static void *lbl_805C1BB4 = 0;
// lbl_805C1BB8: axrna err msg
static char lbl_805C1BB8[0x100];

/* Error: copies the message and passes it to the callback. */
void fn_803CDAC4(const char *msg) {
    strncpy(lbl_805C1BB8, msg, 0xFF);
    if (lbl_805C1BB0 != 0) {
        lbl_805C1BB0(lbl_805C1BB4, lbl_805C1BB8);
    }
}

/* Sets the error callback. */
void fn_803CDB1C(AxrnaErrFunc func, void *obj) {
    lbl_805C1BB0 = func;
    lbl_805C1BB4 = obj;
}

/* Unlock. */
void fn_803CDB30(void) {
    fn_803C8D94();
}

/* Lock. */
void fn_803CDB50(void) {
    fn_803C8DE0();
}
