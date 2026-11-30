/* CRI SJ: a third stream-joint kind (0x803CAC1C..0x803CACD0, wave 45, share c2).
 * Only its close and open survive in the game: like SJMEM's and SJRBF's they keep an open count
 * (0x805BF158) and clear the handle pool (0x805BF15C, 0xC00 bytes) inside the SJ lock; the rest of
 * the kind (its interface table and handle functions) is not linked. No strings of its own.
 * C, built with cflags_cri_adx. */
#include "CRI/c2.h"

void fn_803C8D94(void); /* SJ: unlock */
void fn_803C8DE0(void); /* SJ: lock */
void fn_803C8E2C(void); /* SJ: close the lock */
void fn_803C8E5C(void); /* SJ: open the lock */

s32 lbl_805BF158 = 0;
u8 lbl_805BF15C[0xC00];

void fn_803CAC1C(void) {
    fn_803C8DE0();
    if (--lbl_805BF158 == 0) {
        memset(lbl_805BF15C, 0, sizeof(lbl_805BF15C));
    }
    fn_803C8D94();
    fn_803C8E2C();
}

void fn_803CAC70(void) {
    fn_803C8E5C();
    fn_803C8DE0();
    if (lbl_805BF158 == 0) {
        memset(lbl_805BF15C, 0, sizeof(lbl_805BF15C));
    }
    lbl_805BF158++;
    fn_803C8D94();
}
