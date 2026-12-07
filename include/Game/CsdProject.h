#ifndef GAME_CSDPROJECT_H
#define GAME_CSDPROJECT_H

/* The Chao CSD library's projects (Game/csdmProject.cpp; file names from the allocator's records,
 * csdmProject.cpp and csdmProject.h): a loaded project file, the scenes made from it, kept by name
 * and in drawing order, its texture and font lists, and the lists of scenes the game asks for.
 * A unit includes this header with CSD_OBJECT_LAYER and CSD_PROJECT defined (and the MSL options
 * Game/csdmProject.cpp lists). The library has no RTTI; RCPtr<CSceneList>::RCObject<CSceneList>
 * and CResourceBase<Chao::CSD::Project> are named by game code's RTTI records (the project data
 * is Project here, as in Game/csdAccess.cpp), UnkCProject_8003E808 by the allocator's file names and the
 * library's naming, and every other name is inferred. Game code declares its own copies of
 * UnkCProject_8003E808 (Game/TGi.h and others; Game/GiHPGaugeEnemy.cpp emits its copy constructor) and of
 * UnkCsdHandle_80042DF0, so a unit includes either those or this header. */

#include <functional>
#include <string.h>

#include "Game/CsdScene.h"

namespace Chao {
namespace CSD {
class CSceneList;
} // namespace CSD
} // namespace Chao

/* The counted pointer to a list of scenes a project returns (RCPtr<CSceneList> by the RTTI of its
 * RCObject; game code declares it under this name, Game/TGi.h). Its copy constructor and
 * destructor are the game's; the library's own members are inline here. */
class UnkCsdHandle_80042DF0
#ifdef CSD_SCENE_LIST_HANDLE
    /* (Where CSD_SCENE_LIST_HANDLE is defined: its destructor frees through CBase's operator delete.) */
    : public Chao::CSD::CBase
#endif
{
  public:
    typedef Chao::CSD::RCPtr<Chao::CSD::CSceneList>::RCObject<Chao::CSD::CSceneList> Object;

    UnkCsdHandle_80042DF0(void *object);
    UnkCsdHandle_80042DF0(const UnkCsdHandle_80042DF0 &other);
    ~UnkCsdHandle_80042DF0();
#ifdef CSD_SCENE_LIST_HANDLE
    /* The library's inline members the game's TCsdSystem needs (Game/TCsdSystem.cpp; defined
     * at the end of this header, where CSceneList is complete). */
    UnkCsdHandle_80042DF0();
    UnkCsdHandle_80042DF0 &operator=(const UnkCsdHandle_80042DF0 &other);
    void fn_80042A90(const UnkCsdHandle_80042DF0 &other);
    void Set(Chao::CSD::CSceneList *object);
#endif

    /* Takes object with the deallocation d says. */
    template <class D>
    UnkCsdHandle_80042DF0(Chao::CSD::CSceneList *object, D d) : m_object(0) {
        Set(object, d);
    }
    template <class D>
    void Set(Chao::CSD::CSceneList *object, const D &d) {
        Object *current = m_object;
        if (current != 0) {
            if (current->m_object == object) {
                return;
            }
            current->Release();
            m_object = 0;
        }
        if (object != 0) {
            m_object = CSD_RCOBJECT_NEW(410) Object(object, d);
            m_object->m_count++;
        }
    }
    Chao::CSD::CSceneList *Get() const {
        return m_object != 0 ? m_object->m_object : 0;
    }

    /* 0x0 */ Object *m_object;
};

