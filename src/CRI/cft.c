/* CRI CFT ("CRI CFT/GC Ver.1.72 Build:Feb 28 2005 19:35:58", "Append: MW2407 GC20Apr2004Patch2"),
 * 0x80408680..0x8040ABC8: the colour-format transform (YUV to RGB with lookup tables built at
 * initialisation) that MWSFD's SFX layer calls, and its Finish/Init pair (fn_8040AB94,
 * fn_8040AB98 with the banner).
 *
 * File boundaries: .rodata 0x8051A1F0..0x8051A2B0 (the float constants, 8-byte aligned after the
 * server file's pool, and the banner), .data 0x80569E38..0x80569E60 (coefficients), .bss
 * 0x805DEFA0..0x805E0720 (the tables). fn_80408680, which registers the conversion functions
 * with SFX through mwsfsfx.c, has no data of its own; it is kept here at the head of the file,
 * since its callbacks are this file's functions. The file ends with the share at 0x8040ABC8,
 * where the game's Sonicteam heap code starts.
 *
 * Not written yet (NonMatching, linked from the retail split). C, built with cflags_cri_sf. */
#include "CRI/c8.h"
