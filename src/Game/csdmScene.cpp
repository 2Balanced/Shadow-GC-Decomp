/* csdmScene.cpp (file name from the allocator's records): CScene, a scene of a CSD project at run
 * time. It holds the scene's data, its motion, font list and run-time state (each placed in a pool
 * the scene allocates), the frame range it plays, the nodes it has handed out, and the observers
 * and functions it calls before and after it updates and draws. Class names other than CScene,
 * CNode, CResourceBase, RCPtr and CBase, and all member names, are inferred.
 *
 * Code generation: the object layer is built with deferred inlining (cflags_csd_rw), one level
 * deep, so the functions are defined here in the reverse of their address order, and an inline
 * function that is not expanded (one that calls another inline function, or a template member
 * defined outside its class) comes out after the code that first uses it. The empty inline calls
 * (__csd_nothing and the like) keep the library's small inline members out of line, as the game
 * has them. CScene::Unused and the copy constructor are not used by the game (the linker drops
 * them); they stand in for library code that instantiated the helpers the game keeps in this
 * order.
 *
 * Matching since wave 40. IsParentVisible (0x8036635C) forms the layer's address (base + offset)
 * and reads its casts at +4 only with copy propagation off for it (see there). Three stand-ins
 * that the linker drops shape the data: UnusedAllocMessage pools the node allocator's message
 * ahead of the tree's insert message in .rodata, UnusedNodeCopy (defined last) has the compiler
 * emit the weak RCObject<CNode> vtables after UnkCFontList_80364538's in .data, where retail leaves their
 * space, and Game/TCsdSystem.cpp defines the weak CFunctorBase vtable of RCPtr<unsigned char>
 * ahead of this unit, so that this unit's copy is the zero-filled space retail has (its contents
 * would pull in the functor's destructor). Game/AdvSynopsis.cpp's stand-ins set an RCPtr<CNode>
 * through Set, so that its weak copy of operator=(CNode *) does not displace this unit's. Update
 * (0x803669B8) matches since wave 40: UpdateScene takes the frame as its last parameter, so its
 * load is the last before the call. */
#define CSD_OBJECT_LAYER
#define CSD_RCPTR_DEALLOC_CTOR
#define MSL_PAIR_CONVERTING_CONSTRUCTOR
#define MSL_TREE_CONST_ITERATOR_MIXED
#define MSL_TREE_END_NODE_NAME __tree_end_node_csdmScene
#include <iterator>
#include <functional>

#include "Game/CsdScene.h"

#pragma pool_data off
#pragma auto_inline off

extern "C" {
/* The platform layer (Game/csdPlatform.cpp). */
}

