/* CRI ADX: the ADX encoder's block and header writer, 0x803BE194-0x803BF880 (rodata
 * 0x80515090-0x805150A8: its own "(c)CRI" and two double constants; data 0x80568C40-0x80568C48, the
 * second a pointer to that copyright string). Header writing (with the copyright and the length
 * from adx_dcd.c's fn_803BC298), the ADPCM block encoders and the end-of-stream writer.
 * NonMatching: no function written yet. */
#include "CRI/c1.h"
