/* CRI ADX: critical sections (0x803BC1F0-0x803BC298; bss 0x805A7EF0-0x805A7F00). */
#include "CRI/c1.h"

extern void fn_803CBC0C(void);
extern void fn_803CBC9C(void);

s32 lbl_805A7EF0 = 0;
volatile s32 lbl_805A7EF4 = 0;
s32 lbl_805A7EF8[2];

void fn_803BC1F0(void) {
}

void fn_803BC1F4(void) {
}

void fn_803BC1F8(void) {
    fn_803CBC0C();
}

void fn_803BC218(void) {
    fn_803CBC9C();
}

void fn_803BC238(void) {
    lbl_805A7EF4--;
    if (lbl_805A7EF4 == 0) {
        lbl_805A7EF0 = 0;
    }
}

void fn_803BC268(void) {
    lbl_805A7EF4++;
    if (lbl_805A7EF4 == 1) {
        lbl_805A7EF0 = 0;
    }
}

