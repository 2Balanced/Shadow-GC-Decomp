/* CRI MPS/GC Ver.1.924: Sofdec's MPEG picture/sequence layer (the zig-zag scan and the default
 * intra quantiser matrix at 0x805182C8), 0x803D35D4..0x803D6FC0 (40 functions), .rodata
 * 0x80518270..0x80518390, .bss 0x805C8C98..0x805C8D48. The file runs past the end of agent c3's
 * share (0x803D5DF0); it ends where MPV's first user of its own .rodata (0x803D6FC0, the "1.958"
 * version check) begins. The small variables at 0x805CA8CC..0x805CA91C that 0x803D50D4 and
 * 0x803D5A20..0x803D6BC8 use sit among MPV's and are not part of this split.
 *
 * Not written yet (NonMatching): C, to be built with cflags_cri_adx. */
#include "CRI/c3.h"
