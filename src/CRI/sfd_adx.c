/* CRI Sofdec SFD: the audio transfer module (ADX: it drives ADXT handles), error code group 0x0C
 * (0xFF000Cxx).
 *
 * 0x803ED5D8-0x803EEB60 (.rodata 0x80518560-0x805185C0: the module's 14-entry table, a zeroed
 * 0x14-byte record and the float constants of fn_803EEA04; .bss 0x805CA960-0x805CA988). The file
 * starts the SFD library: the MPV file before it ends with its constants at 0x80518558, and the
 * table at 0x80518560 lists fn_803EE974 (the init, last in the file) down to fn_803ED5D8. Built
 * with cflags_cri_sfdlib like the rest of the library (reverse definition order: the source starts
 * with the callbacks at the file's end). Not written yet (wave 45); no hand-written assembly in it.
 */
#include <CRI/c6.h>
