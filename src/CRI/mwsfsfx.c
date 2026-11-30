/* CRI MWSFD, 0x80403520..0x80403EC4: the player's frame-conversion layer over CRI SFX
 * (MWSFSFX in its messages: MWSFSFX_SetOutBufSize, the mwPlyFx* composition, Z-scale/offset and
 * conversion functions, MWSFD_MakeTblZ16/Z32), the additional-information SJ (mwPlyAttachAddInfBuf,
 * the "SFXINFS"/"SFXINFE" and "CRITAGS"/"CRITAGE" tags) and the SFX callbacks (fn_80403E04 ..
 * fn_80403E94).
 *
 * File boundaries: its string pool is 0x80518EC0..0x80519400 (it begins with the message of
 * mwPlyFxGetCompoMode, expanded in fn_80403A68, and ends on the 8-byte boundary before the
 * creation file's table at 0x80519400); the pool keeps the messages of dead-stripped mwPlyFx*
 * functions. The first function is fn_80403520 (the frame conversion that fn_80408680 hands to CFT);
 * the creation file starts with MWSFCRE_DestroySfd's user fn_80403EC4.
 *
 * Not written yet (NonMatching, linked from the retail split). C, built with cflags_cri_sf. */
#include "CRI/c8.h"
