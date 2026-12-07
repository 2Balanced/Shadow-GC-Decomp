#ifndef GAME_CSDSCENE_H
#define GAME_CSDSCENE_H

/* The Chao CSD library's object layer (Game/csdmScene.cpp and the units after it: csdmMotionPalette,
 * csdmMotionPattern, csdmNode, csdmProject; file names from the allocator's records): the scenes,
 * nodes and projects the game holds through RCPtr, built on the library's run-time core
 * (Game/CsdLib.h). A unit includes this header with CSD_OBJECT_LAYER defined, which gives
 * Game/CsdRCPtr.h's RCPtr and CBase the library's inline members. The library has no RTTI, so
 * only the class names that game code's RTTI records name are known (CScene, CNode, CResourceBase,
 * RCPtr, CBase); the other names are inferred. */

#include <list>
#ifndef CSD_MAP_AFTER_OBSERVER
#include <map>
#endif

#include <dolphin/types.h>

#include "Game/CsdLib.h"

namespace Chao {
namespace CSD {

struct UnkSScene2_8035E104;
struct UnkSNameTable2Owner_8035C0AC;

/* An entry of a sorted name table with two values (see Game/csdAccess.cpp): a node's layer and
 * cast. */
struct UnkSNameIndex2_80366468 {
    /* 0x0 */ const char *m_name;
    /* 0x4 */ s32 m_index;
    /* 0x8 */ s32 m_value;
};
struct UnkSFontList_80364620;

/* Game/csdAccess.cpp and Game/csdLoader.cpp */
UnkSNameIndex2_80366468 *fn_8035C0AC(const char *name, const UnkSNameTable2Owner_8035C0AC *owner);
s32 fn_8035E104(const UnkSScene2_8035E104 *owner, const char *name);
void fn_80361B30(float *x, float *y);
void fn_80361BB8(float *x, float *y);
void fn_8035C5CC(float frame, s32 *index, s32 *pattern, float *frac);
float fn_8035C770(s32 index, s32 pattern, float frac);
void fn_80361418(UnkSSceneState_8035E15C *state, const UnkSSceneInfo_8035CDCC *info, void *fontList);
void fn_8035E15C(UnkSSceneState_8035E15C *state, const UnkSSceneInfo_8035CDCC *info, const UnkSMotion_8035E15C *motion, void *fontList, UnkSCast_8035CDCC *parent,
                 float frame);
void fn_8035EAEC(UnkSSceneInfo_8035CDCC *info, const RCPtr<CTexList> &texList, void *fontList, UnkSSceneState_8035E15C *state);

class CNode;

/* The value attr has in node's cast data (Game/csdmNode.cpp; name inferred). */
void fn_8036ADC0(UnkCValue_8035C414 *out, const CNode *node, s32 attr);

/* The tag RCPtr's constructor takes to delete its object (each unit has its own; name inferred). */
static UnkRCDeleteTag_8003F4BC s_deleteTag;

/* CResourceBase (class name from game code's RTTI): a resource of the library, the T it points to
 * and the data block that holds it. */
template <class T>
class CResourceBase {
  public:
    CResourceBase() {
        Reset();
    }
    virtual ~CResourceBase() {
        m_resource = 0;
    }
    /* Shares other's resource. */
    virtual void CopyFrom(const CResourceBase &other) {
        m_data = other.m_data;
        m_resource = other.m_resource;
    }

    void Reset() {
        m_data = 0;
        m_resource = 0;
    }
    void Set(T *resource, const RCPtr<unsigned char> &data) {
        Reset();
        m_data = data;
        m_resource = resource;
    }

    /* 0x4 */ RCPtr<unsigned char> m_data;
    /* 0x8 */ T *m_resource;
};

/* The list implementation the game's lists of pointers share (Game/ElecSecurityCode.h names it
 * UnkPtrList_8001B5B8): its constructor, destructor, first and end positions, removing a value,
 * clearing and the element count. The library's lists of pointers are thin wrappers around it
 * (std::list<T *> in the original, by their shape). */
struct CPtrListLink {
    /* 0x0 */ CPtrListLink *m_prev;
    /* 0x4 */ CPtrListLink *m_next;
};

struct UnkCPtrListPosition_80365560 {
    UnkCPtrListPosition_80365560(const UnkCPtrListPosition_80365560 &other) : m_node(other.m_node) {}

