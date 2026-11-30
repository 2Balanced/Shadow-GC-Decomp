/* Sofdec SFX: the chunk tags of the Z information ("SFXZ", "SFXINFE"), .rodata
 * 0x80517DF8..0x80517E08; no code. sfxcnv.c's fn_803CFA6C searches a stream's header for them.
 *
 * Split off sfxcnv.c (wave 46): sfxcnv.c's frame converter fn_803CFF44 reaches its constants from a
 * pooled base at 0x80517E08 (COMPO at +0xD0), so the .rodata of sfxcnv.c starts there; with the
 * tags inside sfxcnv.c GC/2.7 puts the base at the tags (COMPO at +0xE0). The tags therefore come
 * from a translation unit of their own, between sud.c and sfxcnv.c, with no code linked. The names
 * are this project's. C, built with cflags_cri_adx. */
#include "CRI/c3.h"

const char sfx_tag_sfxz[] = "SFXZ";
const char sfx_tag_sfxinfe[] = "SFXINFE";
