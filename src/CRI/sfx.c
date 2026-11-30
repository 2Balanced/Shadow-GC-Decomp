/* CRI SFX/GC Ver.2.29: the Sofdec frame converter's handles (sfx_InitHn, SfxZHn, SfxAHn in its
 * messages), 0x803D0FE8..0x803D1460 (15 functions), .rodata 0x80517FB8..0x80518058, .bss
 * 0x805C3DF0..0x805C42E8. The setters at 0x803D0FE8..0x803D101C are called from the MWSFD layer;
 * the file ends with the finish (0x803D1384) and the init (0x803D13D4), which start and stop
 * sfxa.c, sfxz.c, sfxsud.c and CFT.
 *
 * Not written yet (NonMatching): C, to be built with cflags_cri_adx. */
#include "CRI/c3.h"
