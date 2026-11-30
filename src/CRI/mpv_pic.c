/* Sofdec MPV's block and quantiser-matrix layer (split off mps.c in wave 46; the name is this
 * project's), 0x803D50D4..0x803D6FC0, .rodata 0x805182C8..0x80518390 (the zig-zag scan, the
 * default intra quantiser matrix and a conversion constant), .bss 0x805C8CA8..0x805C8D48 (the two
 * quantiser matrices mpv_dec.c reads and the function table fn_803D59D8 fills).
 *
 * Why a file of its own: everything from 0x803D50D4 on is called from MPV (mpv_api.c, mpv_dec.c,
 * mpv_lib.c), works on MPV's decoder object and uses none of MPS's variables, while MPS
 * (mps.c) ends with its init fn_803D4F90 and its finish; the .rodata (0x805182C8) and .bss
 * (0x805C8CA8) of these functions start on 8-byte boundaries right after MPS's own.
 *
 * Not written yet (NonMatching): C, to be built with cflags_cri_adx. */
#include "CRI/c3.h"
