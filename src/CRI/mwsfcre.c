/* CRI MWSFD, 0x80403EC4..0x80406894: handle creation and destruction (MWSFCRE in its messages:
 * MWSFCRE_DestroySfd, MWSFCRE_ResetSfdHn, MWSFCRE_SetSupplySj, mwsfcre_AttachPicUsrBuf;
 * mwPlyCreateSofdec, mwPlyCalcWorkCprmSfd, MwsfdCrePrm, MWSFD_Malloc).
 *
 * File boundaries: its .rodata starts on an 8-byte boundary with three buffer-format tables
 * (0x80519400, 0x80519424, 0x80519448; pointers into SFD's .rodata) and the string pool that
 * runs to the MWSFD banner at 0x80519950; .data: the 0x110-byte creation table at 0x80569D20 (8-byte
 * aligned, after the frame file's jump table); .bss: 0x805DD808..0x805DD878 (the work-area
 * allocator). The last user of the pool is fn_804066B8; the main file starts at fn_80406894.
 *
 * Not written yet (NonMatching, linked from the retail split). C, built with cflags_cri_sf. */
#include "CRI/c8.h"