namespace Chao {
namespace CSD {

/* A node of a project's scene tree (as Game/csdAccess.cpp reads it). */
struct UnkSSceneNode_8035BA84 {
    /* 0x00 */ s32 m_sceneCount;
    /* 0x04 */ UnkSSceneInfo_8035CDCC **m_scenes;
    /* 0x08 */ UnkSNameIndex_8035BA28 *m_sceneIndex;
    /* 0x0C */ s32 m_childCount;
    /* 0x10 */ UnkSSceneNode_8035BA84 *m_children;
    /* 0x14 */ UnkSNameIndex_8035BA28 *m_childIndex;
};

/* A loaded project (CResourceBase<Chao::CSD::Project> in game code's RTTI). */
struct Project {
    /* 0x0 */ UnkSSceneNode_8035BA84 *m_root;
    /* 0x4 */ const char *m_name;
    /* 0x8 */ u32 m_texListType; /* four characters */
    /* 0xC */ UnkSFontList_80364620 *m_fontList;
};

/* The project file as the loader relocates it (Game/csdLoader.cpp). */
struct UnkSProjectRoot_8035F694;

/* The render state the scenes are drawn with (Game/csdLoader.cpp). */
struct UnkSRenderState_8035EB70 {
    void fn_8035EEC0();
    void fn_8035EEF8();
};

/* Game/csdAccess.cpp */
const UnkSSceneNode_8035BA84 *fn_8035BCD0(const char *path, const Project *project);
const UnkSSceneNode_8035BA84 *SearchNode(const char *name, const Project *project);
UnkSSceneInfo_8035CDCC *fn_8035BFEC(const char *path, const Project *project, const char **name);
UnkSSceneInfo_8035CDCC *SearchScene(const char *name, const Project *project, const char **outName);

/* Game/csdLoader.cpp */
void fn_8035F3DC(void **project, u32 *projectSize, void **textures, u32 *texturesSize, void *data, u32 size);
void fn_8035F694(UnkSProjectRoot_8035F694 **project, void *data);
void fn_8035F7F8(UnkSProjectRoot_8035F694 *project);
UnkSRenderState_8035EB70 *fn_8035F25C();

/* Game/csdFileSystem.cpp */
void fn_80361738(char *buffer, u32 size);
void fn_80361768(const char *path);
bool fn_80361998(void *out, const char *name);
u32 fn_803619C8(const char *name);

/* Makes the scenes of a project in place of the library's CScene. */
class UnkCSceneFactory_8036BCAC {
  public:
    virtual CScene *Create() = 0;
};

/* Orders scene names (a function object of the binary_function kind, so a default-constructed one
 * is not zero-filled). */
struct UnkLessName_8003F0A8 : std::binary_function<const char *, const char *, bool> {
    bool operator()(const char *const &a, const char *const &b) const {
        __csd_nothing();
        return strcmp(a, b) < 0;
    }
};

/* A list of scenes by name (what a project hands out for a scene tree). */
class CSceneList : public CBase {
  public:
    typedef std::map<const char *, RCPtr<CScene>, UnkLessName_8003F0A8> SceneMap;

    CSceneList() {}

    void fn_8036F4F0(const RCPtr<CScene> &scene);

    /* 0x0 */ SceneMap m_scenes;
};

/* A scene whose drawing order is to be redone, and its old order. */
struct UnkSReorder_8003E874 {
    /* 0x0 */ CScene *m_scene;
    /* 0x4 */ f32 m_order;
};

class UnkCProject_8003E808;

} // namespace CSD
} // namespace Chao

#ifdef CSD_REORDER_TRIVIAL_DESTROY
/* Only where CSD_REORDER_TRIVIAL_DESTROY is defined before this header (Game/TPjsCsd.cpp, with
 * MSL_LIST_ERASE_ARROW): the reorder list's values have no destructor, and retail expands their
 * destroy in erase while the other lists of the unit call theirs. */
namespace std {
template <> class __list_value_allocator<Chao::CSD::UnkSReorder_8003E874> {
  public:
    __list_value_allocator() {}

    void construct(Chao::CSD::UnkSReorder_8003E874 *p, const Chao::CSD::UnkSReorder_8003E874 &value) {
        new ((void *)p) Chao::CSD::UnkSReorder_8003E874(value);
    }
    void destroy(Chao::CSD::UnkSReorder_8003E874 *p) {}
};
} // namespace std
#endif

/* UnkCProject_8003E808's functions that game code calls by these names. */
extern "C" {
void fn_8036E39C(Chao::CSD::UnkCProject_8003E808 *project);
void fn_8036D6E0(Chao::CSD::UnkCProject_8003E808 *project, Chao::CSD::CScene *scene);
void fn_8036C64C(Chao::CSD::UnkCProject_8003E808 *project, const Chao::CSD::RCPtr<Chao::CSD::CTexList> &texList);
}

namespace Chao {
namespace CSD {

/* UnkCProject_8003E808: a project and the scenes made from it. The scenes are kept by name and by their frame
 * count, which orders their updates and drawing. */
class UnkCProject_8003E808 : public CResourceBase<Project>, public CBase {
  public:
    typedef std::multimap<const char *, RCPtr<CScene>, UnkLessName_8003F0A8> SceneMap;
    typedef std::multimap<float, RCPtr<CScene> > OrderMap;
    typedef std::list<RCPtr<CScene> > SceneList;
    typedef std::list<UnkSReorder_8003E874> ReorderList;
    class iterator;

    UnkCProject_8003E808() {
        fn_8036E39C(this);
    }
    virtual ~UnkCProject_8003E808();
    virtual void CopyFrom(const CResourceBase<Project> &other);

