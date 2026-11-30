/* CRI Sofdec SFD: the system-stream (MPS demultiplexer) transfer module, error code group 0x0D
 * (0xFF000Dxx).
 *
 * 0x803F1890-0x803F3564 (.rodata 0x80518688-0x805186D0: the module's 14-entry table and a
 * 4-entry table of fn_803F2900; .bss 0x805CADD0-0x805CB5E8). The table lists the init
 * (fn_803F344C), finish and server (fn_803F3428, fn_803F3408) at the file's top end, then
 * fn_803F1AF0 down to fn_803F1890; fn_803F34D8 (0xFF000171) follows the init. fn_803F202C also
 * reads the 4-byte .bss word 0x805DD690, which lies with the library's other small words after
 * every file's .bss (a common symbol). Not written yet (wave 45); no hand-written assembly in it.
 */
#include <CRI/c6.h>
