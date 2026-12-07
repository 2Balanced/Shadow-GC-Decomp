#ifndef GAME_CSDTEXLISTRW2_H
#define GAME_CSDTEXLISTRW2_H

/* The texture list of type '.RW2' of the Chao CSD library (Game/csdTexListRW2.cpp; Game/csdRW.cpp
 * registers one). Names are inferred. */

#include <dolphin/types.h>

#include "Game/CsdTexListRW.h"

namespace Chao {
namespace CSD {

/* A texture dictionary the game has already loaded, which Load takes in place of a texture list
 * chunk (and does not destroy). */
class UnkCTexListRW2_80363E1C : public UnkCTexListRW_80363370 {
  public:
    UnkCTexListRW2_80363E1C() {}
    virtual ~UnkCTexListRW2_80363E1C();
    virtual u32 GetType();
    virtual RCPtr<CTexList> Create();
    virtual s32 Load(const void *data, u32 size);

    /* The tag Create passes to RCPtr: a byte of .bss after InitializeRW's static objects (a static
     * of an inline function, so that it comes out with Create; read as an UnkRCDeleteTag_8003F4BC, see
     * Game/csdTexListRW.cpp). */
    static UnkRCDeleteTag_8003F4BC &DeleteTag() {
        static u8 s_tag;
        return *(UnkRCDeleteTag_8003F4BC *)&s_tag;
    }
};

} // namespace CSD
} // namespace Chao

#endif
