/* CRI DCT/GC Ver.1.951: the Sofdec inverse DCT, 0x803D281C..0x803D35D4 (13 functions), .rodata
 * 0x80518198..0x80518270 (the banner at 0x805181C0 with its "Append: MW2407 GC20Apr2004Patch2"
 * line, and the cosine tables), .data 0x80568FF8..0x80569028, .bss 0x805C4680..0x805C8C98.
 * 0x803D2C0C is a paired-single routine (psq_lu/ps_madd throughout): if it was hand-written
 * assembly it stays unwritten under the CRI rule. 0x803D30CC sets GQR7 (a short mtspr asm
 * statement is allowed there).
 *
 * Not written yet (NonMatching): C, to be built with cflags_cri_adx. */
#include "CRI/c3.h"
