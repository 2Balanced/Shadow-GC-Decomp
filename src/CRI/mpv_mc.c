/* CRI MPV: motion compensation, 0x803DA83C..0x803DB4D8 (range c4, wave 45).
 * The four routines that copy or average a predicted block from a reference picture (full, half
 * horizontal, half vertical and half both ways); fn_803D59D8 (range c3) and fn_803DFA6C
 * (mpv_mc2.c) put them into their tables of motion-compensation routines.  The file starts after
 * MPV_Init (fn_803DA4D8, the last function of mpv_lib.c, whose .rodata ends at 0x8051846E) and
 * ends where the VLC table builders begin.  .data: the jump table of fn_803DB088's switch.
 * Built with cflags_cri_mpv.  Status: NonMatching.  fn_803DA83C is written (wave 46: the row's
 * bytes read into locals, each mean cast to u8 so the packing is rlwinm/rlwimi, __dcbt for the
 * prefetch) and has retail's instruction count, with the load schedule and registers still off;
 * fn_803DA96C, fn_803DAD58 and fn_803DB088 are not written. */
#include "CRI/c4.h"

/* Chroma, half a pixel both ways: each output pixel is the rounded mean of four. */
void fn_803DA83C(MpvMcArgs *a) {
    s32 stride = a->stride;
    u8 *s = a->src;
    u8 *t = a->src2;
    u32 *d = (u32 *)a->coef;
    s32 i;
    u32 s0, s1, s2, s3, s4, s5, s6, s7, s8;
    u32 t0, t1, t2, t3, t4, t5, t6, t7, t8;

    for (i = 0; i < 8; i++) {
        s0 = s[0]; t0 = t[0];
        __dcbt(t, stride);
        s1 = s[1]; t1 = t[1];
        s2 = s[2]; t2 = t[2];
        s3 = s[3]; t3 = t[3];
        s4 = s[4]; t4 = t[4];
        s5 = s[5]; t5 = t[5];
        s6 = s[6]; t6 = t[6];
        s7 = s[7]; t7 = t[7];
        s8 = s[8]; t8 = t[8];
        d[0] = ((u8)((s0 + s1 + t0 + t1 + 2) >> 2) << 24) | ((u8)((s1 + s2 + t1 + t2 + 2) >> 2) << 16) |
               ((u8)((s2 + s3 + t2 + t3 + 2) >> 2) << 8) | (u8)((s3 + s4 + t3 + t4 + 2) >> 2);
        d[1] = ((u8)((s4 + s5 + t4 + t5 + 2) >> 2) << 24) | ((u8)((s5 + s6 + t5 + t6 + 2) >> 2) << 16) |
               ((u8)((s6 + s7 + t6 + t7 + 2) >> 2) << 8) | (u8)((s7 + s8 + t7 + t8 + 2) >> 2);
        s += stride;
        t += stride;
        d += 2;
    }
}
