/* CRI AXRNA Ver.1.06: ADX playback through the AX voices, with A-RAM transfers ("RNA" handles and
 * their RNARES resources), 0x803CDAC4..0x803CF7C4 (33 functions), .rodata 0x80517B60..0x80517DA8,
 * .data 0x80568F78..0x80568FF8, .bss 0x805C1BB0..0x805C3DE8. The file starts with its error
 * function (0x803CDAC4, a 0x104-byte message buffer at 0x805C1BB4) and the lock wrappers the ADX
 * files call; the init (0x803CF300) reads the banner through the pointer at 0x80517B8C, and an
 * unreferenced {"OFF", "ON "} table sits at 0x80517B90..0x80517BA0.
 *
 * Not written yet (NonMatching): C, to be built with cflags_cri_adx. */
#include "CRI/c3.h"
