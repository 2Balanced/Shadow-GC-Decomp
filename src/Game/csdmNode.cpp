/* csdmNode.cpp (file name from the allocator's records): CNode, a node of a scene: the pattern of
 * one of the scene's casts (made in a pool the node allocates), the node's font list, the
 * functions and observers it calls when it updates, and its links to other nodes. Its attribute
 * accessors convert between the layout's coordinates and the cast's. Class names other than CNode,
 * CResourceBase, RCPtr and CBase, and all member names, are inferred.
 *
 * Code generation follows Game/csdmScene.cpp: deferred inlining, so the functions are defined in
 * the reverse of their address order. With inlining one level deep, an inline call inside the
 * argument of an expanded inline call stays out of line, which is why the links go through the
 * small inline setters (and RCPtr's operator-> is called out of line there). The unit sees
 * RCObject's destructors declared only (CSD_RCOBJECT_DTOR_DECL_ONLY), as the game emits neither
 * them nor RCObject's vtables here.
 *
 * Matching since wave 43. Two things closed it:
 * - MakePatternFrame (0x8035C770, Game/csdLoader.cpp) takes (s32 index, s32 pattern, float frac):
 *   the symbol was renamed from the inferred MakePatternFrame__Q24Chao3CSDFfll to ...Fllf. The
 *   registers alone (two integers in r3/r4, the float in f1) fix no order, and the callee and the
 *   copy csdLoader's EvaluateTrack inlines compile identically under every order
 *   (probes/Game_csdLoader_W43K2.py); but ApplyLink loads the three arguments that
 *   SplitPatternFrame left on the stack in the order r3, r4, f1, and GC/2.7 loads such arguments
 *   in declaration order (with the float first it loads f1 first, 3 rows; waves 40 and 43 found
 *   no local, cast-free spelling that moves the loads), and SplitPatternFrame hands the same
 *   three values back through pointers in that order (index, pattern, frac in r3, r4, r5).
 * - UnkCObserver_80365054<CNode>::RemoveSubject, which the destructor takes the address of, is generated with
 *   the members of the class template instances, and GC/2.7 emits those template by template in
 *   the order the class templates were first declared. Game/CsdScene.h reads <map> after the
 *   observer templates here (CSD_MAP_AFTER_OBSERVER), so the order is the list's, UnkCObserver_80365054's,
 *   the tree's, which puts RemoveSubject between the list's members and the tree's as in retail
 *   (with <map> read first it came after the tree's, which waves 42 and 43 took for "the very end
 *   of the unit"; probes/Game_csdmNode_W43K2.py, its variants compared by function order). With
 *   UnkCPtrList_80365094<CNode>::remove generated earlier (an unused caller, or out-of-class definitions) it
 *   comes ahead of every template member instead, and a direct call from an ordinary function
 *   puts it behind that function.
 * Wave 40 and 43 probes: probes/Game_csdmNode_R2.py, _R3.py and _W43.py (the load order). */
#define CSD_OBJECT_LAYER
#define CSD_RCOBJECT_DTOR_DECL_ONLY
#define CSD_MAP_AFTER_OBSERVER
#define MSL_TREE_END_NODE_NAME __tree_end_node_csdmNode
#include <iterator>
#include <functional>

#include "Game/CsdScene.h"

#pragma pool_data off
#pragma auto_inline off

