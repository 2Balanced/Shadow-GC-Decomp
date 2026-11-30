/* CRI ADXF: the ADX file system (0x803C5180..0x803C6B98, wave 45, share c2).
 * Its .rodata starts with the banner "ADXF/GC Ver.7.30" (0x80515A40) and holds the "adxf_Xxx"
 * messages (AFS partitions, sector reads, handles); its .bss (0x805B3608..0x805B6010) is the open
 * count, the partition table and the handle pool, addressed from one base. CVFS's banner
 * (0x80516100, after 6 bytes of padding) starts the next file.
 * Not written yet (NonMatching): only the split is in place.
 * C, built with cflags_cri_adx. */
#include "CRI/c2.h"
