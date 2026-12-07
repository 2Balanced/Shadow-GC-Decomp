#ifndef GAME_CSDTEXLISTRW_H
#define GAME_CSDTEXLISTRW_H

/* The RenderWare texture list of the Chao CSD library (Game/csdTexListRW.cpp). */

#include <dolphin/types.h>

#include "Game/CsdLib.h"
#include "Game/CsdRW.h"

namespace Chao {
namespace CSD {

/* The rasters of a texture dictionary's textures, by index (names inferred). */
class UnkCRasterArray_80363A60 {
  public:
    UnkCRasterArray_80363A60(RwTexDictionary *dict);
    ~UnkCRasterArray_80363A60();

    RwRaster *Get(s32 index) {
        if (index < m_count && m_count != 0) {
            return m_rasters[index];
        }
        return 0;
    }

    /* RwTexDictionaryForAllTextures callbacks: count the textures, and collect their rasters. */
    static RwTexture *fn_80363B70(RwTexture *texture, void *data);
    static RwTexture *fn_80363B54(RwTexture *texture, void *data);

    /* 0x0 */ RwRaster **m_rasters;
    /* 0x4 */ s32 m_count;
};

/* The texture list of the RenderWare build: a texture dictionary read from a texture list chunk
 * (type '.RWT'; names inferred). */
class UnkCTexListRW_80363370 : public CTexList {
  public:
    UnkCTexListRW_80363370() : m_dictionary(0), m_rasters(0) {}
    virtual ~UnkCTexListRW_80363370();
    virtual u32 GetType();
    virtual RCPtr<CTexList> Create();
    virtual s32 Load(const void *data, u32 size);
    virtual void SetTexture(s32 index, const void *state, s32 count);
    virtual void SetFilter(s32 index, s32 filter, const void *state, s32 count);
    virtual void SetWrap(s32 s, s32 t, const void *state, s32 count);

    /* 0x8 */ RwTexDictionary *m_dictionary;
    /* 0xC */ UnkCRasterArray_80363A60 *m_rasters;
};

} // namespace CSD
} // namespace Chao

#endif
