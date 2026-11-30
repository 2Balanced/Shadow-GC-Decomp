/* CRI Sofdec SFD: the video (MPV decoder) transfer module, error code group 0x0F (0xFF000Fxx).
 *
 * 0x803F3564-0x803F90A8 (.rodata 0x805186D0-0x80518708: the module's 14-entry table; .bss
 * 0x805CB5E8-0x805DD688). The table lists fn_803F8348 (the init), fn_803F82B0 and fn_803F8290
 * at the file's top end and fn_803F4084 down to fn_803F3564; the code after the init (to
 * 0x803F90A8, the accessors on handle +0x1FC0) is the module's too (neighbour c7 started at
 * 0x803F90A8). The file runs past this share's end at 0x803F5AA8. The constant tables at
 * 0x80518708-0x8051892C (frame rates, time codes, the library's default parameters) are the next
 * file's .rodata. Not written yet (wave 45); no hand-written assembly in it.
 */
#include <CRI/c6.h>
