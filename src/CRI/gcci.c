/* CRI GCCI Ver.1.09: the DVD device of CRI's file system (gcCiOpen, gcCiReqRd and gcCiGetFileSize in
 * its messages), 0x803CC9D0..0x803CDAC4 (17 functions), .rodata 0x80517928..0x80517B60, .data
 * 0x80568F08..0x80568F78 (the interface table and a word), .bss 0x805C0AF0..0x805C1BB0. The same
 * interface as mfci.c, over DVDOpen/DVDReadAsync/DVDCancel.
 *
 * Not written yet (NonMatching): C, to be built with cflags_cri_adx. */
#include "CRI/c3.h"