    RCPtr<CScene> fn_8036BCAC(UnkSSceneInfo_8035CDCC *info, const char *name, const UnkCsdHandle_80042DF0 &list,
                              UnkCSceneFactory_8036BCAC *factory);
    RCPtr<CScene> fn_8036C0C4(const char *path, UnkCSceneFactory_8036BCAC *factory);
    void fn_8036C3AC();
    void fn_8036C46C(const UnkCFontList_80364538 *fontList);
    void fn_8036C8E0(ReorderList::iterator &reorder);
    void fn_8036CB58();
    iterator fn_8036CC50();
    iterator fn_8036CCA4();
    RCPtr<CScene> fn_8036CCEC(CScene *scene);
    void fn_8036CDB0(const RCPtr<CScene> &scene);
    void fn_8036CE94(const RCPtr<CScene> &scene);
    void fn_8036D054(const RCPtr<CScene> &scene);
    void fn_8036D0BC(const RCPtr<CScene> &scene);
    void fn_8036D1B0(UnkSSceneInfo_8035CDCC *info, const char *name, const UnkCsdHandle_80042DF0 &list, UnkCSceneFactory_8036BCAC *factory);
    void fn_8036D238(UnkSSceneNode_8035BA84 *node, const UnkCsdHandle_80042DF0 &list, UnkCSceneFactory_8036BCAC *factory);

    /* Has the scene removed at the next update. */
    void fn_8036D700(CScene *scene) {
        RCPtr<CScene> found = fn_8036CCEC(scene);
        if (found.Get() != 0) {
            m_removals.push_back(found);
        }
    }
    /* Takes the project file data, with d to free it, and its font list (csdmProject.h). */
    template <class D>
    void Init(UnkSProjectRoot_8035F694 *root, unsigned char *data, D d) {
        fn_8035F7F8(root);
        fn_8036DEB0(root, data, d);
        if (m_resource->m_fontList != 0) {
            UnkCFontList_80364538 *fontList = new ("csdmProject.h", 0xc5) UnkCFontList_80364538(m_resource->m_fontList, m_data);
            fn_8036C46C(fontList);
            delete fontList;
        }
    }
    template <class D>
    void fn_8036DEB0(UnkSProjectRoot_8035F694 *root, unsigned char *data, D d) {
        m_data.Attach(data, d);
        m_resource = (Project *)root;
    }

    /* 0x0C */ SceneMap m_scenes;
    /* 0x1C */ OrderMap m_order;
    /* 0x2C */ RCPtr<CTexList> m_texList;
    /* 0x30 */ UnkCFontList_80364538 *m_fontList;
    /* 0x34 */ SceneList m_removals;
    /* 0x40 */ ReorderList m_reorders;

    /* Steps through the scenes in drawing order. (Defined after the members, so that the name
     * multimap's classes are instantiated before the order multimap's ones.) */
    class iterator {
      public:
        iterator() {}
        iterator(OrderMap::iterator it) : m_it(it) {}
        iterator &operator=(const iterator &other) {
            m_it = other.m_it;
            return *this;
        }
        /* Not const (wave 39): retail keeps its first load after the prologue's stores, and
         * GC/2.7 moves a load through a pointer to const above them. */
        CScene &operator*() {
            return *(*m_it).second;
        }
        iterator &operator++() {
            ++m_it;
            return *this;
        }
        bool operator!=(const iterator &other) const {
            return m_it != other.m_it;
        }

        /* 0x0 */ OrderMap::iterator m_it;
    };
};

} // namespace CSD
} // namespace Chao

#ifdef CSD_SCENE_LIST_HANDLE
inline UnkCsdHandle_80042DF0::UnkCsdHandle_80042DF0() : m_object(0) {
    Set((Chao::CSD::CSceneList *)0);
}

inline UnkCsdHandle_80042DF0::UnkCsdHandle_80042DF0(void *object) : m_object(0) {
    Chao::CSD::UnkRCDeleteTag_8003F4BC tag;
    Set((Chao::CSD::CSceneList *)object, tag);
}

inline UnkCsdHandle_80042DF0::~UnkCsdHandle_80042DF0() {
    if (m_object != 0) {
        m_object->Release();
        m_object = 0;
    }
}

inline UnkCsdHandle_80042DF0 &UnkCsdHandle_80042DF0::operator=(const UnkCsdHandle_80042DF0 &other) {
    fn_80042A90(other);
    return *this;
}

/* Shares other's list (name inferred). */
inline void UnkCsdHandle_80042DF0::fn_80042A90(const UnkCsdHandle_80042DF0 &other) {
    Object *current = m_object;
    if (current != 0) {
        if (other.m_object != 0 && current->m_object == other.m_object->m_object) {
            return;
        }
        current->Release();
        m_object = 0;
    }
    if (other.m_object != 0) {
        m_object = other.m_object;
        m_object->m_count++;
    }
}

/* Takes object with its deallocation left unset (name inferred). */
inline void UnkCsdHandle_80042DF0::Set(Chao::CSD::CSceneList *object) {
    Object *current = m_object;
    if (current != 0) {
        if (current->m_object == object) {
            return;
        }
        current->Release();
        m_object = 0;
    }
    if (object != 0) {
        m_object = CSD_RCOBJECT_NEW(428) Object(object);
        m_object->m_count++;
    }
}
#endif

#endif
