/* csdTexListRW2.cpp (file name inferred): the texture list of type '.RW2' of the Chao CSD library
 * as the game installs it (Game/CsdTexListRW2.h; Game/csdRW.cpp registers it). All names are
 * inferred.
 *
 * A translation unit of its own (wave 42): the game's csdRW split held two objects, and this one's
 * .rodata (the RCPtr assertion strings), .data (the vtable) and .bss (Create's tag) each start on an
 * 8-byte boundary behind Game/csdRW.cpp's, which is the 4-byte hole retail has between
 * CMemoryAllocRW's vtable and this class's. Code generation as in Game/csdRW.cpp (deferred inlining:
 * functions come out in reverse definition order, data pooling on). */
#define CSD_RCPTR_DEALLOC_CTOR
#include <dolphin/types.h>

#include "Game/CsdTexListRW2.h"

namespace Chao {
namespace CSD {

CTexListRW2::~CTexListRW2() {
    m_dictionary = 0;
    if (m_rasters != 0) {
        delete m_rasters;
        m_rasters = 0;
    }
}

s32 CTexListRW2::Load(const void *data, u32 size) {
    if (data == 0) {
        return false;
    }
    m_dictionary = (RwTexDictionary *)data;
    m_rasters = new CRasterArray(m_dictionary);
    if (m_rasters == 0) {
        return false;
    }
    return true;
}

RCPtr<CTexList> CTexListRW2::Create() {
    return RCPtr<CTexList>(new CTexListRW2, DeleteTag());
}

u32 CTexListRW2::GetType() {
    return '.RW2';
}

} // namespace CSD
} // namespace Chao
