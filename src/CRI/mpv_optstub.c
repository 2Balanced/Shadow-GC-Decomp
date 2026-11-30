/* CRI MPV (Sofdec video decoder, "CRI MPV/GC Ver.1.958 Build:Feb 28 2005 19:36:10"):
 * the stub file of an optional decoder module, 0x803E0CB4..0x803E0D08 (agent c5, wave 45).
 *
 * Extent, from the binary:
 *  - .text 0x803E0CB4..0x803E0D08: a state reset and seven empty entry points, each called from
 *    one place in the MPV core (0x803D594C, 0x803D7B38, 0x803D9580, 0x803D9EF0, 0x803D9FD8,
 *    0x803DA2D8, 0x803DA39C, 0x803DA4D8).  The two "blr" entries are this module's init and
 *    finish: the core's init (0x803DA4D8) calls the GameCube motion-compensation file's init
 *    (0x803DFA6C) and then 0x803E0D04, its finish (0x803DA39C) the GC file's empty finish
 *    (0x803DFA68) and then 0x803E0D00, so this is a module of its own and not the tail of the
 *    GC file (which ends with 0x803E0654).  The two entries returning -1 are the ones the core
 *    calls when the stream type at +0x35C is 2.
 *  - .rodata 0x80518538..0x80518548: the zero state the reset copies.  The word at 0x80518534
 *    is the 8-byte padding that ends the previous file's .rodata (its 1.0f at 0x80518530).
 *  - no .data, .bss or small data.
 * The block decoders that follow (0x803E0D08) have their own constant pool; see CRI/mpv_coef.c.
 * Built with cflags_cri_mpv (C, -O4,p, no small data).  Functions keep their fn_ names: no
 * string in the binary names them. */
#include <dolphin/types.h>
#include "CRI/c5.h"

/* Clears the module's part of the decoder's picture state (+0x34..+0x44 of the block the core
 * keeps at +0xCC of the handle; the core's own reset 0x803DB4D8 clears +0x00..+0x10). */
void fn_803E0CB4(MpvOptState *state) {
    static const MpvOptSub zero = {0, 0, 0, 0};
    state->sub = zero;
}

s32 fn_803E0CE0(void *mpv, void *arg1, void *arg2) {
    return -1;
}

s32 fn_803E0CE8(void *mpv, void *arg1) {
    return -1;
}

void fn_803E0CF0(void) {
}

void fn_803E0CF4(void *mpv) {
}

s32 fn_803E0CF8(void) {
    return 0;
}

/* The module's finish. */
void fn_803E0D00(void) {
}

/* The module's init. */
void fn_803E0D04(void) {
}
