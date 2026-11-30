/* CRI MPV: the GameCube hooks of the decoder, 0x803DF9A8..0x803DFA6C (range c4, wave 45).
 * fn_803DF9A8 sets the quantisation registers that the paired-single colour and IDCT routines of
 * mpv_idct.c use, fn_803DF9D4 lays out a handle's frame buffer (luma, then the two chroma
 * planes, each row rounded up to 32 bytes), and two hooks are empty.  The decode call
 * (fn_803D7B38, mpv_api.c) calls fn_803DF9A8, fn_803DF9D4 and fn_803DF9D0 in a row; MPV's
 * terminate path calls fn_803DFA68.  No data.
 * Built with cflags_cri_mpv.  Status: Matching. */
#include "CRI/c4.h"

/* Sets GQR4 (u8 <-> float, scale 0), GQR3 (s16, scale 0, load as u8 scale 0) and GQR5 (s8 with
 * scale 63) for the paired-single routines.  The quantisation registers are special registers C
 * cannot reach, so they are written from an asm statement, as the SDK's own headers do. */
void fn_803DF9A8(void) {
    asm {
        li r0, 4
        oris r0, r0, 4
        mtspr GQR4, r0
        li r0, 4
        oris r0, r0, 7
        mtspr GQR3, r0
        li r0, 0x3F04
        oris r0, r0, 0x3F07
        mtspr GQR5, r0
    }
}

/* Called after a picture is decoded; nothing to do on the GameCube. */
void fn_803DF9D0(MpvHandle *h) {
}

/* Lays out the frame buffer: rows rounded up to 32 bytes, the luma plane first. */
void fn_803DF9D4(MpvHandle *h) {
    s32 width;
    s32 height;
    s32 w;
    s32 strideY;
    s32 strideC;
    s32 hh;
    u8 *buf;

    width = h->picInfo.width;
    height = h->picInfo.height;
    buf = h->frame.buf;
    w = (width + 15) / 16 * 16;
    strideY = (w + 31) / 32 * 32;
    strideC = (w / 2 + 31) / 32 * 32;
    h->strideY = strideY;
    h->strideC = strideC;
    hh = (height + 15) / 16 * 16;
    h->bufY = buf;
    h->bufU = h->bufY + hh * strideY;
    h->bufV = h->bufU + hh / 2 * strideC;
}

/* Called when the library terminates; nothing to do on the GameCube. */
void fn_803DFA68(void) {
}
