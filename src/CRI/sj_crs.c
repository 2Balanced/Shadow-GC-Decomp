/* CRI SJ: the stream joints' critical section (0x803C8D94..0x803C8E8C, wave 45, share c2).
 * A counted interrupt lock (the level saved by the outermost lock is restored by the outermost
 * unlock) and the module's open/close count, used by every SJ kind and by LSC. No strings or data
 * of its own; its .bss is the lock count, the saved level and the open count (0x805BACB8..). It
 * could be the head of the SJMEM file that follows (whose .rodata starts at 0x80517120 right
 * after LSC's): nothing in the layout separates the two.
 * C, built with cflags_cri_adx. */
#include "CRI/c2.h"

int OSDisableInterrupts(void);
int OSRestoreInterrupts(int level);

volatile s32 lbl_805BACB8 = 0; /* lock depth */
volatile s32 lbl_805BACBC = 0; /* interrupt level saved by the outermost lock */
volatile s32 lbl_805BACC0 = 0; /* open count */

void fn_803C8D94(void) {
    lbl_805BACB8--;
    if (lbl_805BACB8 == 0) {
        OSRestoreInterrupts(lbl_805BACBC);
    }
}

void fn_803C8DE0(void) {
    if (lbl_805BACB8 == 0) {
        lbl_805BACBC = OSDisableInterrupts();
    }
    lbl_805BACB8++;
}

void fn_803C8E2C(void) {
    lbl_805BACC0--;
    if (lbl_805BACC0 == 0) {
        lbl_805BACB8 = 0;
    }
}

void fn_803C8E5C(void) {
    lbl_805BACC0++;
    if (lbl_805BACC0 == 1) {
        lbl_805BACB8 = 0;
    }
}
