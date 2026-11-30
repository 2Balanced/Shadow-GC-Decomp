/* Sofdec SFX Z (depth) handles and the Z conversions (sfxcnv_CnvZbitToCft, sfxcnv_CnvFrmZcmn,
 * SFX_CnvFrmZcmn, SFXZ_SetZclip in its messages, and the ZMFSIZE/ZMFDATA/ZMHDR/ZMVFRM tags),
 * 0x803D163C..0x803D27DC (9 functions), .rodata 0x80518058..0x80518198, .bss
 * 0x805C4410..0x805C4680. 0x803D2710 creates a SfxZHn; the file ends with its finish (0x803D2790)
 * and init (0x803D2794).
 *
 * Not written yet (NonMatching): C, to be built with cflags_cri_adx. */
#include "CRI/c3.h"