    /* 0x0 */ CPtrListLink *m_node;
};

extern "C" {
void fn_8001BE04(void *list);
void fn_8001B5B8(void *list, short flag);
UnkCPtrListPosition_80365560 fn_8001B6B0(void *list);
UnkCPtrListPosition_80365560 fn_8001B674(void *list);
void fn_8001B42C(void *list, void *const &value);
void fn_8001E404(void *list);
u32 fn_80058F00(void *list);
}

/* Does nothing (an inline call that keeps the list's members out of line, as the library's are). */
inline void __csd_list_nothing() {}

template <class T>
class UnkCPtrList_80365094 {
  public:
    struct Node : public CPtrListLink {
        /* 0x8 */ T *m_value;
    };

    class iterator {
      public:
        iterator() {
            __csd_list_nothing();
        }
        iterator(const UnkCPtrListPosition_80365560 &position) : m_node(position.m_node) {
            __csd_list_nothing();
        }
#ifdef CSD_PTRLIST_ITERATOR_COPY
        /* (Only where CSD_PTRLIST_ITERATOR_COPY is defined, Game/csdmSceneObserver.cpp: the copy the
         * postfix increment makes is called out of line there.) */
        iterator(const iterator &other) : m_node(other.m_node) {
            __csd_list_nothing();
        }
#endif

        T *&operator*() const {
            __csd_list_nothing();
            return static_cast<Node *>(m_node)->m_value;
        }
        iterator &operator++() {
            m_node = m_node->m_next;
            __csd_list_nothing();
            return *this;
        }
#ifdef CSD_PTRLIST_ITERATOR_COPY
        iterator operator++(int) {
            iterator old(*this);
            m_node = m_node->m_next;
            return old;
        }
#else
        iterator operator++(int) {
            iterator old(*this);
            ++*this;
            return old;
        }
#endif
        bool operator!=(const iterator &other) const {
            __csd_list_nothing();
            return m_node != other.m_node;
        }

        /* 0x0 */ CPtrListLink *m_node;
    };

    UnkCPtrList_80365094() {
        __csd_list_nothing();
        fn_8001BE04(this);
    }
    ~UnkCPtrList_80365094() {
        __csd_list_nothing();
        fn_8001B5B8(this, 0);
    }

    iterator begin() {
        __csd_list_nothing();
        return iterator(fn_8001B6B0(this));
    }
    iterator end() {
        __csd_list_nothing();
        return iterator(fn_8001B674(this));
    }
    void remove(T *const &value) {
        __csd_list_nothing();
        fn_8001B42C(this, reinterpret_cast<void *const &>(value));
    }
    void clear() {
        fn_8001E404(this);
    }
    u32 size() {
        return fn_80058F00(this);
    }

    /* 0x0 */ u32 m_size;
    /* 0x4 */ CPtrListLink m_end;
};

/* An object that observers watch (S, of which this is a base, is what they are told about). The
 * observers are told by a pointer to one of their member functions. */
template <class S, class O>
class UnkCSubject_803652BC {
  public:
    UnkCSubject_803652BC() {}
    virtual ~UnkCSubject_803652BC() = 0;
    virtual S *GetSubject() {
        __csd_nothing();
        return 0;
    }

    void Notify(void (O::*func)(S *), S *subject) {
        typename UnkCPtrList_80365094<O>::iterator it;
        for (it = m_observers.begin(); it != m_observers.end(); ++it) {
            ((*it)->*func)(subject);
        }
    }
    void fn_80365958(O *observer) {
        observer->RemoveSubject(GetSubject());
        m_observers.remove(observer);
    }
    u32 fn_80366F78() {
        return m_observers.size();
    }

