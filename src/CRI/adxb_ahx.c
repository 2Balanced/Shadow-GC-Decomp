/* CRI ADX: the ADXB decoder's AHX (MPEG audio) hooks, 0x803B8690-0x803B879C; bss 0x805A6F38-0x805A6F48.
 * Four function pointers the AHX add-on fills in, and the ADXB calls that go through them (each one
 * does nothing while the decoder has no AHX handle). Called from ADXSJD (adxsjd.c) and from the
 * ADXB decode dispatch (adxb.c). Functions keep their fn_ symbols. */
#include "CRI/c1.h"

void (*lbl_805A6F38)(void *ahx, s32 n) = NULL;
void (*lbl_805A6F3C)(void *ahx, s32 n) = NULL;
void (*lbl_805A6F40)(void *ahx) = NULL;
void (*lbl_805A6F44)(ADXB adxb) = NULL;

void fn_803B8690(ADXB adxb) {
    if (adxb->ahx != NULL) {
        lbl_805A6F40(adxb->ahx);
    }
}

void fn_803B86C8(ADXB adxb) {
    lbl_805A6F44(adxb);
}

void fn_803B86F4(ADXB adxb, s32 n) {
    if (adxb->ahx != NULL) {
        lbl_805A6F3C(adxb->ahx, n);
    }
    adxb->ahx_n = n;
    adxb->ahx_frames = n / 96;
}

void fn_803B8764(ADXB adxb, s32 n) {
    if (adxb->ahx != NULL) {
        lbl_805A6F38(adxb->ahx, n);
    }
}

