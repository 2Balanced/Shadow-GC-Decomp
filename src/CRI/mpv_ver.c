/* CRI MPV: the library's version check, 0x803D6FC0..0x803D7038 (range c4, wave 45).
 * File boundaries: MPV_Init (fn_803DA4D8, mpv_lib.c) passes its own copy of "1.958" here, and
 * this file has a second copy of the literal (.rodata 0x80518390), so the check is a translation
 * unit of its own.  It is taken as the first file of range c4: the four slice decoders before it
 * (fn_803D5A20, fn_803D5DF0, fn_803D65F4, fn_803D6BC8, the table at .rodata 0x80518398) are a
 * family that starts in range c3 and are left to it, although nothing in the binary proves that
 * fn_803D5DF0..fn_803D6BC8 continue fn_803D5A20's file.
 * Built with cflags_cri_mpv (GC/2.7, C, -O4,p, automatic inlining, stmw/lmw, no small data).
 * Status: Matching. */
#include "CRI/c4.h"

int strcmp(const char *a, const char *b);

/* Checks the caller's version string, work size and alignment against the library's. */
s32 fn_803D6FC0(const char *version, u32 size, s32 align) {
    if (strcmp("1.958", version) != 0) {
        return -1;
    }
    if (size != 0x13A4) {
        return -1;
    }
    return (align != 0x80) ? -1 : 0;
}