    /* 0x4 */ UnkCPtrList_80365094<O> m_observers;
};


/* What observes subjects S. */
template <class S>
class UnkCObserver_80365054 {
  public:
    UnkCObserver_80365054() {}
    virtual ~UnkCObserver_80365054() = 0;

    void RemoveSubject(S *subject) {
        m_subjects.remove(subject);
    }
    /* Told that subject is going away. */
    void fn_80367A70(S *subject);

    /* 0x4 */ UnkCPtrList_80365094<S> m_subjects;
};

#ifdef CSD_MAP_AFTER_OBSERVER
/* (Only where CSD_MAP_AFTER_OBSERVER is defined, Game/csdmNode.cpp: <map> is read after the
 * subject and observer templates. GC/2.7 emits the members of class template instances template
 * by template in the order the class templates were first declared, so UnkCObserver_80365054<CNode>'s
 * RemoveSubject then comes out between the node's list members and its tree members, as in
 * retail; read first, the tree's members come ahead of it.) */
} // namespace CSD
} // namespace Chao
#include <map>
namespace Chao {
namespace CSD {
#endif

class CScene;
class CNode;
class UnkCProject_8003E808;

/* What observes a scene: told before and after it updates and draws, and when its motion reaches
 * its end or its start. */
class UnkCSceneObserver_80365018 : public UnkCObserver_80365054<CScene>, public CBase {
  public:
    UnkCSceneObserver_80365018() {}
    virtual ~UnkCSceneObserver_80365018();
#ifdef CSD_SCENE_OBSERVER
    /* (Defined in Game/csdmSceneObserver.cpp, which defines CSD_SCENE_OBSERVER.) */
    virtual void OnEnd(CScene *scene);
    virtual void OnStart(CScene *scene);
#else
    virtual void OnEnd(CScene *scene) {}
    virtual void OnStart(CScene *scene) {}
#endif
    virtual void OnUpdate(CScene *scene) {}
    virtual void fn_8036F970(CScene *scene) {}
    virtual void fn_8036F974(CScene *scene) {}
    virtual void fn_8036F978(CScene *scene) {}
};

/* The scene's subject and observer base (Game/csdmScene.cpp defines these). */
template <>
UnkCSubject_803652BC<CScene, UnkCSceneObserver_80365018>::~UnkCSubject_803652BC();
template <>
UnkCObserver_80365054<CScene>::~UnkCObserver_80365054();
template <>
void UnkCObserver_80365054<CScene>::fn_80367A70(CScene *subject);

/* What a scene does when its motion reaches its end or its start (0 stops, 1 loops, 2 reverses,
 * 3 tells the project). */
class UnkCScenePlayMode_80364F68 : public UnkCSceneObserver_80365018 {
  public:
    UnkCScenePlayMode_80364F68() : m_endMode(1), m_startMode(1) {}
    virtual ~UnkCScenePlayMode_80364F68() {}
    UnkCScenePlayMode_80364F68 &operator=(const UnkCScenePlayMode_80364F68 &other) {
        m_endMode = other.m_endMode;
        m_startMode = other.m_startMode;
        __csd_nothing();
        return *this;
    }
    virtual void OnEnd(CScene *scene);
    virtual void OnStart(CScene *scene);

