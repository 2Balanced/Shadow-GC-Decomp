/* csdmMotionPalette.cpp (file name from the allocator's records): UnkCMotionPalette_8036706C, the run-time
 * state of a scene (Game/csdMotionPalette.cpp sets it up): making it, rebuilding its layers with
 * the companion matrices its cast tree needs, and making the pattern of one of its casts. Class
 * names other than RCPtr, and all member names, are inferred.
 *
 * Code generation follows Game/csdmScene.cpp: deferred inlining, so the functions are defined in
 * the reverse of their address order. */
#define CSD_OBJECT_LAYER
#include "Game/CsdScene.h"

#pragma pool_data off
#pragma auto_inline off

namespace Chao {
namespace CSD {

s32 fn_80361674(const UnkSSceneInfo_8035CDCC *info);
void fn_803614D8(UnkSSceneState_8035E15C *state, const UnkSSceneInfo_8035CDCC *info, void *fontList);
void fn_80360ADC(UnkSSceneState_8035E15C *state);
s32 fn_80360838(UnkSSceneState_8035E15C *state, const UnkSSceneInfo_8035CDCC *info);
void fn_803605F8(f32 *pool, s32 size);
void fn_803605E8();

/* Frees a run-time state (its data block's deallocation). */
// fn_80368C34: delete state
static void fn_80368C34(unsigned char *state) {
    fn_80360ADC((UnkSSceneState_8035E15C *)state);
    if (state != 0) {
        fn_80360528(state);
    }
}

UnkCMotionPalette_8036706C::UnkCMotionPalette_8036706C(const UnkSSceneInfo_8035CDCC *info, void *fontList) {
    m_resource = (UnkSSceneState_8035E15C *)fn_80360564(fn_80361674(info), "csdmMotionPalette.cpp", 0x37);
    m_data.Reset((unsigned char *)m_resource, UnkRCFreeFunc_80368950<unsigned char>(fn_80368C34));
    fn_803614D8(m_resource, info, fontList);
}

/* The pattern of the cast entry names, made in memory. */
// fn_803687C0: create pattern
UnkCMotionPattern_80365A40 *UnkCMotionPalette_8036706C::fn_803687C0(void *memory, const UnkSNameIndex2_80366468 *entry) {
    UnkSCast_8035CDCC *cast = &m_resource->m_layers[entry->m_index].m_casts[entry->m_value];
    return new (memory) UnkCMotionPattern_80365A40(cast, m_data);
}

void UnkCMotionPalette_8036706C::fn_8036872C(CScene *scene, UnkCFontList_80364538 *fontList) {
    UnkSSceneState_8035E15C *state = m_resource;
    if (state->m_matrices != 0) {
        fn_80360528(state->m_matrices);
        state->m_matrices = 0;
    }
    s32 count = fn_80360838(state, scene->m_resource);
    if (count > 0) {
        state->m_matrices = fn_80360564(count * 0x18, "csdmMotionPalette.cpp", 100);
    }
    fn_803605F8((f32 *)state->m_matrices, count);
    fn_80361418(state, scene->m_resource, fontList->m_resource);
    fn_803605E8();
}

} // namespace CSD
} // namespace Chao
