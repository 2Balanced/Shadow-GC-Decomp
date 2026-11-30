/* Sofdec SFX frame conversion (sfxcnv_IsCnvUpHalf, sfxcnv_ExecCopyAlphaByCbFunc,
 * sfxcnv_MakeCftSrcBuf, sfxcnv_MakeTable, sfxcnv_ChkCompoByCbFunc, SFX_MakeTblZ32/Z16 in its
 * messages), 0x803CF97C..0x803D0FE8 (14 functions), .rodata 0x80517DF8..0x80517FB8; no data or bss.
 * A separate unit from sfxz.c: both hold their own "COMPO" and "SFXINFE" strings.
 *
 * Not written yet (NonMatching): C, to be built with cflags_cri_adx. */
#include "CRI/c3.h"