namespace Chao {
namespace CSD {

void fn_803609D4(UnkSCast_8035CDCC *cast);

template <class S, class O>
UnkCSubject_803652BC<S, O>::~UnkCSubject_803652BC() {}

CNode::CNode(UnkSCastInfo_8035CDCC *info, const RCPtr<unsigned char> *data, UnkCMotionPalette_8036706C *palette, const UnkSNameIndex2_80366468 *entry,
             CScene *scene, UnkCFontList_80364538 *fontList)
    : m_fontList(0) {
    Set(info, *data);
    m_pool = (SNodePool *)fn_80360564(sizeof(SNodePool), "csdmNode.cpp", 0x33);
    m_pattern = palette->fn_803687C0(m_pool->m_pattern, entry);
    m_pattern->m_aspect = scene->fn_80365BA0();
    m_pattern->m_node = this;
    m_name = entry->m_name;
    m_scene = scene;
    if (fontList != 0) {
        m_fontList = new (m_pool->m_fontList) UnkCFontList_80364538(fontList);
    }
}

CNode::~CNode() {
    Notify(&UnkCNodeObserver_803655F0::RemoveSubject, GetSubject());
    m_observers.clear();
    if (m_pattern != 0) {
        m_pattern->~UnkCMotionPattern_80365A40();
        m_pattern = 0;
    }
    if (m_fontList != 0) {
        m_fontList->~UnkCFontList_80364538();
        m_fontList = 0;
    }
    fn_80360528(m_pool);
}

extern "C" void fn_8036AEE0(CNode *node, s32 value) {
    node->m_resource->field_0x8 = (void *)value;
}

extern "C" UnkSVec2_8035E9B4 fn_8036AE98(const CNode *node) {
    const u64 &value = node->m_pattern->fn_80369DCC();
    UnkSVec2_8035E9B4 position = *(const UnkSVec2_8035E9B4 *)&value;
    fn_80361BB8(&position.m_x, &position.m_y);
    return position;
}

extern "C" void fn_8036AE70(CNode *node, const UnkSVec2_8035E9B4 *position) {
    node->SetPosition(position->m_x, position->m_y);
}

void CNode::SetPosition(float x, float y) {
    fn_80361B30(&x, &y);
    m_pattern->fn_803697E0(x, y);
}

// fn_8036ADC0: get node attribute
void fn_8036ADC0(UnkCValue_8035C414 *out, const CNode *node, s32 attr) {
    const UnkSCastInfo_8035CDCC *info = node->m_resource;
    if (info->m_attributes == fn_8035C574()) {
        *out = info->m_values[attr];
    } else {
        fn_8035C414(out, attr, info->m_attributes, info->m_values);
    }
}

s32 CNode::fn_8036AD9C() const {
    return m_pattern->fn_80369690();
}

extern "C" void fn_8036AD78(CNode *node, s32 hide) {
    node->fn_80365B74(hide);
}

float CNode::fn_8036AD54() const {
    return m_pattern->fn_80369630();
}

extern "C" void fn_8036AD14(CNode *node, s32 pattern) {
    node->SetPatternFrame(fn_8035C770(pattern, pattern, 0.0f));
}

u32 CNode::fn_8036ACF0() const {
    return m_pattern->fn_80369460();
}

extern "C" void fn_8036ACCC(CNode *node, const u32 *color) {
    node->m_pattern->fn_803693B8(*color);
}

extern "C" void fn_8036ACA8(CNode *node) {
    node->m_pattern->fn_80369368();
}

u32 CNode::fn_8036AC84(s32 corner) const {
    return m_pattern->fn_803691B4(corner);
}

extern "C" void fn_8036AC60(CNode *node, s32 corner, const u32 *color) {
    node->m_pattern->fn_803690E8(corner, *color);
}

extern "C" void fn_8036AC3C(CNode *node, s32 corner) {
    node->m_pattern->fn_8036908C(corner);
}

s32 CNode::fn_8036AC18(s32 index) const {
    return m_pattern->fn_80369010(index);
}

// fn_8036A954: notify observers
void CNode::fn_8036A954() {
    Notify(&UnkCNodeObserver_803655F0::OnUpdate, this);
    FunctorList::iterator it = m_functors.begin();
    while (it != m_functors.end()) {
        if (!(*it->Get())(this)) {
            it = m_functors.erase(it);
        } else {
            ++it;
        }
    }
}

void CNode::fn_8036A8E0(const UnkCFontList_80364538 *fontList) {
    if (m_fontList != 0) {
        m_fontList->~UnkCFontList_80364538();
        m_fontList = 0;
    }
    if (fontList != 0) {
        m_fontList = new (m_pool->m_fontList) UnkCFontList_80364538(fontList);
    }
}

extern "C" void fn_8036A8BC(CNode *node) {
    node->m_pattern->fn_803696F0();
}

/* (Not used by the game; the linker drops it.) */
void CNode::Unused(s32 attr, const RCPtr<CNode> &node) {
    LinkMap::value_type link(attr, node);
}

void CNode::fn_8036A728() {
    LinkMap::iterator it;
    for (it = m_links.begin(); it != m_links.end(); ++it) {
        fn_8036A44C(it);
    }
}

// fn_8036A44C: apply link
void CNode::fn_8036A44C(LinkMap::iterator &link) {
    switch ((*link).first) {
    case 0:
        fn_80365B74(link->second->fn_8036AD9C());
        break;
    case 1:
        fn_8036A3B8((*link).second->fn_8036A408());
        break;
    case 2:
        fn_8036A320((*link).second->fn_8036A370());
        break;
    case 3:
        SetRotation(link->second->fn_8036AD54());
        break;
    case 4:
        SetScaleX(link->second->fn_8036A2F0());
        break;
    case 5:
        SetScaleY(link->second->fn_8036A29C());
        break;
    case 6:
        CopyPatternFrame(link->second->m_pattern->fn_80369308());
        break;
    case 7:
        SetColor(link->second->fn_8036ACF0());
        break;
    case 8:
        SetCornerColor(0, link->second->fn_8036AC84(0));
        break;
    case 9:
        SetCornerColor(1, link->second->fn_8036AC84(1));
        break;
    case 10:
        SetCornerColor(2, link->second->fn_8036AC84(2));
        break;
    case 11:
        SetCornerColor(3, link->second->fn_8036AC84(3));
        break;
    case 12:
        SetParam(0, link->second->fn_8036AC18(0));
        break;
    case 13:
        SetParam(1, link->second->fn_8036AC18(1));
        break;
    case 14:
        SetParam(2, link->second->fn_8036AC18(2));
        break;
    }
}

// fn_8036A408: get x
float CNode::fn_8036A408() const {
    const u64 &value = m_pattern->fn_80369DCC();
    UnkSVec2_8035E9B4 position = *(const UnkSVec2_8035E9B4 *)&value;
    fn_80361BB8(&position.m_x, &position.m_y);
    return position.m_x;
}

// fn_8036A3B8: set x
void CNode::fn_8036A3B8(float x) {
    float lx = x;
    float ly = 0.0f;
    fn_80361B30(&lx, &ly);
    m_pattern->fn_80368EA4(lx);
}

// fn_8036A370: get y
float CNode::fn_8036A370() const {
    const u64 &value = m_pattern->fn_80369DCC();
    UnkSVec2_8035E9B4 position = *(const UnkSVec2_8035E9B4 *)&value;
    fn_80361BB8(&position.m_x, &position.m_y);
    return position.m_y;
}

// fn_8036A320: set y
void CNode::fn_8036A320(float y) {
    float x = 0.0f;
    fn_80361B30(&x, &y);
    m_pattern->fn_80368DE8(y);
}

// fn_8036A2F0: get scale x
float CNode::fn_8036A2F0() const {
    union {
        u64 m_value;
        f32 m_floats[2];
    } scale;
    scale.m_value = m_pattern->fn_803694C0();
    return scale.m_floats[0];
}

extern "C" void fn_8036A2CC(CNode *node, float scale) {
    node->SetScaleX(scale);
}

// fn_8036A29C: get scale y
float CNode::fn_8036A29C() const {
    union {
        u64 m_value;
        f32 m_floats[2];
    } scale;
    scale.m_value = m_pattern->fn_803694C0();
    return scale.m_floats[1];
}

extern "C" void fn_8036A278(CNode *node, float scale) {
    node->SetScaleY(scale);
}

/* Rebuilds the scene's run-time state with the cast's own matrix mode, and has the pattern placed
 * again. */
void CNode::fn_8036A20C() {
    u32 mode = m_resource->m_mode;
    m_resource->m_mode = mode & ~0xC00;
    m_scene->fn_8036450C();
    m_resource->m_mode = mode;
    UnkSCast_8035CDCC *cast = m_pattern->m_resource;
    cast->m_changed &= ~0x200000;
    cast->m_changed &= ~0x80000;
    fn_803609D4(cast);
}

CNode *CNode::GetSubject() {
    return this;
}

} // namespace CSD
} // namespace Chao

#include <map_impl>
