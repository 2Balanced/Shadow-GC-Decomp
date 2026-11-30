/* Byte-order helpers other units call by their fn_ names (file name inferred; no class): swaps of
 * 16-bit and 32-bit values, and of records laid out by a format string. Definitions are in
 * reverse address order (deferred inlining emits functions last-defined first).
 *
 * Split from Game/TExpandBG.cpp in wave 44 (see its header): the jump table of fn_80043C58 stands
 * ahead of TExpandBG's vtable in retail's .data, which one unit does not give.
 *
 * The helpers swap in C: GC/2.7 turns ((v >> 8) & 0xFF) | ((v << 8) & 0xFF00) and the four-term
 * 32-bit form into a load and sthbrx/stwbrx with the value in a free argument register, as retail
 * has it; the __sthbrx/__stwbrx intrinsics put the value in r0, and the 16-bit form without the
 * masks is not recognised (wave 39). */
#include <dolphin/types.h>

/* Swaps the byte order of size bytes of 32-bit values (name inferred). */
extern "C" void fn_80043D0C(void *value, int size) {
    u32 *p = (u32 *)value;
    for (; size > 0; size -= 4) {
        *p = (*p >> 24) | ((*p >> 8) & 0xFF00) | ((*p << 8) & 0xFF0000) | (*p << 24);
        p++;
    }
}

/* Swaps the byte order of size bytes of 16-bit values (name inferred). */
extern "C" void fn_80043CE4(void *value, int size) {
    u16 *p = (u16 *)value;
    for (int i = 0; i < size; i += 2) {
        *p = ((*p >> 8) & 0xFF) | ((*p << 8) & 0xFF00);
        p++;
    }
}

/* Swaps the 16-bit or 32-bit value at data, aligned to its size, and returns the address after it
 * (names inferred). Inline functions: written in fn_80043C58's switch, the pointer and the value
 * get the registers after the two loop variables' instead of r6 and r7. */
inline u8 *SwapNext16(u8 *data) {
    u16 *p = (u16 *)(((u32)data + 1) & ~1);
    data = (u8 *)(p + 1);
    *p = ((*p >> 8) & 0xFF) | ((*p << 8) & 0xFF00);
    return data;
}
inline u8 *SwapNext32(u8 *data) {
    u32 *p = (u32 *)(((u32)data + 3) & ~3);
    data = (u8 *)(p + 1);
    *p = (*p >> 24) | ((*p >> 8) & 0xFF00) | ((*p << 8) & 0xFF0000) | (*p << 24);
    return data;
}
/* Swaps the byte order of count records laid out as format says ('C' a byte, 'S' a 16-bit value,
 * 'I', 'F' or 'X' a 32-bit value, each aligned to its size; lower case alike) and returns the end
 * of the data (name inferred). */
extern "C" u8 *fn_80043C58(u8 *data, const char *format, int count) {
    for (int i = 0; i < count; i++) {
        for (const char *f = format; *f != 0; f++) {
            switch (*f) {
            case 'C':
            case 'c':
                data++;
                break;
            case 'S':
            case 's':
                data = SwapNext16(data);
                break;
            case 'I':
            case 'i':
            case 'F':
            case 'f':
            case 'X':
            case 'x':
                data = SwapNext32(data);
                break;
            }
        }
    }
    return data;
}