    /* 0x10 */ s32 m_endMode;
    /* 0x14 */ s32 m_startMode;
};

/* A function a scene calls before or after it updates or draws; returning false removes it. */
class UnkCSceneFunctor_80365110 {
  public:
    virtual bool operator()(CScene *scene) = 0;
    virtual ~UnkCSceneFunctor_80365110() {}
};

/* What observes a node: told when it updates. */
class UnkCNodeObserver_803655F0 : public UnkCObserver_80365054<CNode> {
  public:
    virtual ~UnkCNodeObserver_803655F0();
    virtual void OnUpdate(CNode *node) = 0;
};

/* A function a node calls when it updates; returning false removes it. */
class UnkCNodeFunctor_8036AA48 {
  public:
    virtual bool operator()(CNode *node) = 0;
    virtual ~UnkCNodeFunctor_8036AA48();
};

/* A scene's font list (a project's, shared). */
class UnkCFontList_80364538 : public CResourceBase<UnkSFontList_80364620>, public CBase {
  public:
    UnkCFontList_80364538(const CResourceBase<UnkSFontList_80364620> *other) {
        CopyFrom(*other);
    }
#ifdef CSD_PROJECT
    /* The font list of a project's data (Game/csdmProject.cpp). */
    UnkCFontList_80364538(UnkSFontList_80364620 *fontList, const RCPtr<unsigned char> &data) {
        Set(fontList, data);
    }
#endif
    virtual ~UnkCFontList_80364538() {}
};

/* A scene's motion. */
class UnkCMotion_8036716C : public CResourceBase<UnkSMotion_8035E15C>, public CBase {
  public:
    UnkCMotion_8036716C(UnkSMotion_8035E15C *motion, const RCPtr<unsigned char> &data) {
        Set(motion, data);
    }
    UnkCMotion_8036716C(const CResourceBase<UnkSMotion_8035E15C> *other) {
        CopyFrom(*other);
    }
    virtual ~UnkCMotion_8036716C() {}
};

class UnkCMotionPattern_80365A40;

/* A scene's run-time state (Game/csdmMotionPalette.cpp). */
class UnkCMotionPalette_8036706C : public CResourceBase<UnkSSceneState_8035E15C>, public CBase {
  public:
    UnkCMotionPalette_8036706C(const UnkSSceneInfo_8035CDCC *info, void *fontList);
    virtual ~UnkCMotionPalette_8036706C() {}
    void fn_8036872C(CScene *scene, UnkCFontList_80364538 *fontList);
    UnkCMotionPattern_80365A40 *fn_803687C0(void *memory, const UnkSNameIndex2_80366468 *entry);
};

/* The cast that places a whole scene (Game/csdmMotionPattern.cpp). Its attributes can be
 * overridden one by one; what is not overridden comes from the cast or from its node. */
class UnkCMotionPattern_80365A40 : public CResourceBase<UnkSCast_8035CDCC>, public CBase {
  public:
    UnkCMotionPattern_80365A40(float aspect);
    UnkCMotionPattern_80365A40(UnkSCast_8035CDCC *cast, const RCPtr<unsigned char> &data) {
        Set(cast, data);
    }
    UnkCMotionPattern_80365A40(const CResourceBase<UnkSCast_8035CDCC> *other) {
        CopyFrom(*other);
    }
    virtual ~UnkCMotionPattern_80365A40() {}
    void fn_803698CC();
    virtual void CopyFrom(const CResourceBase<UnkSCast_8035CDCC> &other);

    u64 fn_80369DCC() const;
    void fn_803697E0(float x, float y);
    void fn_80369740(s32 hide);
    void fn_803696F0();
    s32 fn_80369690() const;
    float fn_80369630() const;
    void fn_80369574(float rotation);
    u64 fn_803694C0() const;
    u32 fn_80369460() const;
    void fn_803693B8(const u32 &color);
    void fn_80369368();
    float fn_80369308() const;
    void fn_80369230(float pattern);
    u32 fn_803691B4(s32 corner) const;
    void fn_803690E8(s32 corner, const u32 &color);
    void fn_8036908C(s32 corner);
    s32 fn_80369010(s32 index) const;
    void fn_80368F60(s32 index, s32 value);
    void fn_80368EA4(float x);
    void fn_80368DE8(float y);
    void fn_80368D2C(float x);
    void fn_80368C70(float y);

