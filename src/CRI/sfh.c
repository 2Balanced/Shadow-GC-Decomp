/* CRI SFH ("CRI SFH/GC Ver.1.19 Build:Feb 28 2005 19:36:31"), 0x80401744..0x804021BC: the end of the
 * Sofdec stream header module: the two functions that check the stream's "SofdecStream" / "Ver."
 * header (fn_80401744, fn_80401D54), the private-stream field reader fn_80401918 and the PES
 * field reader fn_80401C64, then the header-handle pool (fn_80401FC0 free, fn_80401FEC alloc) and
 * the module's Finish/Init pair (fn_80402058, fn_80402088 with the banner).
 *
 * File boundaries: the SFH information file before it (src/CRI/sfh_info.c, agent c7) ends at
 * 0x80401744, where the users of the strings after the banner begin. .rodata: the banner, "Ver."
 * and "SofdecStream" (0x80518B98..0x80518BF0); .bss: the module record (init count, pool size,
 * pool use, pool, version pointer; 0x805DD6D0..0x805DD6E8). The timer file follows at
 * 0x804021BC (nothing there touches SFH's data).
 *
 * Not written yet (NonMatching, linked from the retail split). C, built with cflags_cri_sf. */
#include "CRI/c8.h"