namespace Chao {
namespace CSD {

/* The time a frame takes when the scene is advanced without one. */
// lbl_8055FCF8: frame time
static f32 lbl_8055FCF8 = 0.016666f;

/* (Not original; never called, the linker drops it.) Its message is the node allocator's, which
 * retail pools ahead of the tree's insert message in .rodata; GC/2.7 otherwise pools the two in
 * the order the template members are generated, insert_node first (wave 40). */
void UnusedAllocMessage() {
    std::__msl_error("Memory allocation failure");
}

template <>
// fn_80367A70: on subject destroyed
void UnkCObserver_80365054<CScene>::fn_80367A70(CScene *subject) {
    m_subjects.remove(subject);
}

template <>
UnkCObserver_80365054<CScene>::~UnkCObserver_80365054() {}

template <>
UnkCSubject_803652BC<CScene, UnkCSceneObserver_80365018>::~UnkCSubject_803652BC() {}

CScene::~CScene() {
    Notify(&UnkCSceneObserver_80365018::fn_80367A70, GetSubject());
    m_observers.clear();
    NodeMap::const_iterator it;
    for (it = m_nodes.begin(); it != m_nodes.end();) {
        (it++)->second->DetachScene();
    }
    if (m_motion != 0) {
        m_motion->~UnkCMotion_8036716C();
        m_motion = 0;
    }
    if (m_fontList != 0) {
        m_fontList->~UnkCFontList_80364538();
        m_fontList = 0;
    }
    if (m_palette != 0) {
        m_palette->~UnkCMotionPalette_8036706C();
        m_palette = 0;
    }
    fn_80360528(m_pool);
    if (m_pattern != 0) {
        delete m_pattern;
        m_pattern = 0;
    }
}

void CScene::CopyFrom(const CResourceBase<UnkSSceneInfo_8035CDCC> &base) {
    const CScene &other = static_cast<const CScene &>(base);
    CResourceBase<UnkSSceneInfo_8035CDCC>::CopyFrom(other);
    if (m_motion != 0) {
        m_motion->~UnkCMotion_8036716C();
        m_motion = 0;
    }
    if (other.m_motion != 0) {
        m_motion = new (m_pool->m_motion) UnkCMotion_8036716C(other.m_motion);
    }
    if (m_fontList != 0) {
        m_fontList->~UnkCFontList_80364538();
        m_fontList = 0;
    }
    if (other.m_fontList != 0) {
        m_fontList = new (m_pool->m_fontList) UnkCFontList_80364538(other.m_fontList);
    }
    fn_80366FD0();
    m_parent = other.m_parent;
    m_prevFrame = other.m_prevFrame;
    m_frame = other.m_frame;
    m_speed = other.m_speed;
    m_startFrame = other.m_startFrame;
    m_endFrame = other.m_endFrame;
    m_motionIndex = other.m_motionIndex;
    m_end = other.m_end;
    m_playMode = other.m_playMode;
    m_motionIndex = other.m_motionIndex;
}

void CScene::fn_80367500() {
    m_motion = 0;
    m_fontList = 0;
    m_motionIndex = -1;
    m_prevFrame = 0.0f;
    m_frame = 0.0f;
    m_speed = 1.0f;
    m_palette = 0;
    m_parent = 0;
    m_pattern = 0;
    m_end = 0;
    m_owner = 0;
    m_frameCount = 0.0f;
    m_project = 0;
    if (m_pool == 0) {
        m_pool = (SScenePool *)fn_80360564(sizeof(SScenePool), "csdmScene.cpp", 0xad);
    }
}

void *CScene::fn_803674F8() {
    return m_owner;
}

/* (Not used by the game; the linker drops it.) */
void CScene::SetMotion(const UnkCMotion_8036716C *motion) {
    ClearMotion();
    if (motion != 0) {
        m_motion = new (m_pool->m_motion) UnkCMotion_8036716C(motion);
    }
}

extern "C" void fn_80367274(CScene *scene, s32 index) {
    if (index != scene->m_motionIndex && index < scene->m_resource->m_motionCount) {
        if (scene->m_motion != 0) {
            scene->m_motion->~UnkCMotion_8036716C();
            scene->m_motion = 0;
        }
        scene->m_motion = new (scene->m_pool->m_motion) UnkCMotion_8036716C(&scene->m_resource->m_motions[index], scene->m_data);
        scene->m_motionIndex = index;
        if (scene->m_resource->m_version >= 2 && scene->m_resource->m_motionFrames != 0) {
            UnkSVec2_8035E9B4 *frames = scene->m_resource->m_motionFrames;
            scene->m_startFrame = frames[index].m_x;
            scene->m_endFrame = frames[index].m_y;
        }
    }
}

extern "C" void fn_80367238(CScene *scene, const char *name) {
    s32 index = scene->fn_80367148(name);
    if (index >= 0) {
        fn_80367274(scene, index);
    }
}

/* (Not used by the game; the linker drops it.) */
void CScene::ClearMotion() {
    if (m_motion != 0) {
        m_motion->~UnkCMotion_8036716C();
        m_motion = 0;
    }
}

// fn_80367148: find motion
s32 CScene::fn_80367148(const char *name) {
    return fn_8035E104((const UnkSScene2_8035E104 *)m_resource, name);
}

extern "C" void fn_80367140(CScene *scene, float speed) {
    scene->m_speed = speed;
}

extern "C" float fn_80367138(CScene *scene) {
    return scene->m_speed;
}

// fn_80366FD0: init state
void CScene::fn_80366FD0() {
    if (m_palette != 0) {
        m_palette->~UnkCMotionPalette_8036706C();
        m_palette = 0;
    }
    UnkSSceneInfo_8035CDCC *info = m_resource;
    if (info != 0) {
        if (m_fontList != 0) {
            m_palette = new (m_pool->m_palette) UnkCMotionPalette_8036706C(info, m_fontList->m_resource);
        } else {
            m_palette = new (m_pool->m_palette) UnkCMotionPalette_8036706C(info, 0);
        }
    }
}

/* Advances the scene by one frame of the default length. */
extern "C" void fn_80366F9C(CScene *scene) {
    scene->Update(lbl_8055FCF8);
}

#pragma pool_data on
void CScene::Update(float dt) {
    if (m_resource == 0) {
        return;
    }
    Notify(&UnkCSceneObserver_80365018::OnUpdate, this);
    FunctorList::iterator update = m_onUpdate.begin();
    while (update != m_onUpdate.end()) {
        if (!(*update->Get())(this)) {
            update = m_onUpdate.erase(update);
        } else {
            ++update;
        }
    }
    if (m_prevFrame >= m_endFrame && m_speed > 0.0f) {
        m_playMode.OnEnd(this);
        Notify(&UnkCSceneObserver_80365018::OnEnd, this);
        FunctorList::iterator end = m_onEnd.begin();
        while (end != m_onEnd.end()) {
            if (!(*end->Get())(this)) {
                end = m_onEnd.erase(end);
            } else {
                ++end;
            }
        }
    }
    if (m_prevFrame <= m_startFrame && m_speed < 0.0f) {
        m_playMode.OnStart(this);
        Notify(&UnkCSceneObserver_80365018::OnStart, this);
        FunctorList::iterator start = m_onStart.begin();
        while (start != m_onStart.end()) {
            if (!(*start->Get())(this)) {
                start = m_onStart.erase(start);
            } else {
                ++start;
            }
        }
    }
    UnkSMotion_8035E15C *motion = 0;
    if (m_motion != 0) {
        motion = m_motion->m_resource;
    }
    UnkSCast_8035CDCC *parent = 0;
    if (m_parent.Get() != 0) {
        parent = m_parent->m_pattern->m_resource;
    } else if (m_pattern != 0) {
        m_pattern->fn_803698CC();
        parent = m_pattern->m_resource;
    }
    void *fontList = 0;
    if (m_fontList != 0) {
        fontList = m_fontList->m_resource;
    }
    NodeMap::const_iterator node;
    for (node = m_nodes.begin(); node != m_nodes.end(); ++node) {
        (*node).second->fn_8036A728();
    }
    fn_8035E15C(m_palette->m_resource, m_resource, motion, fontList, parent, m_frame);
    Notify(&UnkCSceneObserver_80365018::fn_8036F970, this);
    FunctorList::iterator post = m_onPostUpdate.begin();
    while (post != m_onPostUpdate.end()) {
        if (!(*post->Get())(this)) {
            post = m_onPostUpdate.erase(post);
        } else {
            ++post;
        }
    }
    if (m_end == 0) {
        m_prevFrame = m_frame;
        m_frame += dt * (m_speed * m_resource->m_frameRate);
        if (m_frame > m_endFrame) {
            m_frame = m_endFrame;
        } else if (m_frame < m_startFrame) {
            m_frame = m_startFrame;
        }
    }
    for (node = m_nodes.begin(); node != m_nodes.end(); ++node) {
        if ((*node).second->fn_80366F78() != 0) {
            (*node).second->fn_8036A954();
        }
    }
}
#pragma pool_data off

void CScene::Render(const RCPtr<CTexList> &texList) {
    if (m_resource == 0) {
        return;
    }
    Notify(&UnkCSceneObserver_80365018::fn_8036F974, this);
    FunctorList::iterator it = m_onDraw.begin();
    while (it != m_onDraw.end()) {
        if (!(*it->Get())(this)) {
            it = m_onDraw.erase(it);
        } else {
            ++it;
        }
    }
    fn_80361EC4(fn_80361F14());
    void *fontList = 0;
    if (m_fontList != 0) {
        fontList = m_fontList->m_resource;
    }
    fn_8035EAEC(m_resource, texList, fontList, m_palette->m_resource);
    fn_80361E80(fn_80361F14());
    Notify(&UnkCSceneObserver_80365018::fn_8036F978, this);
    FunctorList::iterator post = m_onPostDraw.begin();
    while (post != m_onPostDraw.end()) {
        if (!(*post->Get())(this)) {
            post = m_onPostDraw.erase(post);
        } else {
            ++post;
        }
    }
}

// fn_8036674C: init frames
void CScene::fn_8036674C() {
    m_startFrame = fn_8036679C()->m_startFrame;
    m_endFrame = fn_8036679C()->m_endFrame;
    m_frame = m_prevFrame = m_startFrame;
}

extern "C" void fn_80366740(CScene *scene, float frame) {
    scene->m_prevFrame = frame;
    scene->m_frame = frame;
}

extern "C" float fn_80366738(CScene *scene) {
    return scene->m_prevFrame;
}

// fn_80366730: get start frame
float CScene::fn_80366730() {
    return m_startFrame;
}

extern "C" float fn_80366728(CScene *scene) {
    return scene->m_endFrame;
}

extern "C" RCPtr<CNode> fn_803666B4(CScene *scene, const char *name) {
    UnkSNameIndex2_80366468 entry = scene->fn_80366640(name);
    if (entry.m_name != 0) {
        return scene->fn_80366468(&entry);
    }
    return RCPtr<CNode>(0);
}

// fn_80366640: find node entry
UnkSNameIndex2_80366468 CScene::fn_80366640(const char *name) {
    UnkSNameIndex2_80366468 *found = fn_8035C0AC(name, (const UnkSNameTable2Owner_8035C0AC *)m_resource);
    if (found != 0) {
        return *found;
    }
    UnkSNameIndex2_80366468 none;
    none.m_name = 0;
    return none;
}

RCPtr<CNode> CScene::fn_80366468(const UnkSNameIndex2_80366468 *entry) {
    if (entry != 0) {
        UnkSCastIndex_803647A0 index(entry->m_index, entry->m_value);
        NodeMap::iterator it = m_nodes.find(index);
        if (it != m_nodes.end()) {
            return (*it).second;
        }
        UnkSCastInfo_8035CDCC *info = m_resource->m_layers[entry->m_index].m_casts[entry->m_value];
        RCPtr<CNode> node(new ("csdmScene.cpp", 0x3ce) CNode(info, &m_data, m_palette, entry, this, m_fontList),
                          s_deleteTag);
        m_nodes.insert(std::pair<UnkSCastIndex_803647A0, RCPtr<CNode> >(index, node));
        return node;
    }
    return RCPtr<CNode>(0);
}

extern "C" void fn_803663C0(CScene *scene, const RCPtr<CNode> &parent) {
    scene->m_parent = parent;
    if (scene->m_parent.Get() != 0 && scene->fn_8036635C()) {
        scene->m_parent->fn_8036A20C();
    }
    if (scene->m_pattern != 0) {
        delete scene->m_pattern;
        scene->m_pattern = 0;
    }
}

/* Whether a layer's root cast needs its own companion matrices. Copy propagation is off for
 * this function: retail forms the layer's address (base + offset) and reads its casts at +4,
 * where GC/2.7 with propagation on folds the layer local back and the +4 into an indexed load
 * (wave 40, probes/Game_csdmScene_R3.py); the state is declared before the info. */
#pragma opt_propagation off
// fn_8036635C: is parent visible
s32 CScene::fn_8036635C() {
    UnkSSceneState_8035E15C *state = m_palette->m_resource;
    UnkSSceneInfo_8035CDCC *info = m_resource;
    for (s32 i = 0; i < state->m_layerCount; i++) {
        UnkSLayer_8035DE60 *layer = &state->m_layers[i];
        if (layer->m_casts[info->m_layers[i].m_root].m_matrix.m_scale != 0) {
            return 1;
        }
    }
    return 0;
}
#pragma opt_propagation reset

void CScene::fn_80365F84(UnkCMotionPattern_80365A40 *pattern) {
    if (m_pattern != 0) {
        delete m_pattern;
        m_pattern = 0;
    }
    m_parent = 0;
    if (pattern != 0) {
        m_pattern = new ("csdmScene.cpp", 0x44e) UnkCMotionPattern_80365A40(pattern);
    }
}

/* The cast that places the whole scene (made the first time it is asked for). */
UnkCMotionPattern_80365A40 *CScene::fn_80365BC4() {
    if (m_pattern != 0) {
        return m_pattern;
    }
    UnkCMotionPattern_80365A40 *pattern = new ("csdmScene.cpp", 0x464) UnkCMotionPattern_80365A40(fn_80365BA0());
    fn_80365F84(pattern);
    delete pattern;
    return m_pattern;
}

// fn_80365BA0: get aspect
float CScene::fn_80365BA0() {
    if (m_resource->m_version >= 1) {
        return m_resource->m_aspect;
    }
    return 1.3333f;
}

extern "C" void fn_80365B40(CScene *scene, s32 hide) {
    scene->fn_80365BC4()->fn_80365B74(hide);
}

extern "C" void fn_80365B18(CScene *scene, const UnkSVec2_8035E9B4 &position) {
    fn_80365AC8(scene, position.m_x, position.m_y);
}

/* Places the scene at (x, y) of the layout. */
extern "C" void fn_80365AC8(CScene *scene, float x, float y) {
    float ly;
    float lx;
    lx = x;
    ly = y;
    fn_80361B30(&lx, &ly);
    scene->fn_80365BC4()->SetPosition(lx, ly);
}

/* (Not used by the game; the linker drops it.) */
void CScene::SetPosition(float x, float y) {
    fn_80365BC4()->SetPosition(x, y);
}

extern "C" void fn_803659FC(CScene *scene, float x, float y) {
    scene->fn_80365BC4()->fn_80365A40(x, y);
}

extern "C" void fn_803659F0(CScene *scene) {
    scene->m_end = 1;
}

extern "C" void fn_803659E4(CScene *scene) {
    scene->m_end = 0;
}

extern "C" void fn_803659DC(CScene *scene, s32 mode) {
    scene->m_playMode.m_endMode = mode;
}

// fn_803659D4: get end mode
s32 CScene::fn_803659D4() {
    return m_playMode.m_endMode;
}

extern "C" void fn_803659CC(CScene *scene, s32 mode) {
    scene->m_playMode.m_startMode = mode;
}

/* (Not used by the game; the linker drops it.) */
#pragma dont_inline on
void CScene::Unused(UnkCSceneObserver_80365018 *observer, CNode *node, UnkCNodeObserver_803655F0 *nodeObserver, const UnkSCastIndex_803647A0 &index) {
    fn_80365958(observer);
    m_nodes.clear();
    m_nodes.insert(std::pair<UnkSCastIndex_803647A0, RCPtr<CNode> >(index, m_parent));
    UnkSCastIndex_803647A0 other(1, 2);
    NodeMap::iterator it = m_nodes.begin();
    NodeMap::const_iterator copy;
    copy = it;
    m_parent.Set(node, s_deleteTag);
    node->UnkCSubject_803652BC<CNode, UnkCNodeObserver_803655F0>::GetSubject();
    nodeObserver->m_subjects.remove(node);
    UnkCSubject_803652BC<CScene, UnkCSceneObserver_80365018>::GetSubject();
    Notify(&UnkCObserver_80365054<CScene>::RemoveSubject, this);
    observer->RemoveSubject(this);
}
#pragma dont_inline reset

// fn_80365424: get frame count
float CScene::fn_80365424() {
    return m_frameCount;
}

/* (Not used by the game; the linker drops it.) */
CScene::CScene(const CScene &other) : m_parent(other.m_parent), m_pool(0) {
    fn_80367500();
    CopyFrom(other);
}

// fn_803649F8: set frame time
void CScene::fn_803649F8(float time) {
    lbl_8055FCF8 = time;
}

void CScene::fn_803648DC(UnkSSceneInfo_8035CDCC *info, const RCPtr<unsigned char> &data, void *owner, UnkCProject_8003E808 *project,
                        const UnkCFontList_80364538 *fontList) {
    fn_80367500();
    Set(info, data);
    m_owner = owner;
    if (fontList != 0) {
        m_fontList = new (m_pool->m_fontList) UnkCFontList_80364538(fontList);
    }
    fn_80366FD0();
    fn_8036674C();
    m_frameCount = info->m_frameCount + 1.0f;
    m_project = project;
}

void CScene::fn_80364538(const UnkCFontList_80364538 *fontList) {
    if (m_fontList != 0) {
        m_fontList->~UnkCFontList_80364538();
        m_fontList = 0;
    }
    NodeMap::iterator it;
    for (it = m_nodes.begin(); it != m_nodes.end(); ++it) {
        (*it).second->fn_8036A8E0(fontList);
    }
    if (fontList != 0) {
        m_fontList = new (m_pool->m_fontList) UnkCFontList_80364538(fontList);
        fn_80361418(m_palette->m_resource, m_resource, m_fontList->m_resource);
    }
}

/* Rebuilds the run-time state's layers. */
// fn_8036450C: rebuild state
void CScene::fn_8036450C() {
    m_palette->fn_8036872C(this, m_fontList);
}

// fn_803644E4: get motion start frame
float CScene::fn_803644E4(s32 index) {
    if (m_resource->m_version >= 2) {
        return m_resource->m_motionFrames[index].m_x;
    }
    return m_startFrame;
}

/* The start frame of the motion named name (the scene's when there is none). */
extern "C" float fn_803644A0(CScene *scene, const char *name) {
    s32 index = scene->fn_80367148(name);
    if (index >= 0) {
        return scene->fn_803644E4(index);
    }
    return scene->m_startFrame;
}

// fn_80364474: get motion end frame
float CScene::fn_80364474(s32 index) {
    if (m_resource->m_version >= 2) {
        return m_resource->m_motionFrames[index].m_y;
    }
    return m_endFrame;
}

/* The end frame of the motion named name (the scene's when there is none). */
extern "C" float fn_80364430(CScene *scene, const char *name) {
    s32 index = scene->fn_80367148(name);
    if (index >= 0) {
        return scene->fn_80364474(index);
    }
    return scene->m_endFrame;
}

/* The scene, for its observers. */
CScene *CScene::GetSubject() {
    return this;
}

/* (Not original; never called, the linker drops it.) Defined last, so that the compiler emits the
 * weak RCObject<CNode> vtables, whose space retail leaves in .data, after UnkCFontList_80364538's rather than
 * where CScene::Unused needs them (wave 40). Its callees are the ones the game keeps at
 * 0x8003DFB0-0x8003E388, so this unit's .text keeps its layout. */
void UnusedNodeCopy(const RCPtr<CNode> &node) {
    RCPtr<CNode> copy(node);
}

} // namespace CSD
} // namespace Chao

#include <map_impl>