    void fn_80365A40(float x, float y) {
        m_resource->m_scaleX = x;
        m_resource->m_scaleY = y;
        m_resource->m_changed &= ~0x10;
        m_resource->m_changed &= ~0x20;
        m_resource->m_changed &= ~0x80000;
        __csd_nothing();
    }
    void SetPosition(float x, float y) {
        m_resource->m_x = x;
        m_resource->m_y = y;
        m_resource->m_changed &= ~0x2;
        m_resource->m_changed &= ~0x4;
        m_resource->m_changed &= ~0x80000;
        __csd_nothing();
    }
    void fn_80365B74(s32 hide) {
        m_resource->m_attrHide = hide;
        m_resource->m_changed &= ~0x1;
        m_resource->m_changed &= ~0x80000;
        __csd_nothing();
    }

    /* 0x0C */ CNode *m_node;
    /* 0x10 */ f32 m_aspect;
    /* 0x14 */ RCPtr<UnkSCast_8035CDCC> m_matrices;
};

/* The storage a node places its pattern and font list in. */
struct SNodePool {
    /* 0x00 */ u8 m_pattern[0x18];
    /* 0x18 */ u8 m_fontList[0xC];
};

/* Unknown data a scene and a node keep a counted pointer to. */
struct UnkSUserData_80364A04;

/* A node of a scene: one cast and what is attached to it (Game/csdmNode.cpp). A node can follow
 * other nodes: each link copies one attribute (0 hide, 1 x, 2 y, 3 rotation, 4 and 5 scale, 6
 * pattern, 7 colour, 8 to 11 corner colours, 12 to 14 parameters) from the linked node when the
 * node updates. */
class CNode : public CResourceBase<UnkSCastInfo_8035CDCC>, public UnkCSubject_803652BC<CNode, UnkCNodeObserver_803655F0>, public CBase {
  public:
    typedef std::list<RCPtr<UnkCNodeFunctor_8036AA48> > FunctorList;
    typedef std::map<s32, RCPtr<CNode> > LinkMap;

    CNode(UnkSCastInfo_8035CDCC *info, const RCPtr<unsigned char> *data, UnkCMotionPalette_8036706C *palette, const UnkSNameIndex2_80366468 *entry,
          CScene *scene, UnkCFontList_80364538 *fontList);
    virtual ~CNode();
    virtual CNode *GetSubject();

    void SetPosition(float x, float y);
    s32 fn_8036AD9C() const;
    float fn_8036AD54() const;
    u32 fn_8036ACF0() const;
    u32 fn_8036AC84(s32 corner) const;
    s32 fn_8036AC18(s32 index) const;
    void fn_8036A954();
    void fn_8036A8E0(const UnkCFontList_80364538 *fontList);
    void Unused(s32 attr, const RCPtr<CNode> &node);
    void fn_8036A728();
    void fn_8036A44C(LinkMap::iterator &link);
    float fn_8036A408() const;
    void fn_8036A3B8(float x);
    float fn_8036A370() const;
    void fn_8036A320(float y);
    float fn_8036A2F0() const;
    float fn_8036A29C() const;
    void fn_8036A20C();
    void DetachScene() {
        m_scene = 0;
    }
    void fn_80365B74(s32 hide) {
        m_pattern->fn_80369740(hide);
    }
    void SetRotation(float rotation) {
        m_pattern->fn_80369574(rotation);
    }
    void SetScaleX(float scale) {
        m_pattern->fn_80368D2C(scale);
    }
    void SetScaleY(float scale) {
        m_pattern->fn_80368C70(scale);
    }
    void SetPatternFrame(float frame) {
        m_pattern->fn_80369230(frame);
    }
    /* Takes frame's pattern and fraction (as a link copies them). */
    void CopyPatternFrame(float frame) {
        float frac;
        s32 pattern;
        s32 index;
        fn_8035C5CC(frame, &index, &pattern, &frac);
        m_pattern->fn_80369230(fn_8035C770(index, pattern, frac));
    }
    void SetColor(u32 color) {
        m_pattern->fn_803693B8(color);
    }
    void SetCornerColor(s32 corner, u32 color) {
        m_pattern->fn_803690E8(corner, color);
    }
    void SetParam(s32 index, s32 value) {
        m_pattern->fn_80368F60(index, value);
    }

