/* CRI MPV: motion compensation, 0x803DA83C..0x803DB4D8 (range c4, wave 45).
 * The four routines that copy or average a predicted block from a reference picture (full, half
 * horizontal, half vertical and half both ways); fn_803D59D8 (range c3) and fn_803DFA6C
 * (mpv_mc2.c) put them into their tables of motion-compensation routines.  The file starts after
 * MPV_Init (fn_803DA4D8, the last function of mpv_lib.c, whose .rodata ends at 0x8051846E) and
 * ends where the VLC table builders begin.  .data: the jump table of fn_803DB088's switch.
 * Built with cflags_cri_mpv.  Status: NonMatching (not written yet). */
#include "CRI/c4.h"
