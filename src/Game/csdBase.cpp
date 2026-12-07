/* csdBase.cpp (file name inferred from csdBase.h, the header whose class operator new calls the
 * allocator, see Game/CsdRCPtr.h): the Chao CSD library's memory allocator, which the game
 * installs. The functions keep their placeholder names: game units call them by these names. */
#include <dolphin/types.h>

#include "Game/CsdRCPtr.h"

#pragma pool_data off

/* The installed allocator (pool_data on: the library reaches its statics from a base register; see
 * Game/csdMatrix.cpp). */
#pragma pool_data on
// lbl_80585988: allocator
static UnkCsdAllocator_803605AC *lbl_80585988;
#pragma pool_data off

/* Frees p. */
extern "C" void fn_80360528(void *p) {
    lbl_80585988->fn_80042190(p);
}

/* Allocates size bytes, recording the source file and line. */
extern "C" void *fn_80360564(u32 size, const char *file, int line) {
    return lbl_80585988->fn_80042164(size, file, line);
}

/* The installed allocator. */
extern "C" UnkCsdAllocator_803605AC *fn_803605AC(void) {
    return lbl_80585988;
}

/* Installs allocator unless it is zero; returns the one installed before (or the current one). */
extern "C" UnkCsdAllocator_803605AC *fn_803605BC(UnkCsdAllocator_803605AC *allocator) {
    if (allocator != 0) {
        UnkCsdAllocator_803605AC *old = lbl_80585988;
        lbl_80585988 = allocator;
        return old;
    }
    return lbl_80585988;
}