    /* 0x1C */ FunctorList m_functors;
    /* 0x28 */ UnkCMotionPattern_80365A40 *m_pattern;
    /* 0x2C */ UnkCFontList_80364538 *m_fontList;
    /* 0x30 */ const char *m_name;
    /* 0x34 */ CScene *m_scene;
    /* 0x38 */ RCPtr<UnkSUserData_80364A04> m_userData;
    /* 0x3C */ RCPtr<UnkSUserData_80364A04> m_userData2;
    /* 0x40 */ LinkMap m_links;
    /* 0x50 */ SNodePool *m_pool;
};

/* The position of a cast in a scene: its layer and its index there. */
struct UnkSCastIndex_803647A0 {
    UnkSCastIndex_803647A0(s32 layer, s32 cast) : m_layer(layer), m_cast(cast) {
        __csd_nothing();
    }
    UnkSCastIndex_803647A0(const UnkSCastIndex_803647A0 &other) : m_layer(other.m_layer), m_cast(other.m_cast) {
        __csd_nothing();
    }
    bool operator<(const UnkSCastIndex_803647A0 &other) const {
        if (m_layer == other.m_layer) {
            return m_cast < other.m_cast;
        }
        return m_layer < other.m_layer;
    }

    /* 0x0 */ s32 m_layer;
    /* 0x4 */ s32 m_cast;
};

/* The storage a scene places its font list, run-time state and motion in. */
struct SScenePool {
    /* 0x00 */ u8 m_fontList[0xC];
    /* 0x0C */ u8 m_palette[0xC];
    /* 0x18 */ u8 m_motion[0xC];
};

/* CScene (class name from the RTTI of RCPtr<CScene>::RCObject<CScene> in game code): a scene of a
 * project, its motion and its nodes. */
class CScene : public CResourceBase<UnkSSceneInfo_8035CDCC>, public UnkCSubject_803652BC<CScene, UnkCSceneObserver_80365018>, public CBase {
  public:
    typedef std::list<RCPtr<UnkCSceneFunctor_80365110> > FunctorList;
    typedef std::map<UnkSCastIndex_803647A0, RCPtr<CNode> > NodeMap;

    CScene() : m_pool(0) {
        fn_80367500();
    }
    CScene(const CScene &other);
    virtual ~CScene();
    virtual void CopyFrom(const CResourceBase<UnkSSceneInfo_8035CDCC> &other);
    virtual void Update(float dt);
    virtual void Render(const RCPtr<CTexList> &texList);
    virtual CScene *GetSubject();

    static void fn_803649F8(float time);

    float fn_80364474(s32 index);
    float fn_803644E4(s32 index);
    void fn_8036450C();
    void fn_80364538(const UnkCFontList_80364538 *fontList);
    void fn_803648DC(UnkSSceneInfo_8035CDCC *info, const RCPtr<unsigned char> &data, void *owner, UnkCProject_8003E808 *project,
                    const UnkCFontList_80364538 *fontList);
    float fn_80365424();
    void Unused(UnkCSceneObserver_80365018 *observer, CNode *node, UnkCNodeObserver_803655F0 *nodeObserver, const UnkSCastIndex_803647A0 &index);
    s32 fn_803659D4();
    void SetPosition(float x, float y);
    float fn_80365BA0();
    UnkCMotionPattern_80365A40 *fn_80365BC4();
    void fn_80365F84(UnkCMotionPattern_80365A40 *pattern);
    s32 fn_8036635C();
    RCPtr<CNode> fn_80366468(const UnkSNameIndex2_80366468 *entry);
    UnkSNameIndex2_80366468 fn_80366640(const char *name);
    float fn_80366730();
    void fn_8036674C();
    UnkSSceneInfo_8035CDCC *fn_8036679C() {
        __csd_nothing();
        return m_resource;
    }
    void fn_80366FD0();
    s32 fn_80367148(const char *name);
    void SetMotion(const UnkCMotion_8036716C *motion);
    void ClearMotion();
    void *fn_803674F8();
    void fn_80367500();
#ifdef CSD_PROJECT
    /* The project that made the scene (Game/csdmProject.cpp). */
    UnkCProject_8003E808 *GetProject() {
        return m_project;
    }
    void SetProject(UnkCProject_8003E808 *project) {
        m_project = project;
    }
#endif

