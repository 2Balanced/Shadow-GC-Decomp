/* CRI ADX: the ADXB decoder's RIFF/WAVE support, 0x803B7808-0x803B8690 (rodata 0x80514668-0x80514688:
 * "fmt ", "data", "RIFF", "WAVE"; data 0x80568A38-0x80568A40: the two chunk-tag pointers). The
 * decode dispatch on the sample format, three PCM block decoders (16-bit, 8-bit, 4-bit), the
 * header check and the header decoder with its chunk walker (stmw r18).
 * NonMatching: no function written yet. */
#include "CRI/c1.h"