    /* 0x1C */ FunctorList m_onEnd;
    /* 0x28 */ FunctorList m_onStart;
    /* 0x34 */ FunctorList m_onUpdate;
    /* 0x40 */ FunctorList m_onPostUpdate;
    /* 0x4C */ FunctorList m_onDraw;
    /* 0x58 */ FunctorList m_onPostDraw;
    /* 0x64 */ UnkCMotion_8036716C *m_motion;
    /* 0x68 */ UnkCFontList_80364538 *m_fontList;
    /* 0x6C */ UnkCMotionPalette_8036706C *m_palette;
    /* 0x70 */ f32 m_prevFrame;
    /* 0x74 */ f32 m_frame;
    /* 0x78 */ f32 m_speed;
    /* 0x7C */ f32 m_startFrame;
    /* 0x80 */ f32 m_endFrame;
    /* 0x84 */ RCPtr<CNode> m_parent;
    /* 0x88 */ UnkCMotionPattern_80365A40 *m_pattern;
    /* 0x8C */ s32 m_end;
    /* 0x90 */ UnkCScenePlayMode_80364F68 m_playMode;
    /* 0xA8 */ s32 m_motionIndex;
    /* 0xAC */ f32 m_frameCount;
    /* 0xB0 */ NodeMap m_nodes;
    /* 0xC0 */ void *m_owner;
    /* 0xC4 */ RCPtr<UnkSUserData_80364A04> m_userData;
    /* 0xC8 */ UnkCProject_8003E808 *m_project;
    /* 0xCC */ SScenePool *m_pool;
};


/* CScene's functions that game code calls by these names (Game/csdmScene.cpp). */
extern "C" {
void fn_803659CC(CScene *scene, s32 mode);
void fn_803659DC(CScene *scene, s32 mode);
void fn_803659E4(CScene *scene);
void fn_803659F0(CScene *scene);
void fn_803659FC(CScene *scene, float x, float y);
void fn_80365AC8(CScene *scene, float x, float y);
void fn_80365B18(CScene *scene, const UnkSVec2_8035E9B4 &position);
void fn_80365B40(CScene *scene, s32 hide);
void fn_803663C0(CScene *scene, const RCPtr<CNode> &parent);
RCPtr<CNode> fn_803666B4(CScene *scene, const char *name);
float fn_80366728(CScene *scene);
float fn_80366738(CScene *scene);
void fn_80366740(CScene *scene, float frame);
void fn_80366F9C(CScene *scene);
float fn_80367138(CScene *scene);
void fn_80367140(CScene *scene, float speed);
void fn_80367238(CScene *scene, const char *name);
void fn_80367274(CScene *scene, s32 index);
float fn_80364430(CScene *scene, const char *name);
float fn_803644A0(CScene *scene, const char *name);
}

/* CNode's functions that game code calls by these names (Game/csdmNode.cpp). */
extern "C" {
void fn_8036A278(CNode *node, float scale);
void fn_8036A2CC(CNode *node, float scale);
void fn_8036A8BC(CNode *node);
void fn_8036AC3C(CNode *node, s32 corner);
void fn_8036AC60(CNode *node, s32 corner, const u32 *color);
void fn_8036ACA8(CNode *node);
void fn_8036ACCC(CNode *node, const u32 *color);
void fn_8036AD14(CNode *node, s32 pattern);
void fn_8036AD78(CNode *node, s32 hide);
void fn_8036AE70(CNode *node, const UnkSVec2_8035E9B4 *position);
UnkSVec2_8035E9B4 fn_8036AE98(const CNode *node);
void fn_8036AEE0(CNode *node, s32 value);
}

} // namespace CSD
} // namespace Chao

#endif
